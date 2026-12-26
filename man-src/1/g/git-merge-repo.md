---

title: "git-merge-repo(1)"
name: "git-merge-repo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-merge-repo/"
description: "git-merge-repo – Merge two repo histories"
---

<p><b>git-merge-repo</b> - Merge two repo histories</p> <h2>SYNOPSIS</h2>
<pre><code>git-merge-repo &lt;repo&gt; &lt;branch&gt; &lt;directory&gt; [--squash]</code></pre><h2>DESCRIPTION</h2>
<p>Merges a repository's history with the current repository, inside a specified directory.</p>
<p>Optional <b>--squash</b> flag skips the full history and generates only one commit for the merge.</p> <h2>EXAMPLES</h2>
<p>Merges a local repo's <b>frontend</b> branch into the current repo's <b>web</b> folder:</p>
<dl> 
 
<dd> <pre>$ git merge-repo ../app/.git frontend web</pre> </dd> 
 

</dl>
<p>Merges a remote repo's <b>master</b> branch into the current repo's folder:</p>
<dl> 
 
<dd> <pre>$ git merge-repo git@github.com:tj/git-extras.git master .</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Ivan Malopinsky &lt;<i>hello@imsky.co</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
