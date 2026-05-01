export interface IssueTask {
  id: string;
  source_type: string;
  source_project_id: string;
  source_issue_id: string;
  title: string;
  description: string | null;
  tracker_or_issue_type: string | null;
  status: string;
  assignee: string | null;
  priority: string | null;
  risk_level: string;
  ai_summary: string | null;
  clarification_questions: string[];
  created_at: string;
  updated_at: string;
}

export interface ExecutionJob {
  id: string;
  issue_id: string;
  state: string;
  risk_level: string;
  plan_summary: string | null;
  selected_model: string | null;
  branch_name: string | null;
  repo_full_name: string | null;
  failure_reason: string | null;
  started_at: string | null;
  finished_at: string | null;
  created_at: string;
  updated_at: string;
}

export interface PullRequestRecord {
  id: string;
  job_id: string;
  repo: string;
  pr_number: number | null;
  pr_url: string | null;
  vcs_type: string;
  state: string;
  review_state: string;
  ci_state: string;
  merge_conflict: boolean;
  approved_by: string | null;
  approved_at: string | null;
  created_at: string;
  updated_at: string;
}

export interface AuditEvent {
  id: string;
  actor_type: string;
  actor_id: string;
  event_type: string;
  target_type: string;
  target_id: string;
  payload: Record<string, unknown>;
  occurred_at: string;
}
