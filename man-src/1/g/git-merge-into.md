---

title: "git-merge-into(1)"
name: "git-merge-into"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-merge-into/"
description: "git-merge-into – Merge one branch into another"
---

<p><b>git-merge-into</b> - Merge one branch into another</p> <h2>SYNOPSIS</h2>
<pre><code>git merge-into [src] &lt;dest&gt; [--ff-only]</code></pre><h2>DESCRIPTION</h2>
<p>Merge one branch into another, and keep yourself on current branch. If src branch not given, it will merge current one to dest.</p> <h2>OPTIONS</h2>
<p>&lt;src&gt;</p>
<p>The name of the branch will be merged into. If this not given, use current branch as default.</p>
<p>&lt;dest&gt;</p>
<p>The name of the branch to merge into.</p>
<p>--ff-only</p>
<p>Refuse to merge and exit with a non-zero status unless the current HEAD is already up-to-date or the merge can be resolved as a fast-forward.</p> <h2>EXAMPLES</h2>
<p>Assume the following history exists and the current branch is src:</p>
<dl> 
 
<dd> <pre>                 A---B---C src(current)
                /
           D---E---F---G dest</pre> </dd> 
 

</dl>
<p>After running <b>git merge-into dest</b>, it will look like this:</p>
<dl> 
 
<dd> <pre>                A---B---C src(current)
                /         \
           D---E---F---G---H dest</pre> </dd> 
 

</dl>
<p>The <b>H</b> commit will record the merge result, just like what <b>git merge</b> does. And <b>src</b> is still the current branch.</p>
<p>The default implementation of <b>merge-into</b> use <b>git checkout</b> and <b>git merge</b>, which may cause temporary change in the working tree. If you make sure your branch can be merged fast-forward, add <b>--ff-only</b> to avoid files change.</p> <h2>AUTHOR</h2>
<p>Written by spacewander &lt;<i>spacewanderlzx@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
