import api from "./client";
import type { IssueTask } from "../types";

export const fetchIssues = () => api.get<IssueTask[]>("/issues/").then((r) => r.data);

export const fetchIssue = (id: string) => api.get<IssueTask>(`/issues/${id}`).then((r) => r.data);

export const ingestIssue = (body: {
  source_type: string;
  project_id: string;
  issue_id: string;
  repo: string;
  vcs: string;
}) => api.post<{ issue_id: string; job_id: string; state: string }>("/issues/ingest", body).then((r) => r.data);
