---

title: "git-psykorebase(1)"
name: "git-psykorebase"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-psykorebase/"
description: "git-psykorebase – Rebase a branch with a merge commit"
---

<p><b>git-psykorebase</b> - Rebase a branch with a merge commit</p> <h2>SYNOPSIS</h2>
<pre><code>git-psykorebase &lt;target_branch&gt; [&lt;feature_branch&gt;] [--no-ff]
git-psykorebase --continue</code></pre><h2>DESCRIPTION</h2>
<p>Rebase the <b>feature_branch</b> on top of the <b>target_branch</b>, the <b>feature_branch</b> defaults to the current one.</p> <h2>OPTIONS</h2>
<p><b>--no-ff</b> Force a commit message even if there are no conflicts.</p>
<p><b>--continue</b> Continue the rebase after conflicts have been resolved.</p> <h2>EXAMPLES</h2>
<p>Rebase current branch on top of master:</p>
<dl> 
 
<dd> <pre>$ git psykorebase master --no-ff</pre> </dd> 
 

</dl>
<p>Handle conflicts:</p>
<dl> 
 
<dd> <pre>$ git add README.md</pre> </dd> 
 

</dl>
<p>Continue rebase:</p>
<dl> 
 
<dd> <pre>$ git psykorebase --continue</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Rémy Hubscher &lt;<i>hubscher.remy@gmail.com</i>&gt;</p>
<p>Based on Benoît Bryon &lt;<i>benoit@marmelune.net</i>&gt; implementation in Python.</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
<p>&lt;<i>https://github.com/benoitbryon/psykorebase</i>&gt;</p>
