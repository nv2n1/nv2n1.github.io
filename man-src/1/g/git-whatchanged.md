---

title: "git-whatchanged(1)"
name: "git-whatchanged"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-whatchanged/"
description: "git-whatchanged – Show logs with differences each commit introduces"
---

<p>git-whatchanged – Show logs with differences each commit introduces</p> <h2>SYNOPSIS</h2>
<pre><code>git whatchanged &lt;option&gt;...</code></pre><h2>WARNING</h2>
<p><b>git</b> <b>whatchanged</b> has been deprecated and is scheduled for removal in a future version of Git, as it is merely <b>git</b> <b>log</b> with different defaults.</p> <h2>DESCRIPTION</h2>
<p>Shows commit logs and diff output each commit introduces.</p>
<p>New users are encouraged to use <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) instead. The <b>whatchanged</b> command is essentially the same as <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) but defaults to showing the raw format diff output and skipping merges:</p>
 <pre>git log --raw --no-merges</pre> 
<p>The command is primarily kept for historical reasons; fingers of many people who learned Git long before <b>git</b> <b>log</b> was invented by reading the Linux kernel mailing list are trained to type it.</p> <h2>EXAMPLES</h2>
<p><b>git</b> <b>whatchanged</b> <b>-p</b> <b>v2.6.12</b><b>..</b> <b>include/scsi</b> <b>drivers/scsi</b></p>
<p>Show as patches the commits since version <i>v2.6.12</i> that changed any file in the include/scsi or drivers/scsi subdirectories</p>
<p><b>git</b> <b>whatchanged</b> <b>--since=</b>&quot;2 <b>weeks</b> <b>ago</b>&quot; <b>--</b> <b>gitk</b></p>
<p>Show the changes during the last two weeks to the file <i>gitk</i>. The &quot;--&quot; is necessary to avoid confusion with the <b>branch</b> named <i>gitk</i></p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
