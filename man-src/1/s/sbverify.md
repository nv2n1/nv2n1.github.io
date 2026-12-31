---

title: "sbverify(1)"
name: "sbverify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sbverify/"
description: "sbverify – UEFI secure boot verification tool"
---

<p>sbverify – UEFI secure boot verification tool</p> <h2>SYNOPSIS</h2>
<pre><code>sbverify [options] --cert &lt;certfile&gt; &lt;efi-boot-image&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Verify a UEFI secure boot image.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cert</b> &lt;certfile&gt;</dt> 
<dd>certificate (x509 certificate)</dd> 
<dt><b>--list</b></dt> 
<dd>list all signatures (but don't verify)</dd> 
<dt><b>--detached</b> &lt;file&gt;</dt> 
<dd>read signature from &lt;file&gt;, instead of looking for an embedded signature</dd>
</dl>
