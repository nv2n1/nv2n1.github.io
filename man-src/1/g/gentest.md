---

title: "gentest(1)"
name: "gentest"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gentest/"
description: "gentest – Run random generic SMB operations against two SMB servers and show the differences in behavior"
---

<p>gentest – Run random generic SMB operations against two SMB servers and show the differences in behavior</p> <h2>SYNOPSIS</h2>
<pre><code>gentest {//server1/share1} {//server2/share2} {-U user%pass} {-U user%pass} [-s seed] [-o numops] [-a] [-A] [-i FILE] [-O] [-S FILE] [-L] [-F] [-C] [-X]</code></pre><h2>DESCRIPTION</h2>
<p>gentest is a utility for detecting differences in behaviour between SMB servers. It will run a random set of generic operations against <i>//server1/share1</i> and then the same random set against <i>//server2/share2</i> and display the differences in the responses it gets.</p>
<p>This utility is used by the Samba team to find differences in behaviour between Samba and Windows servers.</p> <h2>OPTIONS</h2>
<p>-U user%pass</p>
<p>Specify the user and password to use when logging on on the shares. This parameter is mandatory and has to be specified twice.</p>
<p>-s seed</p>
<p>Seed the random number generator with the specified value.</p>
<p>-o numops</p>
<p>Set the number of operations to perform.</p>
<p>-a</p>
<p>Print the operations that are performed.</p>
<p>-A</p>
<p>Backtrack to find minimal number of operations required to make the response to a certain call differ.</p>
<p>-i FILE</p>
<p>Specify a file containing the names of fields that have to be ignored (such as time fields). See below for a description of the file format.</p>
<p>-O</p>
<p>Enable oplocks.</p>
<p>-S FILE</p>
<p>Set preset seeds file. The default is gentest_seeds.dat.</p>
<p>-L</p>
<p>Use preset seeds</p>
<p>-F</p>
<p>Fast reconnect (just close files)</p>
<p>-C</p>
<p>Continuous analysis mode</p>
<p>-X</p>
<p>Analyse even when the test succeeded.</p> <h2>VERSION</h2>
<p>This man page is correct for version 4.0 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>Samba</p> <h2>AUTHOR</h2>
<p>This utility is part of the <b>Samba</b>[1] suite, which is developed by the global <b>Samba Team</b>[2].</p>
<p>gentest was written by Andrew Tridgell.</p>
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
