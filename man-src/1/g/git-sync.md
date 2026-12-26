---

title: "git-sync(1)"
name: "git-sync"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-sync/"
description: "git-sync – Sync local branch with remote branch"
---

<p><b>git-sync</b> - Sync local branch with remote branch</p> <h2>SYNOPSIS</h2>
<pre><code>git sync [--soft] [--force] [ &lt;remote&gt; &lt;branch&gt; ]</code></pre><h2>DESCRIPTION</h2>
<p>Sync local branch with &lt;remote&gt;/&lt;branch&gt;.</p>
<p>When &lt;remote&gt; and &lt;branch&gt; are not specified on the command line, upstream of local branch will be used by default.</p>
<p>Tracked changes will be reset, and untracked files and directories will be removed unless you add -s(--soft).</p> <h2>OPTIONS</h2>
<p>--soft or -s</p>
<p>Add this flag if you want to preserve untracked files and directories.</p>
<p>--force or -f</p>
<p>Add this flag to disable interaction.</p> <h2>EXAMPLES</h2>
<p>Sync local branch with its upstream</p>
<dl> 
 
<dd> <pre>$ git sync</pre> </dd> 
 

</dl>
<p>Sync local branch with origin/master</p>
<dl> 
 
<dd> <pre>$ git sync origin master</pre> </dd> 
 

</dl>
<p>Sync without cleaning untracked files:</p>
<dl> 
 
<dd> <pre>$ git sync -s origin master</pre> </dd> 
 

</dl>
<p>Sync without interaction:</p>
<dl> 
 
<dd> <pre>$ git sync -f</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Takuma Yamaguchi &lt;<i>kumon0587@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
