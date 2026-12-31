---

title: "tpmtoken_setpasswd(1)"
name: "tpmtoken_setpasswd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpmtoken_setpasswd/"
description: "tpmtoken_setpasswd – change the password(s) associated with the user's TPM PKCS#11 data store"
---

<p><br/>
TPM Management - tpmtoken_setpasswd
</p><h2>NAME</h2>
<p>tpmtoken_setpasswd - change the password(s) associated with the user's TPM PKCS#11 data store</p> <h2>SYNOPSIS</h2>
<pre><code>tpmtoken_setpasswd [ OPTION ]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpmtoken_setpasswd</b> is used to change the password(s) associated with the user's data store.</p>
<p>PKCS#11 requires a password (or PIN) for the Security Officer (SO) and the User. The SO and User password are set when the data store is initialized. This command will allow the user change either password.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-k</b>, <b>--token</b> STRING</dt> 
<dd>Use STRING to identify the label of the PKCS#11 token to be used</dd> 
<dt><b>-s</b>, <b>--security-officer</b></dt> 
<dd>Set the Security Officer password instead of the User password  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpmtoken_init/">tpmtoken_init</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_import/">tpmtoken_import</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_objects/">tpmtoken_objects</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_protect/">tpmtoken_protect</a></b>(1)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
