---
title: "update-cracklib(8)"
name: "update-cracklib"
section: "8"
letter: "u"
url: "/docs/linux/man/8-update-cracklib/"
description: "update-cracklib – Regenerate cracklib dictionary"
---

<p>update-cracklib – Regenerate cracklib dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>update-cracklib</code></pre><h2>DESCRIPTION</h2>
<p><b>update-cracklib</b> builds a compressed and accumulated version of wordlists stored in the directories given in cracklib's configuration file /etc/cracklib/cracklib.conf. Programs using cracklib2 need this database to be of any use.</p>
 <h2>RESULT</h2>
<p><b>update-cracklib</b> prints out two numbers: the number of words read from the ASCII dictionaries and the number of words eventually written into the cracklib database; if no error occurred, these should be equal.</p>
<p>0 is returned on success, otherwise an error message is printed to standard error and -1 is returned.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/etc/cracklib/cracklib.conf</b></dt> 
<dd>shell script that sets <b>cracklib_dictpath_src</b> which must be a space separated list of source dictionary files.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>cracklib</b>(3), <b>crack_mkdict</b>(8)</p>
 <h2>AUTHOR</h2>
<p>This program and manual page was written by Martin Pitt &lt;martin@piware.de&gt; for the Debian GNU/Linux System (but may be used by others).</p>
