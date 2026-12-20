---
title: "basenc(1)"
name: "basenc"
section: "1"
letter: "b"
url: "/docs/linux/man/1-basenc/"
description: "basenc – Encode/decode data and print to standard output"
---

<p>basenc – Encode/decode data and print to standard output</p> <h2>SYNOPSIS</h2>
<pre><code>basenc [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>basenc encode or decode FILE, or standard input, to standard output.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>--base64</b></dt> 
<dd>same as 'base64' program (RFC4648 section 4)</dd> 
<dt><b>--base64url</b></dt> 
<dd>file- and url-safe base64 (RFC4648 section 5)</dd> 
<dt><b>--base58</b></dt> 
<dd>visually unambiguous base58 encoding</dd> 
<dt><b>--base32</b></dt> 
<dd>same as 'base32' program (RFC4648 section 6)</dd> 
<dt><b>--base32hex</b></dt> 
<dd>extended hex alphabet base32 (RFC4648 section 7)</dd> 
<dt><b>--base16</b></dt> 
<dd>hex encoding (RFC4648 section 8)</dd> 
<dt><b>--base2msbf</b></dt> 
<dd>bit string with most significant bit (msb) first</dd> 
<dt><b>--base2lsbf</b></dt> 
<dd>bit string with least significant bit (lsb) first</dd> 
<dt><b>-d, --decode</b></dt> 
<dd>decode data</dd> 
<dt><b>-i, --ignore-garbage</b></dt> 
<dd>when decoding, ignore non-alphabet characters</dd> 
<dt><b>-w, --wrap=COLS</b></dt> 
<dd>wrap encoded lines after COLS character (default 76). Use 0 to disable line wrapping</dd> 
<dt><b>--z85</b></dt> 
<dd>ascii85-like encoding (ZeroMQ spec:32/Z85); when encoding, input length must be a multiple of 4; when decoding, input length must be a multiple of 5</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
<p>When decoding, the input may contain newlines in addition to the bytes of the formal alphabet. Use <b>--ignore-garbage</b> to attempt to recover from any other non-alphabet bytes in the encoded stream.</p> <h2>ENCODING EXAMPLES</h2> <pre>$ printf '\376\117\202' | basenc --base64
/k+C
$ printf '\376\117\202' | basenc --base64url
_k-C
$ printf '\376\117\202' | basenc --base32
7ZHYE===
$ printf '\376\117\202' | basenc --base32hex
VP7O4===
$ printf '\376\117\202' | basenc --base16
FE4F82
$ printf '\376\117\202' | basenc --base2lsbf
011111111111001001000001
$ printf '\376\117\202' | basenc --base2msbf
111111100100111110000010
$ printf '\376\117\202\000' | basenc --z85
@.FaC</pre> <pre></pre> <h2>AUTHOR</h2>
<p>Written by Simon Josefsson and Assaf Gordon.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/basenc&gt; <br/> or available locally via: info '(coreutils) basenc invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
