---
title: "condor_evicted_files(1)"
name: "condor_evicted_files"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_evicted_files/"
description: "condor_evicted_files – HTCondor Manual"
---

<p>condor_evicted_files – HTCondor Manual</p>
<p>Inspect the file(s) that HTCondor is holding on to as a result of a job being evicted when <b>when_to_transfer_output = ON_EXIT_OR_EVICT</b>, or checkpointing when <b>CheckpointExitCode</b> is set.</p>

 <h2>SYNOPSIS</h2>
<pre><code>condor_evicted_files [COMMAND] &lt;clusterID&gt;.&lt;procID&gt;[ &lt;clusterID.&lt;procID&gt;]*</code></pre><h2>DESCRIPTION</h2>
<p>Print the directory or directories HTCondor is using to store files for the specified job or jobs. COMMAND may be one of <i>dir</i>, <i>list</i>, or <i>get</i>:</p> <ul> <li><i>dir</i>: Print the directory (for each job) in which the file(s) are stored.</li> <li><i>list</i>: List the contents of the directory (for each job).</li> <li><i>get</i>: Copy the contents of the directory to a subdirectory named after each job's ID.</li>
</ul><h2>GENERAL REMARKS</h2>
<p>The tool presently has a number of limitations:</p> <ul> <li>It must be run the same machine as the job's schedd.</li> <li>The schedd must NOT have ALTERNATE_JOB_SPOOL set</li> <li>You can't name the destination directory for the <i>get</i> command.</li> <li>The tool can't distinguish between an invalid job ID and a job for which HTCondor never held any files.</li>
</ul><h2>EXIT STATUS</h2>
<p>Returns 0 on success.</p> <h2>AUTHOR</h2>
<p>Center for High Throughput Computing, University of Wisconsin-Madison</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
