---

title: "git-undo(1)"
name: "git-undo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-undo/"
description: "git-undo – Remove latest commits"
---

<p><b>git-undo</b> - Remove latest commits</p> <h2>SYNOPSIS</h2>
<pre><code>git-undo [-s, --soft, -h, --hard] [&lt;commitcount&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Removes the latest commits.</p> <h2>OPTIONS</h2>
<p>--soft or -s</p>
<p>Rolls back the commit(s) but leaves the changes in the staging area.</p>
<p>--hard or -h</p>
<p>This option wipes your commit(s), so that your changes cannot be recovered. Use with care. To avoid being confused with <b>--help</b>, there will be a confirmation when <b>-h</b> is specified.</p>
<p>&lt;commitcount&gt;</p>
<p>Number of commits to remove. Defaults to <i>1</i>, thus remove the latest commit.</p> <h2>EXAMPLES</h2>
<p>Removes the latest commit.</p>
<dl> 
 
<dd> <pre>$ git undo</pre> </dd> 
 

</dl>
<p>Removes the latest commit, restoring the staging area.</p>
<dl> 
 
<dd> <pre>$ git undo -s</pre> </dd> 
 

</dl>
<p>Remove the latest 3 commits:</p>
<dl> 
 
<dd> <pre>$ git undo 3</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Kenneth Reitz &lt;<i>me@kennethreitz.com</i>&gt; and Nick Lombard &lt;<i>github@jigsoft.co.za</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
