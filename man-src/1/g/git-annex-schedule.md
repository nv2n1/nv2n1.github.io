---
title: "git-annex-schedule(1)"
name: "git-annex-schedule"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-annex-schedule/"
description: "git-annex-schedule – get or set scheduled jobs"
---

<p>git-annex-schedule – get or set scheduled jobs</p> <h2>SYNOPSIS</h2>
<pre><code>git annex schedule repository [expression]</code></pre><h2>DESCRIPTION</h2>
<p>The git-annex-assistant(1) daemon can be configured to run scheduled jobs. This is similar to cron and anacron (and you can use them if you prefer), but has the advantage of being integrated into git-annex, and so being able to e.g., fsck a repository on a removable drive when the drive gets connected.</p>
<p>When run with an expression, configures scheduled jobs to run at a particular time. This can be used to make the assistant periodically run incremental fscks.</p>
<p>When run without an expression, outputs the current scheduled jobs for the repository.</p> <h2>EXPRESSIONS</h2>
<p>These actions are available: &quot;fsck self&quot;, &quot;fsck UUID&quot; (where UUID is the UUID of a remote to fsck). After the action comes the duration to allow the action to run, and finally the schedule of when to run it.</p>
<p>To schedule multiple jobs, separate them with &quot;; &quot;.</p>
<p>Some examples:</p>
<p> <br/> fsck self 30m every day at any time <br/> fsck self 1h every month at 3 AM <br/> fsck self 1h on day 1 of every month at any time <br/> fsck self 1h every week divisible by 2 at any time</p> <h2>OPTIONS</h2>
<dl> 
<dt>The git-annex-common-options(1) can be used.</dt> 

</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-git-annex/">git-annex</a>(1)</p>
<p>git-annex-assistant(1)</p>
<p>git-annex-expire(1)</p> <h2>AUTHOR</h2>
<p>Joey Hess &lt;id@joeyh.name&gt;</p>
