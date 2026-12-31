---

title: "regshell(1)"
name: "regshell"
section: "1"
letter: "r"
url: "/docs/linux/man/1-regshell/"
description: "regshell – Windows registry file browser using readline"
---

<p>regshell – Windows registry file browser using readline</p> <h2>SYNOPSIS</h2>
<pre><code>regshell [--help] [--backend=BACKEND] [--credentials=CREDENTIALS] [location]</code></pre><h2>DESCRIPTION</h2>
<p>regshell is a utility that lets you browse thru a Windows registry file as if you were using a regular unix shell to browse thru a file system.</p> <h2>OPTIONS</h2>
<p>--help</p>
<p>Show list of available options.</p>
<p>--backend BACKEND</p>
<p>Name of backend to load. Possible values are: creg, regf, dir and rpc. The default is <i>dir</i>.</p>
<p>--credentials=CREDENTIALS</p>
<p>Credentials to use, if any. Password should be separated from user name by a percent sign.</p> <h2>COMMANDS</h2>
<p>ck|cd &lt;keyname&gt;</p>
<p>Go to the specified subkey.</p>
<p>ch|predef [predefined-key-name]</p>
<p>Go to the specified predefined key.</p>
<p>list|ls</p>
<p>List subkeys and values of the current key.</p>
<p>mkkey|mkdir &lt;keyname&gt;</p>
<p>Create a key with the specified <i>keyname</i> as a subkey of the current key.</p>
<p>rmval|rm &lt;valname&gt;</p>
<p>Delete the specified value.</p>
<p>rmkey|rmdir &lt;keyname&gt;</p>
<p>Delete the specified subkey recursively.</p>
<p>pwd|pwk</p>
<p>Print the full name of the current key.</p>
<p>set|update</p>
<p>Update the value of a key value. Not implemented at the moment.</p>
<p>help|?</p>
<p>Print a list of available commands.</p>
<p>exit|quit</p>
<p>Leave regshell.</p> <h2>EXAMPLES</h2>
<p>Browsing thru a nt4 registry file</p>
 <pre><b>regshell -b nt4 NTUSER.DAT</b>
$$$PROTO.HIV&gt; <b>ls</b>
K AppEvents
K Console
K Control Panel
K Environment
K Identities
K Keyboard Layout
K Network
K Printers
K Software
K UNICODE Program Groups
K Windows 3.1 Migration Status
$$$PROTO.HIV&gt; <b>exit</b></pre> <p>Listing the subkeys of HKEY_CURRENT_USER\AppEvents on a remote computer:</p>
 <pre><b>regshell --remote=ncacn_np:aurelia -c &quot;jelmer%secret&quot;</b>
HKEY_CURRENT_MACHINE&gt; <b>predef HKEY_CURRENT_USER</b>
HKEY_CURRENT_USER&gt; <b>cd AppEvents</b>
Current path is: HKEY_CURRENT_USER\AppEvents
HKEY_CURRENT_USER\AppEvents&gt; <b>ls</b>
K EventLabels
K Schemes
HKEY_CURRENT_USER\AppEvents&gt; <b>exit</b></pre> <h2>VERSION</h2>
<p>This man page is correct for version 4.0 of the Samba suite.</p> <h2>SEE ALSO</h2>
<p>regtree, regdiff, regpatch, gregedit, samba</p> <h2>AUTHOR</h2>
<p>This utility is part of the <b>Samba</b>[1] suite, which is developed by the global <b>Samba Team</b>[2].</p>
<p>This manpage and regshell were written by Jelmer Vernooij.</p> <h2>NOTES</h2>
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
