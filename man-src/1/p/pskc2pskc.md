---
title: "pskc2pskc(1)"
name: "pskc2pskc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pskc2pskc/"
description: "pskc2pskc – Convert a PSKC file to standard format"
---

<p>pskc2pskc – Convert a PSKC file to standard format</p> <h2>SYNOPSIS</h2>
<pre><code>pskc2pskc [options] &lt;FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>pskc2pskc</b> reads a PSKC file in any of the supported formats, optionally decrypts any encrypted information and outputs a PSKC file in the RFC 6030 format, optionally encrypting the file.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage summary.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information.</dd>
</dl><dl> 
<dt><b>-o FILE, --output FILE</b></dt> 
<dd>By default <b>pskc2pskc</b> writes a PSKC file to stdout. This option can be used to save to a file instead.</dd>
</dl><dl> 
<dt><b>-p PASS/FILE, --password PASS/FILE, --passwd PASS/FILE</b></dt> 
<dd>The password to use for decryption. If the argument refers to a file the password is read from the file instead.</dd>
</dl><dl> 
<dt><b>-s KEY/FILE, --secret KEY/FILE</b></dt> 
<dd>A hex encoded encryption key or a file containing the binary (raw data, not encoded) key used for decryption.</dd>
</dl><dl> 
<dt><b>--new-password PASS/FILE, --new-passwd PASS/FILE</b></dt> 
<dd>Output an encrypted PSKC file that is protected with the specified password (or read the password from the file if a file argument was specified).</dd>
</dl><dl> 
<dt><b>--new-secret KEY/FILE</b></dt> 
<dd>Ensure that the output PSKC file is encrypted with the specified key value. The key can be provided as a hex-encoded value or point to a file that contains the binary value of the key.</dd>
</dl><h2>Author</h2>
<p>Arthur de Jong</p> <h2>Copyright</h2>
<p>2014-2025 Arthur de Jong</p>
