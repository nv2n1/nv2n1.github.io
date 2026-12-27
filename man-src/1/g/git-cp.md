---
title: "git-cp(1)"
name: "git-cp"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-cp/"
description: "git-cp – Copy a file keeping its history"
---

<p><b>git-cp</b> - Copy a file keeping its history</p> <h2>SYNOPSIS</h2>
<pre><code>git-cp &lt;current_filename&gt; &lt;destination_filename&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Copy a file keeping its git history. This allows merge conflict handling.</p> <h2>EXAMPLES</h2>
<p>Copy README into README.txt</p>
<dl> 
 
<dd> <pre>$ git cp README README.txt</pre> </dd> 
 

</dl> <h2>AUTHOR</h2>
<p>Written by Rémy Hubscher &lt;<i>hubscher.remy@gmail.com</i>&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;<i>https://github.com/tj/git-extras/issues</i>&gt;</p> <h2>SEE ALSO</h2>
<p>&lt;<i>https://github.com/tj/git-extras</i>&gt;</p>
<p>&lt;<i>https://stackoverflow.com/questions/16937359/git-copy-file-preserving-history/44036771#44036771</i>&gt;</p>
