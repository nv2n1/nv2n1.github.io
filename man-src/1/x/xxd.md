---

title: "xxd(1)"
name: "xxd"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xxd/"
description: "xxd – make a hex dump or do the reverse."
---

<p><i>xxd</i> - make a hex dump or do the reverse.</p> <h2>SYNOPSIS</h2>
<pre><code>xxd -h[elp]
  
  xxd [options] [infile [outfile]]
  
  xxd -r[evert] [options] [infile [outfile]]</code></pre><h2>DESCRIPTION</h2>
<p><i>xxd</i> creates a hex dump of a given file or standard input. It can also convert a hex dump back to its original binary form. Like <b><a href="/docs/linux/man/1-uuencode/">uuencode</a></b>(1) and <b><a href="/docs/linux/man/1-uudecode/">uudecode</a></b>(1) it allows the transmission of binary data in a `mail-safe' ASCII representation, but has the advantage of decoding to standard output. Moreover, it can be used to perform binary file patching.</p> <h2>OPTIONS</h2>
<p>If no <i>infile</i> is given, standard input is read. If <i>infile</i> is specified as a `<b>-</b>' character, then input is taken from standard input. If no <i>outfile</i> is given (or a `<b>-</b>' character is in its place), results are sent to standard output.</p>
<p>Note that a &quot;lazy&quot; parser is used which does not check for more than the first option letter, unless the option is followed by a parameter. Spaces between a single option letter and its parameter are optional. Parameters to options can be specified in decimal, hexadecimal or octal notation. Thus <b>-c8</b>, <b>-c 8</b>, <b>-c 010</b> and <b>-cols 8</b> are all equivalent.</p>
<dl> 
<dt><i>-a</i> | <i>-autoskip</i></dt> 
<dd>Toggle autoskip: A single '*' replaces NUL-lines. Default off.</dd> 
<dt><i>-b</i> | <i>-bits</i></dt> 
<dd>Switch to bits (binary digits) dump, rather than hex dump. This option writes octets as eight digits &quot;1&quot;s and &quot;0&quot;s instead of a normal hexadecimal dump. Each line is preceded by a line number in hexadecimal and followed by an ASCII (or EBCDIC) representation. The command line switch -p does not work with this mode. Can be combined with -i.</dd> 
<dt><i>-c cols </i>|<i> -cols cols</i></dt> 
<dd>Format &lt;<i>cols</i>&gt; octets per line. Default 16 (-i: 12, -ps: 30, -b: 6). Max 256. No maximum for -ps. With -ps, 0 results in one long line of output.</dd> 
<dt><i>-C</i> | <i>-capitalize</i></dt> 
<dd>Capitalize variable names in C include file style, when using -i.</dd> 
<dt><i>-d</i></dt> 
<dd>show offset in decimal instead of hex.</dd> 
<dt><i>-E</i> | <i>-EBCDIC</i></dt> 
<dd>Change the character encoding in the righthand column from ASCII to EBCDIC. This does not change the hexadecimal representation. The option is meaningless in combinations with -r, -p or -i.</dd> 
<dt><i>-e</i></dt> 
<dd>Switch to little-endian hex dump. This option treats byte groups as words in little-endian byte order. The default grouping of 4 bytes may be changed using <i>-g</i>. This option only applies to the hex dump, leaving the ASCII (or EBCDIC) representation unchanged. The command line switches -r, -p, -i do not work with this mode.</dd> 
<dt><i>-g bytes </i>|<i> -groupsize bytes</i></dt> 
<dd>Separate the output of every &lt;<i>bytes</i>&gt; bytes (two hex characters or eight bit digits each) by a whitespace. Specify <i>-g 0</i> to suppress grouping. &lt;<i>Bytes</i>&gt; defaults to <i>2</i> in normal mode, <i>4</i> in little-endian mode and <i>1</i> in bits mode. Grouping does not apply to PostScript or include style.</dd> 
<dt><i>-h</i> | <i>-help</i></dt> 
<dd>Print a summary of available commands and exit. No hex dumping is performed.</dd> 
<dt><i>-i</i> | <i>-include</i></dt> 
<dd>Output in C include file style. A complete static array definition is written (named after the input file), unless xxd reads from stdin. Can be combined with -b.</dd> 
<dt><i>-l len </i>|<i> -len len</i></dt> 
<dd>Stop after writing &lt;<i>len</i>&gt; octets.</dd> 
<dt><i>-n name | -name name</i></dt> 
<dd>Override the variable name output when -i is used. The array is named <i>name</i> and the length is named <i>name</i>_len.</dd> 
<dt><i>-o offset</i></dt> 
<dd>Add &lt;<i>offset</i>&gt; to the displayed file position.</dd> 
<dt><i>-p</i> | <i>-ps</i> | <i>-postscript</i> | <i>-plain</i></dt> 
<dd>Output in PostScript continuous hex dump style. Also known as plain hex dump style.</dd> 
<dt><i>-r</i> | <i>-revert</i></dt> 
<dd>Reverse operation: convert (or patch) hex dump into binary. If not writing to stdout, xxd writes into its output file without truncating it. Use the combination <i>-r -p</i> to read plain hexadecimal dumps without line number information and without a particular column layout. Additional whitespace and line breaks are allowed anywhere. Use the combination <i>-r -b</i> to read a bits dump instead of a hex dump.</dd> 
<dt><i>-R</i> <i>when</i></dt> 
<dd>In the output both the data column (hex, or bits with -b) and the character column are colored with the same color depending on the byte value. Mostly helping to differentiate printable and non-printable characters. <i><i>when</i></i> is <b>never</b>, <b>always</b>, or <b>auto</b> (default: auto). When the <b>$NO_COLOR</b> environment variable is set, colorization will be disabled.</dd> 
<dt><i>-seek offset</i></dt> 
<dd>When used after <i>-r</i>: revert with &lt;<i>offset</i>&gt; added to file positions found in hex dump.</dd> 
<dt><i>-s [+][-]seek</i></dt> 
<dd>Start at &lt;<i>seek</i>&gt; bytes abs. (or rel.) infile offset. <i>+ </i>indicates that the seek is relative to the current stdin file position (meaningless when not reading from stdin). <i>- </i>indicates that the seek should be that many characters from the end of the input (or if combined with <i>+</i>: before the current stdin file position). Without -s option, xxd starts at the current file position.</dd> 
<dt><i>-t</i></dt> 
<dd>When outputting in C include file style using -i include the terminating zero.</dd> 
<dt><i>-u</i></dt> 
<dd>Use upper-case hex letters. Default is lower-case.</dd> 
<dt><i>-v</i> | <i>-version</i></dt> 
<dd>Show version string.</dd>
</dl> <h2>CAVEATS</h2>
<p><i>xxd -r</i> has some built-in magic while evaluating line number information. If the output file is seekable, then the line numbers at the start of each hex dump line may be out of order, lines may be missing, or overlapping. In these cases xxd will <a href="/docs/linux/man/2-lseek/">lseek</a>(2) to the next position. If the output file is not seekable, only gaps are allowed, which will be filled by null-bytes.</p>
<p><i>xxd -r</i> never generates parse errors. Garbage is silently skipped.</p>
<p>When editing hex dumps, please note that <i>xxd -r</i> skips everything on the input line after reading enough columns of hexadecimal data (see option -c). This also means that changes to the printable ASCII (or EBCDIC) columns are always ignored. Reverting a plain (or PostScript) style hex dump with xxd -r -p does not depend on the correct number of columns. Here, anything that looks like a pair of hex digits is interpreted.</p>
<p>Note the difference between <br/> <i>% xxd -i file</i> <br/> and <br/> <i>% xxd -i &lt; file</i></p>
<p><i>xxd -s +seek</i> may be different from <i>xxd -s seek</i>, as <a href="/docs/linux/man/2-lseek/">lseek</a>(2) is used to &quot;rewind&quot; input. A '+' makes a difference if the input source is stdin, and if stdin's file position is not at the start of the file by the time xxd is started and given its input. The following examples may help to clarify (or further confuse!):</p>
<p>Rewind stdin before reading; needed because the `cat' has already read to the end of stdin. <br/> <i>% sh -c &quot;cat &gt; plain_copy; xxd -s 0 &gt; hex_copy&quot; &lt; file</i></p>
<p>Hex dump from file position 0x480 (=1024+128) onwards. The `+' sign means &quot;relative to the current position&quot;, thus the `128' adds to the 1k where dd left off. <br/> <i>% sh -c &quot;dd of=plain_snippet bs=1k count=1; xxd -s +128 &gt; hex_snippet&quot; &lt; file</i></p>
<p>Hex dump from file position 0x100 (=1024-768) onwards. <br/> <i>% sh -c &quot;dd of=plain_snippet bs=1k count=1; xxd -s +-768 &gt; hex_snippet&quot; &lt; file</i></p>
<p>However, this is a rare situation and the use of `+' is rarely needed. The author prefers to monitor the effect of xxd with <a href="/docs/linux/man/1-strace/">strace</a>(1) or truss(1), whenever -s is used.</p> <h2>EXAMPLES</h2>
<p>Print everything but the first three lines (hex 0x30 bytes) of <b>file</b>. <br/> <i>% xxd -s 0x30 file</i></p>
<p>Print 3 lines (hex 0x30 bytes) from the end of <b>file</b>. <br/> <i>% xxd -s -0x30 file</i></p>
<p>Note: The results of the examples below are relevant to the xxd.1 man page as of March 2026</p>
<p>Print 120 bytes as a continuous hex dump with 20 octets per line. <br/> <i>% xxd -l 120 -ps -c 20 xxd.1</i> <br/> 2e544820585844203120224d6172203230323622 <br/> 20224d616e75616c207061676520666f72207878 <br/> 64220a2e5c220a2e5c222032317374204d617920 <br/> 313939360a2e5c22204d616e2070616765206175 <br/> 74686f723a0a2e5c2220202020546f6e79204e75 <br/> 67656e74203c746f6e79407363746e7567656e2e</p>
<p>Hex dump the first 120 bytes of this man page with 12 octets per line. <br/> <i>% xxd -l 120 -c 12 xxd.1</i> <br/> 00000000: 2e54 4820 5858 4420 3120 224d .TH XXD 1 &quot;M <br/> 0000000c: 6172 2032 3032 3622 2022 4d61 ar 2026&quot; &quot;Ma <br/> 00000018: 6e75 616c 2070 6167 6520 666f nual page fo <br/> 00000024: 7220 7878 6422 0a2e 5c22 0a2e r xxd&quot;..\&quot;.. <br/> 00000030: 5c22 2032 3173 7420 4d61 7920 \&quot; 21st May <br/> 0000003c: 3139 3936 0a2e 5c22 204d 616e 1996..\&quot; Man <br/> 00000048: 2070 6167 6520 6175 7468 6f72 page author <br/> 00000054: 3a0a 2e5c 2220 2020 2054 6f6e :..\&quot; Ton <br/> 00000060: 7920 4e75 6765 6e74 203c 746f y Nugent &lt;to <br/> 0000006c: 6e79 4073 6374 6e75 6765 6e2e ny@sctnugen.</p>
<p>Display just the date from the file xxd.1 <br/> <i>% xxd -s 0x33 -l 13 -c 13 xxd.1</i> <br/> 00000033: 3231 7374 204d 6179 2031 3939 36 21st May 1996</p>
<p>Copy <b>input_file</b> to <b>output_file</b> and prepend 100 bytes of value 0x00. <br/> <i>% xxd input_file | xxd -r -s 100 &gt; output_file</i></p>
<p>Patch the date in the file xxd.1 <br/> <i>% echo &quot;0000034: 3574 68&quot; | xxd -r - xxd.1</i> <br/> <i>% xxd -s 0x33 -l 13 -c 13 xxd.1</i> <br/> 00000033: 3235 7468 204d 6179 2031 3939 36 25th May 1996</p>
<p>Create a 65537 byte file with all bytes 0x00, except for the last one which is 'A' (hex 0x41). <br/> <i>% echo &quot;010000: 41&quot; | xxd -r &gt; file</i></p>
<p>Hex dump this file with autoskip. <br/> <i>% xxd -a -c 12 file</i> <br/> 00000000: 0000 0000 0000 0000 0000 0000 ............ <br/> * <br/> 0000fffc: 0000 0000 41 ....A</p>
<p>Create a 1 byte file containing a single 'A' character. The number after '-r -s' adds to the line numbers found in the file; in effect, the leading bytes are suppressed. <br/> <i>% echo &quot;010000: 41&quot; | xxd -r -s -0x10000 &gt; file</i></p>
<p>Use xxd as a filter within an editor such as <b><a href="/docs/linux/man/1-vim/">vim</a>(1)</b> to hex dump a region marked between `a' and `z'. <br/> <i>:'a,'z!xxd</i></p>
<p>Use xxd as a filter within an editor such as <b><a href="/docs/linux/man/1-vim/">vim</a>(1)</b> to recover a binary hex dump marked between `a' and `z'. <br/> <i>:'a,'z!xxd -r</i></p>
<p>Use xxd as a filter within an editor such as <b><a href="/docs/linux/man/1-vim/">vim</a>(1)</b> to recover one line of a hex dump. Move the cursor over the line and type: <br/> <i>!!xxd -r</i></p>
<p>Read single characters from a serial line <br/> <i>% xxd -c1 &lt; /dev/term/b &amp;</i> <br/> <i>% stty &lt; /dev/term/b -echo -opost -isig -icanon min 1</i> <br/> <i>% echo -n foo &gt; /dev/term/b</i></p>
<p>Output in C style include output with terminating zero <br/> <i>% echo -n &quot;0123456789&quot; &gt; digits</i> <br/> <i>% xxd -i -t digits</i> <br/> unsigned char digits[] = { <br/> 0x30, 0x31, 0x32, 0x33, 0x34, 0x35, 0x36, 0x37, 0x38, 0x39, 0x00 <br/> }; <br/> unsigned int digits_len = 10;</p> <h2>RETURN VALUES</h2>
<p>The following error values are returned:</p>
<dl> 
<dt>0</dt> 
<dd>no errors encountered.</dd> 
<dt>-1</dt> 
<dd>operation not supported (<i>xxd -r -i</i> still impossible).</dd> 
<dt>1</dt> 
<dd>error while parsing options.</dd> 
<dt>2</dt> 
<dd>problems with input file.</dd> 
<dt>3</dt> 
<dd>problems with output file.</dd> 
<dt>4,5</dt> 
<dd>desired seek position is unreachable.</dd>
</dl> <h2>SEE ALSO</h2>
<p>uuencode(1), <a href="/docs/linux/man/1-uudecode/">uudecode</a>(1), <a href="/docs/linux/man/1-patch/">patch</a>(1)</p> <h2>WARNINGS</h2>
<p>The tool's weirdness matches its creator's brain. Use entirely at your own risk. Copy files. Trace it. Become a wizard.</p> <h2>VERSION</h2>
<p>This manual page documents xxd version 1.7 from 2024-05.</p> <h2>AUTHOR</h2>
<p>(c) 1990-1997 by Juergen Weigert <br/> &lt;jnweiger@informatik.uni-erlangen.de&gt;</p>
<p>Distribute freely and credit me, <br/> make money and share with me, <br/> lose money and don't ask me.</p>
<p>Manual page started by Tony Nugent <br/> &lt;tony@sctnugen.ppp.gu.edu.au&gt; &lt;T.Nugent@sct.gu.edu.au&gt; <br/> Small changes by Bram Moolenaar. Edited by Juergen Weigert.</p>
