---

title: "tpmtoken_objects(1)"
name: "tpmtoken_objects"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tpmtoken_objects/"
description: "tpmtoken_objects – display the objects in the user's TPM PKCS#11 data store"
---

<p><br/>
TPM Management - tpmtoken_objects
</p><h2>NAME</h2>
<p>tpmtoken_objects - display the objects in the user's TPM PKCS#11 data store</p> <h2>SYNOPSIS</h2>
<pre><code>tpmtoken_objects [ OPTION ]</code></pre><h2>DESCRIPTION</h2>
<p><b>tpmtoken_objects</b> displays information about the PKCS#11 objects that are in the user's data store.</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display command usage info.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display command version info.</dd> 
<dt><b>-l</b>, <b>--log</b> [none|error|info|debug]</dt> 
<dd>Set logging level.</dd> 
<dt><b>-k</b>, <b>--token</b> STRING</dt> 
<dd>Use STRING to identify the label of the PKCS#11 token to be used</dd> 
<dt><b>-p</b>, <b>--public</b></dt> 
<dd>Display only public objects</dd> 
<dt><b>-x</b>, <b>--extended</b></dt> 
<dd>Display additional information about an object not displayed by default  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tpmtoken_init/">tpmtoken_init</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_setpasswd/">tpmtoken_setpasswd</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_import/">tpmtoken_import</a></b>(1), <b><a href="/docs/linux/man/1-tpmtoken_protect/">tpmtoken_protect</a></b>(1)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;trousers-users@lists.sourceforge.net&gt;</p>
