import os
import json
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI
from tools import compute_similarity, load_alternative_roles

load_dotenv()

client = OpenAI(
    base_url=os.getenv("MORPHEUS_BASE_URL"),
    api_key=os.getenv("MORPHEUS_API_KEY")
)


class TalentAgent:
    def __init__(self, memory):
        self.memory = memory
        self.roles = load_alternative_roles()

    def analyse_candidate(self, jd_text, candidate_text, candidate_name):
        fit_score = compute_similarity(jd_text, candidate_text) * 100

        prompt = f"""
        Job Description: {jd_text[:1500]}
        Candidate Resume: {candidate_text[:1500]}
        Based on the job description, list:
        - Top 3 strengths of this candidate for the role
        - Top 3 weaknesses or missing skills
        Return as JSON: {{"strengths": [...], "weaknesses": [...]}}
        """
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3
            )
            analysis = json.loads(response.choices[0].message.content)
        except:
            analysis = {"strengths": ["Analysis unavailable"], "weaknesses": [
                "Check API connection"]}

        suggested_role = self.suggest_alternative_role(
            candidate_text, fit_score)

        return {
            "name": candidate_name,
            "fit_score": round(fit_score, 2),
            "strengths": analysis.get("strengths", [])[:3],
            "weaknesses": analysis.get("weaknesses", [])[:3],
            "suggested_alternative": suggested_role
        }

    def suggest_alternative_role(self, candidate_text, original_fit_score):
        if original_fit_score > 70:
            return None

        from tools import embedder

        cand_emb = embedder.encode(candidate_text)
        best_role = None
        best_score = 0

        for role in self.roles:
            role_text = role["title"] + " " + " ".join(role["skills"])
            role_emb = embedder.encode(role_text)
            score = np.dot(cand_emb, role_emb) / \
                (np.linalg.norm(cand_emb) * np.linalg.norm(role_emb))
            if score > best_score:
                best_score = score
                best_role = role["title"]

        if best_score > 0.5:
            return best_role
        else:
            try:
                prompt = f"Given this candidate's experience: {candidate_text[:1000]}, suggest one alternative job title they would be great at. Return only the job title."
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[{"role": "user", "content": prompt}],
                    temperature=0.5
                )
                return response.choices[0].message.content.strip()
            except:
                return "Consider other relevant roles"
