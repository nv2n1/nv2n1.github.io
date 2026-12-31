---

title: "sbvarsign(1)"
name: "sbvarsign"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbvarsign/"
description: "sbvarsign – UEFI authenticated variable signing tool"
---

<p>sbvarsign – UEFI authenticated variable signing tool</p> <h2>SYNOPSIS</h2>
<pre><code>sbvarsign [options] --key &lt;keyfile&gt; --cert &lt;certfile&gt; &lt;var-name&gt; &lt;var-data-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Sign a blob of data for use in SetVariable().</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--engine</b> &lt;eng&gt;</dt> 
<dd>use the specified engine to load the key</dd> 
<dt><b>--key</b> &lt;keyfile&gt;</dt> 
<dd>signing key (PEM-encoded RSA private key)</dd> 
<dt><b>--cert</b> &lt;certfile&gt;</dt> 
<dd>certificate (x509 certificate)</dd> 
<dt><b>--include-attrs</b></dt> 
<dd>include attrs at beginning of output file</dd> 
<dt><b>--guid</b> &lt;GUID&gt;</dt> 
<dd>EFI GUID for the variable. If omitted, EFI_IMAGE_SECURITY_DATABASE or EFI_GLOBAL_VARIABLE (depending on &lt;var-name&gt;) will be used.</dd> 
<dt><b>--attr</b> &lt;attrs&gt;</dt> 
<dd>variable attributes. One or more of: NON_VOLATILE BOOTSERVICE_ACCESS RUNTIME_ACCESS TIME_BASED_AUTHENTICATED_WRITE_ACCESS APPEND_WRITE</dd> 
<dt>Separate multiple attrs with a comma,</dt> 
<dd>default is all attributes, TIME_BASED_AUTH... is always included.</dd> 
<dt><b>--output</b> &lt;file&gt;</dt> 
<dd>write signed data to &lt;file&gt; (default &lt;var-data-file&gt;.signed)</dd>
</dl>
