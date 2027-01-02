---
title: "munpack(1)"
name: "munpack"
section: "1"
letter: "m"
url: "/docs/linux/man/1-munpack/"
description: "munpack – unpack messages in MIME or split-uuencode format"
---

<p>munpack – unpack messages in MIME or split-uuencode format</p> <h2>SYNOPSIS</h2>
<pre><code>munpack [ -f ] [ -q ] [ -t ] [ -r character ] [ -C directory ] [ filename ... ]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>munpack</i> program reads each RFC-822 message <i>filename</i> and writes all non-text MIME parts or split-uuencoded files as files. If no filename argument is given, <b>munpack</b> reads from standard input.</p>
<p>If the message suggests a file name to use for the imbedded part, that name is cleaned of potential problem characters and used for the output file. If the suggested filename includes subdirectories, they will be created as necessary. If the message does not suggest a file name, the names &quot;part1&quot;, &quot;part2&quot;, etc. are used in sequence.</p>
<p>If the imbedded part was preceded with textual information, that information is also written to a file. The file is named the same as the imbedded part, with any filename extension replaced with &quot;.desc&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Force overwriting of existing files. If a message suggests a file name of an existing file, the file will be overwritten. Without this flag, <b>munpack</b> appends &quot;.1&quot;, &quot;.2&quot;, etc. to find a nonexistent file.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet. Suppresses messages about saving partial messages and about messages with no interesting information.</dd> 
<dt><b>-t</b></dt> 
<dd>Also write the text MIME parts of multipart messages as files. By default, text parts that do not have a filename parameter do not get unpacked. This option effectively disables the &quot;.desc&quot; file feature for MIME messages.</dd> 
<dt><b>-r</b><i> character</i></dt> 
<dd>If the suggested filename contains invalid characters, they are replaced with this character. The default replacement character is &quot;X&quot;.</dd> 
<dt><b>-C</b><i> directory</i></dt> 
<dd>Change the current directory to <i>directory</i> before reading any files. This is useful when invoking <b>munpack</b> from a mail or news reader.</dd>
</dl> <h2>DECODING MIME</h2>
<p>To decode a MIME message, first save it to a text file. If possible, save it with all headers included. <i>Munpack</i> can decode some MIME files when the headers are missing or incomplete, other files it cannot decode without having the information in the headers. In general, messages which have a statement at the beginning that they are in MIME format can be decoded without the headers. Messages which have been split into multiple parts generally require all headers in order to be reassembled and decoded.</p>
<p>Some LAN-based mail systems and some mail providers (including America Online, as of the writing of this document) place the mail headers at the bottom of the message, instead of at the top of the message. If you are having problems decoding a MIME message on such a system, you need to convert the mail back into the standard format by removing the system's nonstandard headers and moving the standard Internet headers at the top of the message (separated from the message body with a blank line).</p>
<p>There must be exactly one message per file. <i>Munpack</i> cannot deal with multiple messages in a single file, to decode things correctly it must know when one message ends and the next one begins.</p>
<p>To decode a message, run the command:</p>
<dl> 
 
<dd><i>munpack</i><b> file</b></dd>
</dl>
<p>where &quot;file&quot; is the name of the file containing the message. More than one filename may be specified, <i>munpack</i> will try to decode the message in each file. For more information on ways to run <i>munpack</i>, see the section &quot;OPTIONS&quot; above.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TMPDIR</b></dt> 
<dd>Directory to store temporary files. Default is /tmp.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>$TMPDIR/m-prts-$USER/</b></dt> 
<dd>Directory used to store partial messages awaiting reassembly.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Send all bug reports to mpack-bugs@andrew.cmu.edu.</p>
