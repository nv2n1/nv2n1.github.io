---

title: "regpatch(1)"
name: "regpatch"
section: "1"
letter: "r"
url: "/docs/linux/man/1-regpatch/"
description: "regpatch – Applies registry patches to registry files"
---

<p>regpatch – Applies registry patches to registry files</p> <h2>SYNOPSIS</h2>
<pre><code>regpatch [--help] [--backend=BACKEND] [--credentials=CREDENTIALS] [location] [patch-file]</code></pre><h2>DESCRIPTION</h2>
<p>The regpatch utility applies registry patches to Windows registry files. The patch files should have the same format as is being used by the regdiff utility and regedit32.exe from Windows.</p>
<p>If no patch file is specified on the command line, regpatch attempts to read it from standard input.</p> <h2>OPTIONS</h2>
<p>--help</p>
<p>Show list of available options.</p>
<p>--backend BACKEND</p>
<p>Name of backend to load. Possible values are: creg, regf, dir and rpc. The default is <i>dir</i>.</p>
<p>--credentials=CREDENTIALS</p>
<p>Credentials to use, if any. Password should be separated from user name by a percent sign.</p> <h2>VERSION</h2>
<p>This man page is correct for version 4.0 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>regdiff, regtree, regshell, gregedit, samba, diff, patch</p> <h2>AUTHOR</h2>
<p>This utility is part of the <b>Samba</b>[1] suite, which is developed by the global <b>Samba Team</b>[2].</p>
<p>This manpage and regpatch were written by Jelmer Vernooij.</p> <h2>NOTES</h2>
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
