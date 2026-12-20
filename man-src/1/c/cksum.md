---
title: "cksum(1)"
name: "cksum"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cksum/"
description: "cksum – compute and verify file checksums"
---

<p>cksum – compute and verify file checksums</p> <h2>SYNOPSIS</h2>
<pre><code>cksum [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Print or verify checksums. By default use the 32 bit CRC algorithm.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-a, --algorithm=TYPE</b></dt> 
<dd>select the digest type to use. See DIGEST below</dd> 
<dt><b>--base64</b></dt> 
<dd>emit base64-encoded digests, not hexadecimal</dd> 
<dt><b>-c, --check</b></dt> 
<dd>read checksums from the FILEs and check them</dd> 
<dt><b>-l, --length=BITS</b></dt> 
<dd>digest length in bits; must not exceed the max size and must be a multiple of 8 for blake2b; must be 224, 256, 384, or 512 for sha2 or sha3</dd> 
<dt><b>--raw</b></dt> 
<dd>emit a raw binary digest, not hexadecimal</dd> 
<dt><b>--tag</b></dt> 
<dd>create a BSD-style checksum (the default)</dd> 
<dt><b>--untagged</b></dt> 
<dd>create a reversed style checksum, without digest type</dd> 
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
<dt><b>--debug</b></dt> 
<dd>indicate which implementation used</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>DIGEST determines the digest algorithm and default output format:</h3>
<dl> 
<dt>sysv</dt> 
<dd>(equivalent to sum <b>-s</b>)</dd> 
<dt>bsd</dt> 
<dd>(equivalent to sum <b>-r</b>)</dd> 
<dt>crc</dt> 
<dd>(equivalent to cksum)</dd> 
<dt>crc32b</dt> 
<dd>(only available through cksum)</dd> 
<dt>md5</dt> 
<dd>(equivalent to md5sum)</dd> 
<dt>sha1</dt> 
<dd>(equivalent to sha1sum)</dd> 
<dt>sha2</dt> 
<dd>(equivalent to sha{224,256,384,512}sum)</dd> 
<dt>sha3</dt> 
<dd>(only available through cksum)</dd> 
<dt>blake2b</dt> 
<dd>(equivalent to b2sum)</dd> 
<dt>sm3</dt> 
<dd>(only available through cksum)</dd>
</dl>
<p>When checking, the input should be a former output of this program, or equivalent standalone program.</p> <h2>AUTHOR</h2>
<p>Written by Padraig Brady and Q. Frank Xia.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/cksum&gt; <br/> or available locally via: info '(coreutils) cksum invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
