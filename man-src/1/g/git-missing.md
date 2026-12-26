---

title: "git-missing(1)"
name: "git-missing"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-missing/"
description: "git-missing – Show commits missing from another branch"
---

<p><b>git-missing</b> - Show commits missing from another branch</p> <h2>SYNOPSIS</h2>
<pre><code>git-missing [&lt;first branch&gt;] &lt;second branch&gt; [&lt;git log options&gt;] [[--] &lt;path&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Shows commits that are in either of two branches but not both. Useful for seeing what would come across in a merge or push. Optionally, the comparison can be limited to specific paths.</p> <h2>OPTIONS</h2>
<p>[&lt;first branch&gt;]</p>
<p>First branch to compare. If not specified, defaults to currently checked out branch.</p>
<p>&lt;second branch&gt;</p>
<p>Second branch to compare.</p>
<p>[&lt;git log options&gt;]</p>
<p>Any flags that should be passed to 'git log', such as --no-merges.</p>
<p>[[--] &lt;path&gt;...]</p>
<p>Optional path specifications (pathspec) to limit the comparison to specific files or directories. For more details about the pathspec syntax, see the pathspec entry in gitglossary[7] <i>https://git-scm.com/docs/gitglossary#Documentation/gitglossary.txt-aiddefpathspecapathspec</i>.</p> <h2>EXAMPLES</h2>
<p>Show commits on either my current branch or master but not both:</p>
<dl> 
 
<dd> <pre>$ git missing master
&lt; d14b8f0 only on current checked out branch
&gt; 97ef387 only on master</pre> </dd> 
 

</dl>
<p>Show commits on either branch foo or branch bar but not both:</p>
<dl> 
 
<dd> <pre>$ git missing foo bar
&lt; b8f0d14 only on foo
&gt; f38797e only on bar</pre> </dd> 
 

</dl>
<p>Show commits on either my current branch or master but not both, limited to the src/ directory:</p>
<dl> 
 
<dd> <pre>$ git missing master -- src/
&lt; ed52989 only on current checked out branch, in src/ directory
&gt; 7988c4b only on master, in src/ directory</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Nate Jones &lt;<i>nate@endot.org</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
