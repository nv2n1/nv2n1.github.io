---

title: "git-obliterate(1)"
name: "git-obliterate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-obliterate/"
description: "git-obliterate – rewrite past commits to remove some files"
---

<p><b>git-obliterate</b> - rewrite past commits to remove some files</p> <h2>SYNOPSIS</h2>
<pre><code>git obliterate &lt;files...&gt; [-- &lt;rev-list options...&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Completely remove some files from the repository, including past commits and tags. WARNING! This command will rewrite the history similar to <b>git rebase</b>(though it affects more). The rewritten history will have different object names for all the objects and will not converge with the original branch. So <b>avoid using it on commits that you shared</b>. And it will mess up stash, so <b>don't have stash when you run </b><b>git obliterate</b>.</p> <h2>OPTIONS</h2>
<p>You can pass rev-list options to indicate the range of commits affected. Those options need to be separated with '--' before them. Run <b>git help rev-list</b> to see the acceptable options.</p> <h2>Examples</h2>
<p>Remove .secret from the repository:</p>
<dl> 
 
<dd> <pre>$ git obliterate .secret</pre> </dd> 
 

</dl>
<p>Remove .secret from commits between origin and feature:</p>
<dl> 
 
<dd> <pre>$ git obliterate .secret -- feature ^origin</pre> </dd> 
 

</dl>
<p>Remove .secret from commit abcdefg to commit 1234567</p>
<dl> 
 
<dd> <pre>$ git obliterate .secret -- abcdefg..1234567</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by &lt;<i>brianloveswords@gmail.com</i>&gt;</p> <h2>REPORTING BUG</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
