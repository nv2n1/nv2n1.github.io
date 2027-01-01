---
title: "uuencode(5)"
name: "uuencode"
section: "5"
letter: "u"
url: "/docs/linux/man/5-uuencode/"
description: "uuencode – format of an encoded uuencode file"
---

<p>uuencode – format of an encoded uuencode file</p> <h2>DESCRIPTION</h2>
<p>Files output by <a href="/docs/linux/man/1-uuencode/">uuencode</a>(1) consist of a header line, followed by a number of body lines, and a trailer line. The <a href="/docs/linux/man/1-uudecode/">uudecode</a>(1) command will ignore any lines preceding the header or following the trailer. Lines preceding a header must not, of course, look like a header.</p>
<p>The header line is distinguished by having the first 5 characters be <i>begin</i> followed by a space, or else a hyphen and either <i>base64</i> or <i>encoded</i> or both (also separated with a hyphen). The <i>base64</i> option says the file has been encoded using base64. The <i>encoded</i> option says the output file <i>name</i> has been base64 encoded. It is never encoded with traditional uuencoding. This is a GNU extension. These are followed by a mode (in octal), and a string which names the remote file. The mode is separated from the <i>begin</i> clause and the file name by a single space character.</p> <h3>Traditional uuencoding</h3>
<p>The traditional <i>uuencoded</i> file body consists of a number of lines, each at most 62 characters long (including the trailing newline). These consist of a character count letter, followed by the encoded characters, followed by a newline. The character count is a single printing character, and represents an integer, the number of bytes the rest of the line represents. Such integers are always in the range from 0 to 63 and can be determined by subtracting the character space (octal 40) from the character.</p>
<p>Groups of 3 bytes are stored in 4 characters, 6 bits per character. All are offset by a space to make the characters printing. The last line may be shorter than the normal 45 bytes. If the size is not a multiple of 3, this fact can be determined by the value of the count on the last line. Extra garbage will be included to make the character count a multiple of 4. The body is terminated by a line with a count of zero. This line consists of one ASCII space.</p>
<p>The trailer line consists of <i>end</i> on a line by itself.</p> <h3>base64 encoding</h3>
<p><i>base64</i> encoded files follow the specified format for the body, but also include a <i>begin-base64</i> header and a trailer line of four <i>=</i> characters.</p> <h2>EXAMPLES</h2>
<pre>begin-base64-encoded 644 VE9ETw==
</pre>
<p>This introduces a base64 encoded file named, <i>TODO</i> with that name encoded using base64 encoding.</p>

<pre>begin-encoded 644 5$]$3P``
</pre><p>This introduces an encoded file named, <i>TODO</i> with that name encoded using uuencoding. The encoding is a lot less friendly. Please prefer base64 encoding.</p><h2>CONFORMING TO</h2>
<p>IEEE Std 1003.1, plus extensions</p>
<p>The <i>-encoded</i> suffix to the <i>begin</i> header line is a GNU extension. Recipients must have the GNU <i>uudecode</i> program to decode them.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-uuencode/">uuencode</a>(1), <a href="/docs/linux/man/1-uudecode/">uudecode</a>(1), base64(1GNU)</p> <h2>HISTORY</h2>
<p>The <i>uuencode</i> file format appeared in BSD 4.0 .</p>
