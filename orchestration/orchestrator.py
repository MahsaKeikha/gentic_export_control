from AGENTS import item_scope_agent,party_destination_agent,license_question_agent,evidence_agent,export_review_agent

def run(context): return [a.run(context) for a in [item_scope_agent,party_destination_agent,license_question_agent,evidence_agent,export_review_agent]]
