import api from "./client";
import type { ExecutionJob } from "../types";

export const fetchJobs = () => api.get<ExecutionJob[]>("/jobs/").then((r) => r.data);

export const fetchJob = (id: string) => api.get<ExecutionJob>(`/jobs/${id}`).then((r) => r.data);

export const approveJob = (id: string, approverId: string) =>
  api.post<ExecutionJob>(`/jobs/${id}/approve`, { approver_id: approverId }).then((r) => r.data);

export const startJob = (id: string, repo: string, vcs = "github") =>
  api.post<ExecutionJob>(`/jobs/${id}/start`, { repo, vcs }).then((r) => r.data);

export const cancelJob = (id: string) => api.post<ExecutionJob>(`/jobs/${id}/cancel`).then((r) => r.data);
