import api from "./client";
import type { PullRequestRecord } from "../types";

export const fetchPRs = () => api.get<PullRequestRecord[]>("/prs/").then((r) => r.data);

export const approvePR = (id: string, approverId: string) =>
  api.post<PullRequestRecord>(`/prs/${id}/approve`, { approver_id: approverId }).then((r) => r.data);
