---
title: "timed-process(1)"
name: "timed-process"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timed-process/"
description: "timed-process – Run background process for limited amount of time"
---

<p>timed-process – Run background process for limited amount of time</p> <h2>SYNOPSIS</h2>
<pre><code>    timed-process [-e exit_status] timeout command [&lt;arg&gt; [&lt;arg&gt; ...]]</code></pre><h2>DESCRIPTION</h2>
<p>This script runs <i>command</i> for a specified amount of time and if it doesn't finish, it kills the process. If <i>command</i> runs and exits before the given timeout, <b>timed-process</b> returns the exit value of <i>command</i>. If <i>command</i> did not exit before <i>timeout</i> seconds, then <b>timed-process</b> will kill the process and returns an exit value of 255, unless the -e command line option is set, which instructs <b>timed-process</b> to return a different exit value. This allows the user of <b>timed-process</b> to determine if the process ended normally or was killed.</p>
