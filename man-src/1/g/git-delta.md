---

title: "git-delta(1)"
name: "git-delta"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-delta/"
description: "git-delta – Lists changed files"
---

<p><b>git-delta</b> - Lists changed files</p> <h2>SYNOPSIS</h2>
<pre><code>git-delta [&lt;branch&gt;] [&lt;filter&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Lists all files that differ from a branch. By default, lists files that have been added, copied, or modified as compared to the configured default branch.</p> <h2>EXAMPLES</h2>
<p>Lists all modified and renamed files vs. <b>main</b>:</p>
<dl> 
 
<dd> <pre>$ git delta main MR</pre> </dd> 
 

</dl>
<p>Lists all deleted files vs. <b>example</b>:</p>
<dl> 
 
<dd> <pre>$ git delta example D</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Ivan Malopinsky &lt;<i>hello@imsky.co</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
