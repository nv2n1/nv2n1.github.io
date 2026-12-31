---

title: "regtree(1)"
name: "regtree"
section: "1"
letter: "r"
url: "/docs/linux/man/1-regtree/"
description: "regtree – Text-mode registry viewer"
---

<p>regtree – Text-mode registry viewer</p> <h2>SYNOPSIS</h2>
<pre><code>regtree [--help] [--backend=BACKEND] [--fullpath] [--no-values] [--credentials=CREDENTIALS] [location]</code></pre><h2>DESCRIPTION</h2>
<p>The regtree utility prints out all the contents of a Windows registry file. Subkeys are printed with one level more indentation than their parents.</p> <h2>OPTIONS</h2>
<p>--help</p>
<p>Show list of available options.</p>
<p>--backend BACKEND</p>
<p>Name of backend to load. Possible values are: creg, regf, dir and rpc. The default is <i>dir</i>.</p>
<p>--credentials=CREDENTIALS</p>
<p>Credentials to use, if any. Password should be separated from user name by a percent sign.</p>
<p>--fullpath</p>
<p>Print the full path to each key instead of only its name.</p>
<p>--no-values</p>
<p>Don't print values, just keys.</p> <h2>VERSION</h2>
<p>This man page is correct for version 4.0 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>gregedit, regshell, regdiff, regpatch, samba</p> <h2>AUTHOR</h2>
<p>This utility is part of the <b>Samba</b>[1] suite, which is developed by the global <b>Samba Team</b>[2].</p>
<p>This manpage and regtree were written by Jelmer Vernooij.</p> <h2>NOTES</h2>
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
