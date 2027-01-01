---
title: "nvme_lm_nvme_controller_state_data(2)"
name: "nvme_lm_nvme_controller_state_data"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_nvme_controller_state_data/"
description: "struct nvme_lm_nvme_controller_state_data – NVMe Controller State data structure describes the state of a NVMe Controller's I/O Submission and I/O Completion queues"
---

<p>struct nvme_lm_nvme_controller_state_data – NVMe Controller State data structure describes the state of a NVMe Controller's I/O Submission and I/O Completion queues</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lm_nvme_controller_state_data {
struct nvme_lm_nvme_controller_state_data_header hdr;
union {
struct nvme_lm_io_submission_queue_data sqs[0];
struct nvme_lm_io_completion_queue_data cqs[0];
};
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>Header</dd> 
<dt>{unnamed_union}</dt> 
<dd>anonymous</dd> 
<dt>sqs</dt> 
<dd>I/O Submission Queue list</dd> 
<dt>cqs</dt> 
<dd>I/O Completion Queue list</dd>
</dl>
