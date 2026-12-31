---

title: "masktest(1)"
name: "masktest"
section: "1"
letter: "m"
url: "/docs/linux/man/1-masktest/"
description: "masktest – Find differences in wildcard matching between Samba's implementation and that of a remote server."
---

<p>masktest – Find differences in wildcard matching between Samba's implementation and that of a remote server.</p> <h2>SYNOPSIS</h2>
<pre><code>masktest {//server/share} [-U user%pass] [-d debuglevel] [-W workgroup] [-n numloops] [-s seed] [-a] [-E] [-M max protocol] [-f filechars] [-m maskchars] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>masktest is a utility for detecting differences in behaviour between Samba's own implementation and that of a remote server. It will run generate random filenames/masks and check if these match the same files they do on the remote file as they do on the local server. It will display any differences it finds.</p>
<p>This utility is used by the Samba team to find differences in behaviour between Samba and Windows servers.</p> <h2>OPTIONS</h2>
<p>-U user%pass</p>
<p>Specify the user and password to use when logging on on the shares. This parameter can be specified twice (once for the first server, once for the second).</p>
<p>-s seed</p>
<p>Seed the random number generator with the specified value.</p>
<p>-n numops</p>
<p>Set the number of operations to perform.</p>
<p>-a</p>
<p>Print the operations that are performed.</p>
<p>-M max_protocol</p>
<p>Maximum protocol to use.</p>
<p>-f</p>
<p>Specify characters that can be used when generating file names. Default: abcdefghijklm.</p>
<p>-E</p>
<p>Abort when difference in behaviour is found.</p>
<p>-m maskchars</p>
<p>Specify characters used for wildcards.</p>
<p>-v</p>
<p>Be verbose</p> <h2>VERSION</h2>
<p>This man page is correct for version 4.0 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>Samba</p> <h2>AUTHOR</h2>
<p>This utility is part of the <b>Samba</b>[1] suite, which is developed by the global <b>Samba Team</b>[2].</p>
<p>masktest was written by Andrew Tridgell.</p>
<p>This manpage was written by Jelmer Vernooij.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Samba</dd>
</dl>
<p>http://www.samba.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>Samba Team</dd>
</dl>
<p>http://www.samba.org/samba/team/</p>
