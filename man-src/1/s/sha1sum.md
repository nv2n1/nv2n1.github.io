---

title: "sha1sum(1)"
name: "sha1sum"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sha1sum/"
description: "sha1sum – compute and check SHA1 message digest"
---

<p>sha1sum – compute and check SHA1 message digest</p> <h2>SYNOPSIS</h2>
<pre><code>sha1sum [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Print or check SHA1 (160-bit) checksums. Legacy interface to the cksum utility.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<dl> 
<dt><b>-b, --binary</b></dt> 
<dd>read in binary mode</dd> 
<dt><b>-c, --check</b></dt> 
<dd>read checksums from the FILEs and check them</dd> 
<dt><b>--tag</b></dt> 
<dd>create a BSD-style checksum</dd> 
<dt><b>-t, --text</b></dt> 
<dd>read in text mode (default)</dd> 
<dt><b>-z, --zero</b></dt> 
<dd>end each output line with NUL, not newline, and disable file name escaping</dd>
</dl> <h3>The following five options are useful only when verifying checksums:</h3>
<dl> 
<dt><b>--ignore-missing</b></dt> 
<dd>don't fail or report status for missing files</dd> 
<dt><b>--quiet</b></dt> 
<dd>don't print OK for each successfully verified file</dd> 
<dt><b>--status</b></dt> 
<dd>don't output anything, status code shows success</dd> 
<dt><b>--strict</b></dt> 
<dd>exit non-zero for improperly formatted checksum lines</dd> 
<dt><b>-w, --warn</b></dt> 
<dd>warn about improperly formatted checksum lines</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>The sums are computed as described in FIPS-180-1. When checking, the input should be a former output of this program. The default mode is to print a line with: checksum, a space, a character indicating input mode ('*' for binary, ' ' for text or where binary is insignificant), and name for each FILE.</p>
<p>There is no difference between binary mode and text mode on GNU systems.</p> <h2>BUGS</h2>
<p>Do not use the MD5 algorithm for security related purposes. Instead, use an SHA-2, SHA-3, or BLAKE2 algorithm, implemented in the <b><a href="/docs/linux/man/1-cksum/">cksum</a></b>(1) program.</p> <h2>AUTHOR</h2>
<p>Written by Ulrich Drepper, Scott Miller, and David Madore.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cksum/">cksum</a></b>(1)</p>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/sha1sum&gt; <br/> or available locally via: info '(coreutils) sha1sum invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
