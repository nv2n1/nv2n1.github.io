---
title: "maildirmake.dovecot(1)"
name: "maildirmake-dovecot"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maildirmake-dovecot/"
description: "maildirmake.dovecot – creates maildirs and maildir subfolders"
---

<p>maildirmake.dovecot – creates maildirs and maildir subfolders</p> <h2>SYNOPSIS</h2>
<pre><code>maildirmake.dovecot directory [ owner ] </code></pre><h2>DESCRIPTION</h2>
<p><b>maildirmake.dovecot</b> creates a maildir and its maildir subfolders (cur, new, tmp). <b>directory</b> is the name of the new maildir. If <b>directory</b> exists cur, new, tmp directories are created inside it.</p>
<dl> 
<dt>You can specify <b>owner</b> to change directories ownership if you have ownership modification permission.</dt> 
 
<dt><b>maildirmake.dovecot</b> is very basic. It is strongly recommended to use <b>maildirmake</b> if you want to do serious maildir management.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show options summary and exits immediately.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-maildirmake/">maildirmake</a></b>(1). <b><a href="/docs/linux/man/5-maildir/">maildir</a></b>(5).</p> <h2>AUTHOR</h2>
<dl> 
<dt>dovecot was written by Timo Sirainen &lt;tss@iki.fi&gt;. maildirmake.dovecot script was written by Jaldhar H. Vyas</dt> 

</dl>
<p>This manual page was written by Henry Precheur &lt;henry@precheur.org&gt;, for the Debian project (but may be used by others).</p>
