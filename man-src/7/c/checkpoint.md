---
title: "checkpoint(7)"
name: "checkpoint"
section: "7"
letter: "c"
url: "/docs/linux/man/7-checkpoint/"
description: "checkpoint – force a write-ahead log checkpoint"
---

<p>CHECKPOINT – force a write-ahead log checkpoint</p> <h2>SYNOPSIS</h2>
<pre><code>CHECKPOINT</code></pre><h2>DESCRIPTION</h2>
<p>A checkpoint is a point in the write-ahead log sequence at which all data files have been updated to reflect the information in the log. All data files will be flushed to disk. Refer to Section 28.5 for more details about what happens during a checkpoint.</p>
<p>The <b>CHECKPOINT</b> command forces an immediate checkpoint when the command is issued, without waiting for a regular checkpoint scheduled by the system (controlled by the settings in Section 19.5.2). <b>CHECKPOINT</b> is not intended for use during normal operation.</p>
<p>If executed during recovery, the <b>CHECKPOINT</b> command will force a restartpoint (see Section 28.5) rather than writing a new checkpoint.</p>
<p>Only superusers or users with the privileges of the pg_checkpoint role can call <b>CHECKPOINT</b>.</p> <h2>COMPATIBILITY</h2>
<p>The <b>CHECKPOINT</b> command is a PostgreSQL language extension.</p>
