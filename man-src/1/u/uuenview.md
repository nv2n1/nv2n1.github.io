---
title: "uuenview(1)"
name: "uuenview"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uuenview/"
description: "uuenview – a powerful encoder for binary files"
---

<p>uuenview – a powerful encoder for binary files</p> <h2>SYNOPSIS</h2>
<pre><code>uuenview [options] file(s)</code></pre><h2>DESCRIPTION</h2>
<p><b>uuenview</b> encodes a binary file into ASCII text for sending over non-8-bit electronic data channels, such as electronic mail or the usenet. <b>uuenview</b> is a superset of and fully backwards compatible with the standard <b><a href="/docs/linux/man/1-uuencode/">uuencode</a></b>(1) command, featuring more comfort and more flexibility.</p>
<p>Files encoded with <b>uuenview</b> are compatible with virtually all decoders, as long as the encoding method (see below) is supported by the remote side. If the remote side uses <b>uudeview</b>(1), there shouldn't be any problems at all.</p>
<p>If properly configured, <b>uuenview</b> can directly send encoded files by email or to the usenet. These messages are wrapped into a proper MIME envelope, which is handy if the recipient uses MIME-compliant mail or news software.</p> <h2>OPTIONS</h2> <h3>ENCODING SELECTION</h3>
<dl> 
<dt><b>-b</b></dt> 
<dd>Chooses the <i>Base64</i> encoding method as specified by the <i>MIME</i> standard.</dd> 
<dt><b>-u</b></dt> 
<dd>Chooses the <i>uuencoding</i> method, for compatibility with <b><a href="/docs/linux/man/1-uuencode/">uuencode</a></b>(1).</dd> 
<dt><b>-y</b></dt> 
<dd>Chooses the <i>yEncoding</i> method.</dd> 
<dt><b>-x</b></dt> 
<dd>Chooses the now obsolete <i>xxencoding</i> method.</dd> 
<dt><b>-t</b></dt> 
<dd>Sends the file(s) as plain text.</dd> 
<dt><b>-q</b></dt> 
<dd>Encodes the file(s) using quoted printable encoding.</dd>
</dl>
<p>These options are positional and affect the encoding of all remaining files on the command line until changed.</p>
<p>When sending, posting or attaching files, the default is to use Base64, resulting in MIME compliant messages. Otherwise, when encoding to standard output or into a file, the default is to use uuencoding.</p> <h3>TARGETS</h3>
<dl> 
<dt><b>-o</b></dt> 
<dd>Specifies that output shall be written into files. These files will have the same base name as the source file and an extension of <b>.001, .002</b> etc, depending on the number of parts required by the <b>-lines</b> option. The encoded files are written to the current directory.</dd> 
<dt><b>-od</b><i> path</i></dt> 
<dd>Same as '-o', but the encoded files are written to the given directory instead.</dd> 
<dt><b>-m</b><i> email</i></dt> 
<dd>Mails the encoded file(s), each one probably split into multiple parts, to the given email address. Multiple recipients can be given as a quoted, comma-separated list. On Unix systems, mail is usually piped to <b>sendmail</b>(8).</dd> 
<dt><b>-p</b><i> newsgroup</i></dt> 
<dd>Posts the encoded file(s), each one probably split into multiple parts, to the given newsgroup. Multiple newsgroups can be given as a quoted, comma-separated list. The <b><a href="/docs/linux/man/1-inews/">inews</a></b>(1) program is invoked for posting. You may have to set the <i>NNTPSERVER</i> environment variable to your news server.</dd> 
<dt><b>-a</b></dt> 
<dd>Attaches files. This feature is expected to be used from shell scripts and the like. In attach mode, a message is read from standard input, complete with headers. The files given on the command line are then &quot;attached&quot; to the message, which is converted, if necessary, to a proper MIME multipart format. The <b>-a</b> option can be combined with <b>-m</b> or <b>-p</b> in order to directly mail or post the result. Else, the message, complete with attachments, is written to standard output. <p>Uudeview is using a heuristic to determine where the provided message headers end and the message body starts. If the first line does <b>not</b> start with either <i>From </i> or some non-whitespace characters followed by a colon (e.g. &quot;X-header-blah:&quot; or &quot;Patch#1:&quot;) uuenview interprets the whole input as message body. Else anything before the first empty line is interpreted as headers and the rest of the provided input is taken as message body.</p> </dd>
</dl>
<p>If no target option is given, the encoded data is printed to standard output.</p> <h3>HEADERS</h3>
<p>When mailing or posting a file, it is possible to set certain headers. Be careful to quote parameters that consist of more than one word.</p>
<dl> 
<dt><b>-s</b><i> subject</i></dt> 
<dd>Set the <i>Subject:</i> header line. The file name and part number are automatically appended. Without this, a default subject header is generated.</dd> 
<dt><b>-f</b><i> from</i></dt> 
<dd>Set the <i>From:</i> header line.</dd> 
<dt><b>-r</b><i> reply</i></dt> 
<dd>Set the <i>Reply-To:</i> header line.</dd>
</dl> <h3>OTHER</h3>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbosely prints everything the program's trying to do.</dd> 
<dt><b>-</b><i>lines</i></dt> 
<dd>Substituting <i>lines</i> with a number, sets the maximum number of encoded lines per part. The encoded data is automatically split into as many parts as required. Line counts less than 200 are ignored. The uuencoding and xxencoding methods encode 45k, and Base64 encodes 57k of data in 1000 lines. If this option is not specified, the default is unlimited lines per part, resulting in exactly one part.</dd> 
<dt><i>file(s)</i></dt> 
<dd>One or more filenames to be processed. To encode a file from the standard input, use a single hyphen '-' and give a filename to be used for the encoded file as the next parameter.</dd>
</dl>
<p>Options may also be set in the $UUENVIEW environment variable, which is read before processing the options on the command line.</p> <h2>NOTES</h2>
<p>Files read from standard input can only be used once, meaning that at most one target option may be given.</p>
<p>Output written to standard output cannot be split into multiple parts. In this case, the <b>-</b><i>lines</i> option is ignored.</p>
<p><b>uuenview</b> must be correctly configured at compile time in order for mailing and posting to work. If it doesn't, consult your system administrator. The program used for posting a file can be set at runtime using the <i>INEWS</i> environment variable. This setting overrides the compile-time configuration.</p>
<p>Base64 is not MIME. Base64 is the encoding specified by the MIME standard, but in order for a message to become a proper MIME message, a number of headers are required. <b>uuenview</b> produces these headers when mailing or posting, but not when writing to a file. In this case, <b>uuenview</b> does not have any control over the headers. If you include Base64 output into your messages, they are <b>not</b> MIME-compliant!</p>
<p>If you rename, copy or link the program to <b>uuencode</b>, it may act as a smart replacement for the standard, accepting the same command-line syntax. This has not been well-tested yet.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>uuenview -m 'root,fred@somewhere.com' uudeview.tgz</b></dt> 
<dd>Encodes the file <i>uudeview.tgz</i> and mails it to both your local system administrator and to your friend Fred at the Somewhere company.</dd>
</dl>
<p>If you give more than one filename on the command line, each file is usually handled separately. A workaround is to send them all as attachment to a single (or empty) mail:</p>
<dl> 
<dt><b>uuenview -m root -b -a file1 file2 &lt; /dev/null</b></dt> 
<dd>Creates an empty mail and attaches the two given files, encoded in Base64 format, and mails the result to your system administrator.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>uudeview</b>(1), <b><a href="/docs/linux/man/1-uuencode/">uuencode</a></b>(1), <b><a href="/docs/linux/man/1-uudecode/">uudecode</a></b>(1), <b>sendmail</b>(8), <b><a href="/docs/linux/man/1-inews/">inews</a></b>(1).</p>
<p>The <b>uudeview</b> homepage on the Web,</p>
<p>http://www.fpx.de/fp/Software/UUDeview/</p> <h2>BUGS</h2>
<p>The program does not detect error conditions when mailing or posting.</p>
<p>Attaching only works reliably if certain headers of the input message (for example Content-Type) are not folded and shorter than 1024 characters.</p>
<p>It is not possible to encode into BinHex.</p>
<p>The program will quite likely fail to handle binary data as input for plain text or quoted-printable attachments. On plain text attachments, the line length (must be less than 998 characters according to MIME) is not enforced.</p>
<p>It is not possible to set the &quot;charset&quot; value of plain text attachments.</p>
<p>It is not possible to set the content type value of attachments.</p>
<p><b>sendmail</b>(8) stops reading upon a line consisting only of a single dot. <i>uudeview</i> does not check plain text input files against this condition. (The problem is worked around when using quoted-printable, and does not exist with the other encodings.)</p>
