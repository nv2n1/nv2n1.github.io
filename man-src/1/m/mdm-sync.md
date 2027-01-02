---
title: "mdm-sync(1)"
name: "mdm-sync"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdm-sync/"
description: "mdm-run – run a command in parallel with mdm-master"
---

<p>mdm-run – run a command in parallel with mdm-master</p>
 <h2>SYNOPSIS</h2>
<pre><code>mdm-run command
mdm-sync command</code></pre><h2>DESCRIPTION</h2>
<p><b>mdm-run</b> annotates <i>command</i> as a candidate for parallel execution. If an <b>mdm-master</b> process is present (i.e., the environment variable <b>MDM_CMD_SOCK</b> is defined), <b>mdm-run</b> submits <i>command</i> to the <b>mdm-master</b>, and it exits when the master issues the <i>command</i> to an <b>mdm-slave</b> process (which may be connected to another terminal) for execution. <b>mdm-sync</b> runs <i>command</i> in place, but it coordinates with <b>mdm-master</b> to ensure that executing <i>command</i> does not interfere with commands that are currently executing in parallel.</p>
<p>If there is no <b>mdm-master</b> process present (i.e., the environment variable <b>MDM_CMD_SOCK</b> is not defined), both <b>mdm-run</b> and <b>mdm-sync</b> simply run <i>command</i> as if you entered <i>command</i> all by itself.</p>
<p>These programs are a part of the Middleman System (mdm).</p>
 <h2>OPTIONS</h2>
<p>Neither <b>mdm-run</b> nor <b>mdm-sync</b> accepts any options.</p>
 <h2>EXIT STATUS</h2>
<p>If there is no <b>mdm-master</b> process present, the exit status of <b>mdm-run</b> is the exit status of <i>command</i>. If an <b>mdm-master</b> process is present, the exit status is 0 if and only if <i>command</i> is successfully issued to an <b>mdm-slave</b> process for execution.</p>
<p>The exit status of <b>mdm-sync</b> is always the exit status of <i>command</i>.</p>
 <h2>ENVIRONMENT</h2>
<p>The mdm system uses the following environment variable for internal communication, and thus you should not try to set them yourself.</p>
<dl> 
<dt>MDM_CMD_SOCK</dt> 
<dd><b>mdm-run</b> uses this environment variable to decide whether a <b>mdm-master</b> process is present.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See <b>mdm.screen</b>(1) for an example use of <b>mdm-run</b>.</p>
 <h2>SEE ALSO</h2>
<p><b>mdm.screen</b>(1)</p>
