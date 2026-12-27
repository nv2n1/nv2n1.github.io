---
title: "git-utimes(1)"
name: "git-utimes"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-utimes/"
description: "git-utimes – Change files modification time to their last commit date"
---

<p><b>git-utimes</b> - Change files modification time to their last commit date</p> <h2>SYNOPSIS</h2>
<pre><code>git-utimes [--newer]</code></pre><h2>DESCRIPTION</h2>
<p>Change files modification time to their last commit date. Does not touch files that are in the working tree or index.</p> <h2>OPTIONS</h2>
<p>--newer</p>
<p>Preserves the original modification time of files that were committed from the local repo, by only touching files that are newer than their last commit date.</p> <h2>EXAMPLES</h2>
<p>Update all files' modification time to their last commit date, except those in working tree or index:</p>
<dl> 
 
<dd> <pre>$ git utimes</pre> </dd> 
 

</dl>
<p>As above, but preserve original modification time of files that were committed from local repo:</p>
<dl> 
 
<dd> <pre>$ git utimes --newer</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Vitaly Chikunov &lt;<i>vt@altlinux.org</i>&gt;, inspired by Stackexchange comments. Updated by Bill Wood &lt;<i>wpwoodjr@gmail.com</i>&gt; to add <b>--newer</b> flag and ignore files in the working tree or index.</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
