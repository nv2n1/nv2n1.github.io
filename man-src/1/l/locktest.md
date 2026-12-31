---

title: "locktest(1)"
name: "locktest"
section: "1"
letter: "l"
url: "/docs/linux/man/1-locktest/"
description: "locktest – Find differences in locking between two SMB servers"
---

<p>locktest – Find differences in locking between two SMB servers</p> <h2>SYNOPSIS</h2>
<pre><code>locktest {//server1/share1} {//server2/share2} [-U user%pass] [-U user%pass] [-s seed] [-o numops] [-a] [-O] [-E] [-Z] [-R range] [-B base] [-M min]</code></pre><h2>DESCRIPTION</h2>
<p>locktest is a utility for detecting differences in behaviour in locking between SMB servers. It will run a random set of locking operations against <i>//server1/share1</i> and then the same random set against <i>//server2/share2</i> and display the differences in the responses it gets.</p>
<p>This utility is used by the Samba team to find differences in behaviour between Samba and Windows servers.</p> <h2>OPTIONS</h2>
<p>-U user%pass</p>
<p>Specify the user and password to use when logging on on the shares. This parameter can be specified twice (once for the first server, once for the second).</p>
<p>-s seed</p>
<p>Seed the random number generator with the specified value.</p>
<p>-o numops</p>
<p>Set the number of operations to perform.</p>
<p>-a</p>
<p>Print the operations that are performed.</p>
<p>-A</p>
<p>Backtrack to find minimal number of operations required to make the response to a certain call differ.</p>
<p>-O</p>
<p>Enable oplocks.</p>
<p>-u</p>
<p>Hide unlock fails.</p>
<p>-E</p>
<p>enable exact error code checking</p>
<p>-Z</p>
<p>enable the zero/zero lock</p>
<p>-R range</p>
<p>set lock range</p>
<p>-B base</p>
<p>set lock base</p>
<p>-M min</p>
<p>set min lock length</p>
<p>-k</p>
<p>Use kerberos</p> <h2>VERSION</h2>
<p>This man page is correct for version 4.0 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>Samba</p> <h2>AUTHOR</h2>
<p>This utility is part of the <b>Samba</b>[1] suite, which is developed by the global <b>Samba Team</b>[2].</p>
<p>locktest was written by Andrew Tridgell.</p>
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
