---

title: "stg-uncommit(1)"
name: "stg-uncommit"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-uncommit/"
description: "stg-uncommit – Convert regular Git commits into StGit patches"
---

<p>stg-uncommit – Convert regular Git commits into StGit patches</p> <h2>SYNOPSIS</h2>
<pre><code>stg uncommit &lt;patchname-1&gt; [&lt;patchname-2&gt; ...]
stg uncommit -n number [&lt;patchname-prefix&gt;]
stg uncommit -t &lt;committish&gt; [-x]</code></pre><h2>DESCRIPTION</h2>
<p>Convert one or more Git commits from the base of the current stack into StGit patches. The original Git commits are not modified; the StGit stack extends to incorporate these commits as the bottommost applied patches. This is the opposite of <b><a href="/docs/linux/man/1-stg-commit/">stg-commit</a></b>(1).</p>
<p>By default, the number of patches to uncommit is determined by the number of patch names provided on the command line. The first provided name is used for the first patch to uncommit, i.e. for the newest patch.</p>
<p>The -n/--number option specifies the number of patches to uncommit. In this case, at most one patch name may be specified. It is used as prefix to which the patch number is appended. If no patch names are provided on the command line, StGit automatically generates names based on the first lines of the commit messages.</p>
<p>The -t/--to option specifies that all commits up to and including the given commit should be uncommitted. The -x/--exclusive option may be used to exclude the &quot;to&quot; commit.</p>
<p>Only commits with exactly one parent can be uncommitted; in other words, merge commits may not be uncommitted.</p> <h2>OPTIONS</h2>
<p>-n &lt;number&gt;, --number=&lt;number&gt;</p>
<p>Uncommit the specified number of commits</p>
<p>-t &lt;committish&gt;, --to=&lt;committish&gt;</p>
<p>Uncommit to the specified committish</p>
<p>-x, --exclusive</p>
<p>Exclude the commit specified by the <i>--to</i> option</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
