---

title: "stg-goto(1)"
name: "stg-goto"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-goto/"
description: "stg-goto – Go to patch by pushing or popping as necessary"
---

<p>stg-goto – Go to patch by pushing or popping as necessary</p> <h2>SYNOPSIS</h2>
<pre><code>stg goto [OPTIONS] &lt;patch&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Go to patch by pushing or popping as necessary</p> <h2>OPTIONS</h2>
<p>-k, --keep</p>
<p>Keep the local changes</p>
<p>-m, --merged</p>
<p>Check for patches merged upstream</p>
<p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p>
<p>--conflicts[=&lt;policy&gt;]</p>
<p>Either &quot;allow&quot; or &quot;disallow&quot; pushing a patch with conflicts.</p><p>Using <b>--conflicts=allow</b> (or just <b>--conflicts</b>) allows pushing a patch that may result in unresolved merge conflicts. The patch will be pushed and files with conflicts will be left with conflict markers to be resolved manually; or the operation undone with <b>stg undo --hard</b>. This is the default behavior and also corresponds to the &quot;stgit.push.allow-conflicts&quot; variable being set to &quot;true&quot;.</p>
<p>Using <b>--conflicts=disallow</b> disallows pushing any patch that would result in merge conflicts. The operation will stop on the last patch that can be pushed without conflicts. This behavior can be configured by setting &quot;stgit.push.allow-conflicts&quot; to &quot;false&quot;.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
