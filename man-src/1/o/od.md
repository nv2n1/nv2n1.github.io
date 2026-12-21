---

title: "od(1)"
name: "od"
section: "1"
letter: "o"
url: "/docs/linux/man/1-od/"
description: "od – dump files in octal and other formats"
---

<p>od – dump files in octal and other formats</p> <h2>SYNOPSIS</h2>
<pre><code>od [OPTION]... [FILE]...
  
  od [-abcdfilosx]... [FILE]
    [[+]OFFSET[.][b]]
  
  od --traditional [OPTION]... [FILE]
    [[+]OFFSET[.][b]
    [+][LABEL][.][b]]</code></pre><h2>DESCRIPTION</h2>
<p>Write an unambiguous representation, octal bytes by default, of FILE to standard output. With more than one FILE argument, concatenate them in the listed order to form the input.</p>
<p>With no FILE, or when FILE is -, read standard input.</p>
<p>If first and second call formats both apply, the second format is assumed if the last operand begins with + or (if there are 2 operands) a digit. An OFFSET operand means <b>-j</b> OFFSET. LABEL is the pseudo-address at first byte printed, incremented when dump is progressing. For OFFSET and LABEL, a 0x or 0X prefix indicates hexadecimal; suffixes may be . for octal and b for multiply by 512.</p>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-A, --address-radix=RADIX</b></dt> 
<dd>output format for file offsets; RADIX is one of [doxn], for Decimal, Octal, Hex or None</dd> 
<dt><b>--endian={big|little}</b></dt> 
<dd>swap input bytes according the specified order</dd> 
<dt><b>-j, --skip-bytes=BYTES</b></dt> 
<dd>skip BYTES input bytes first</dd> 
<dt><b>-N, --read-bytes=BYTES</b></dt> 
<dd>limit dump to BYTES input bytes</dd> 
<dt><b>-S BYTES, --strings[=BYTES]</b></dt> 
<dd>show only NUL terminated strings of at least BYTES (default 3) printable characters</dd> 
<dt><b>-t, --format=TYPE</b></dt> 
<dd>select output format or formats</dd> 
<dt><b>-v, --output-duplicates</b></dt> 
<dd>do not use * to mark line suppression</dd> 
<dt><b>-w[BYTES], --width[=BYTES]</b></dt> 
<dd>output BYTES bytes per output line; 32 is implied when BYTES is not specified</dd> 
<dt><b>--traditional</b></dt> 
<dd>accept arguments in third form above</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl> <h3>Traditional format specifications may be intermixed; they accumulate:</h3>
<dl> 
<dt><b>-a</b></dt> 
<dd>same as <b>-t</b> a, select named characters, ignoring high-order bit</dd> 
<dt><b>-b</b></dt> 
<dd>same as <b>-t</b> o1, select octal bytes</dd> 
<dt><b>-c</b></dt> 
<dd>same as <b>-t</b> c, select printable characters or backslash escapes</dd> 
<dt><b>-d</b></dt> 
<dd>same as <b>-t</b> u2, select unsigned decimal 2-byte units</dd> 
<dt><b>-f</b></dt> 
<dd>same as <b>-t</b> fF, select floats</dd> 
<dt><b>-i</b></dt> 
<dd>same as <b>-t</b> dI, select decimal ints</dd> 
<dt><b>-l</b></dt> 
<dd>same as <b>-t</b> dL, select decimal longs</dd> 
<dt><b>-o</b></dt> 
<dd>same as <b>-t</b> o2, select octal 2-byte units</dd> 
<dt><b>-s</b></dt> 
<dd>same as <b>-t</b> d2, select decimal 2-byte units</dd> 
<dt><b>-x</b></dt> 
<dd>same as <b>-t</b> x2, select hexadecimal 2-byte units</dd>
</dl> <h3>TYPE is made up of one or more of these specifications:</h3>
<dl> 
<dt>a</dt> 
<dd>named character, ignoring high-order bit</dd> 
<dt>c</dt> 
<dd>printable character or backslash escape</dd> 
<dt>d[SIZE]</dt> 
<dd>signed decimal, SIZE bytes per integer</dd> 
<dt>f[SIZE]</dt> 
<dd>floating point, SIZE bytes per float</dd> 
<dt>o[SIZE]</dt> 
<dd>octal, SIZE bytes per integer</dd> 
<dt>u[SIZE]</dt> 
<dd>unsigned decimal, SIZE bytes per integer</dd> 
<dt>x[SIZE]</dt> 
<dd>hexadecimal, SIZE bytes per integer</dd>
</dl>
<p>SIZE is a number. For TYPE in [doux], SIZE may also be C for sizeof(char), S for sizeof(short), I for sizeof(int) or L for sizeof(long). If TYPE is f, SIZE may also be B for Brain 16 bit, H for Half precision float, F for sizeof(float), D for sizeof(double), or L for sizeof(long double).</p>
<p>Adding a z suffix to any type displays printable characters at the end of each output line.</p> <h3>BYTES is hex with 0x or 0X prefix, and may have a multiplier suffix:</h3>
<dl> 
<dt>b</dt> 
<dd>512</dd> 
<dt>KB</dt> 
<dd>1000</dd> 
<dt>K</dt> 
<dd>1024</dd> 
<dt>MB</dt> 
<dd>1000*1000</dd> 
<dt>M</dt> 
<dd>1024*1024</dd>
</dl>
<p>and so on for G, T, P, E, Z, Y, R, Q. Binary prefixes can be used, too: KiB=K, MiB=M, and so on.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>od -A x -t x1z -v</b></dt> 
<dd>Display hexdump format output</dd> 
<dt><b>od -A o -t oS -w16</b></dt> 
<dd>The default output format used by od</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jim Meyering.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-coreutils@gnu.org <br/> GNU coreutils home page: &lt;https://www.gnu.org/software/coreutils/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt; <br/> Report any translation bugs to &lt;https://translationproject.org/team/&gt;</p> <h2>SEE ALSO</h2>
<p>Full documentation &lt;https://www.gnu.org/software/coreutils/od&gt; <br/> or available locally via: info '(coreutils) od invocation'</p>
<p>Copyright © 2026 Free Software Foundation, Inc. <br/> License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;. <br/> This is free software: you are free to change and redistribute it. <br/> There is NO WARRANTY, to the extent permitted by law.</p>
