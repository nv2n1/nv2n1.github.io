---

title: "whirlpoolsum(1)"
name: "whirlpoolsum"
section: "1"
letter: "w"
url: "/docs/linux/man/1-whirlpoolsum/"
description: "whirlpoolsum – Print or check WHIRLPOOL checksums"
---

<p>whirlpoolsum – Print or check WHIRLPOOL checksums</p> <h2>DESCRIPTION</h2>
<p>Print or check WHIRLPOOL (512-bit) checksums. With no FILE, or when FILE is -, read standard input.</p> <h2>SYNOPSIS</h2>
<pre><code>    whirlpoolsum [OPTION] [FILE]...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt>-b, --binary</dt> 
<dd>read files in binary mode</dd> 
<dt>-c, --check</dt> 
<dd>read WHIRLPOOL sums from FILEs and check them</dd> 
<dt>-t, --text</dt> 
<dd>read files in text mode (default)</dd> 
<dt>-s, --status</dt> 
<dd>don't output anything, status code shows success</dd> 
<dt>-h, --help</dt> 
<dd>Print a usage message listing all available options</dd> 
<dt>-v, --version</dt> 
<dd>Print the version number, then exit successfully.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ævar Arnfjörð Bjarmason &lt;avar@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
