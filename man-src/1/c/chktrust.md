---

title: "chktrust(1)"
name: "chktrust"
section: "1"
letter: "c"
url: "/docs/linux/man/1-chktrust/"
description: "chktrust – Check the trust of a PE binary."
---

<p>chktrust – Check the trust of a PE binary.</p> <h2>SYNOPSIS</h2>
<pre><code>chktrust [options] filename</code></pre><h2>DESCRIPTION</h2>
<p>Verify if a PE binary (CLR assembly, Win32 EXE or DLL) has a valid Authenticode(r) signature that can be traced back to a trusted certificate authority (CA). This means that</p>
<dl> 
<dt>(a) the signature is valid (i.e. file integrity) and,</dt> 
 
<dt>(b) the code-signing certificate can be chained back to one of the</dt> 
<dd>certificates in the Trust store.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>-q , -quiet</i></dt> 
<dd>Quiet mode. Limited display on console.</dd> 
<dt><i>-v , -verbose</i></dt> 
<dd>Verbose mode. More details displayed on the console.</dd> 
<dt><i>-help , -h , -? , /?</i></dt> 
<dd>Display help about this tool.</dd>
</dl> <h2>KNOWN RESTRICTIONS</h2>
<p>chktrust cannot validate Authenticode signatures on CAB files.</p> <h2>AUTHOR</h2>
<p>Written by Sebastien Pouliot</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 Motus Technologies. Copyright (C) 2004 Novell. Released under BSD license.</p> <h2>MAILING LISTS</h2>
<p>Visit http://lists.ximian.com/mailman/listinfo/mono-list for details.</p> <h2>WEB SITE</h2>
<p>Visit http://www.mono-project.com for details</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-signcode/">signcode</a></b>(1), <b><a href="/docs/linux/man/1-makecert/">makecert</a></b>(1), <b><a href="/docs/linux/man/1-certmgr/">certmgr</a></b>(1), <b><a href="/docs/linux/man/1-setreg/">setreg</a></b>(1)</p>
