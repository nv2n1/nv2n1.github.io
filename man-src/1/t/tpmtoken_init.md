---

title: "tpmtoken_init(1)"
name: "tpmtoken_init"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpmtoken_init/"
description: "tpmtoken_init – initialize the user's TPM PKCS#11 data store"
---

<p><br/>
TPM Management - tpmtoken_init
</p><h2>NAME</h2>
<p>tpmtoken_init - initialize the user's TPM PKCS#11 data store</p> <h2>SYNOPSIS</h2>
<pre><code>tpmtoken_init [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpmtoken_init</b> initializes the user's TPM PKCS#11 data store so that applications can exploit the TPM capabilities through the PKCS#11 interface.</p>
<p>PKCS#11 requires a password (or PIN) for the Security Officer (SO) and the User. The SO is responsible for initializing the token and setting the User password (or PIN).</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-k</b>, <b>--token</b> STRING</dt> 
<dd>Use STRING to identify the label of the PKCS#11 token to be used</dd> 
<dt><b>-y</b>, <b>--yes</b></dt> 
<dd>Assume an answer of yes for any confirmation prompts that would normally be asked  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpmtoken_setpasswd/">tpmtoken_setpasswd</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_import/">tpmtoken_import</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_objects/">tpmtoken_objects</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_protect/">tpmtoken_protect</a></b>(1)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
