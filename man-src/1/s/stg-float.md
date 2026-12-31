---

title: "stg-float(1)"
name: "stg-float"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-float/"
description: "stg-float – Push patches to the top, even if applied"
---

<p>stg-float – Push patches to the top, even if applied</p> <h2>SYNOPSIS</h2>
<pre><code>stg float [OPTIONS] &lt;patch&gt;...
stg float [OPTIONS] &lt;-S|--series&gt; &lt;file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Push patches to the top, even if applied.</p>
<p>Float one or more patches to be the topmost applied patches. The patches to be floated may currently be either applied or unapplied. The necessary pop and push operations will be performed to float the named patches. Patches not specified will remain applied or unapplied as they were prior to the float operation.</p> <h2>OPTIONS</h2>
<p>--noapply</p>
<p>Reorder patches without reapplying any patches</p>
<p>-S &lt;file&gt;, --series=&lt;file&gt;</p>
<p>Rearrange according to a series &lt;file&gt;</p>
<p>-k, --keep</p>
<p>Keep the local changes</p>
<p>--committer-date-is-author-date</p>
<p>Instead of using the current time as the committer date, use the author date of the commit as the committer date.</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
