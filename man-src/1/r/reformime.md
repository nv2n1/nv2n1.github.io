---

title: "reformime(1)"
name: "reformime"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reformime/"
description: "reformime – MIME E-mail reformatting tool"
---

<p>reformime – MIME E-mail reformatting tool</p> <h2>SYNOPSIS</h2>
<pre><code>reformime [options...]</code></pre><h2>DESCRIPTION</h2>
<p><b>reformime</b> is a utility for reformatting MIME messages.</p>
<p>Generally, <b>reformime</b> expects to see an <b>RFC 2045</b>[1] compliant message on standard input, except in few cases such as the <b>-m</b> option.</p>
<p>If no options are given, <b>reformime</b> prints the MIME structure of the message. The output consists of so-called &quot;MIME reference tags&quot;, one per line. For example:</p>
 <pre>1
1.1
1.2</pre> <p>This shows that the message contains two different MIME sections. The first line of the MIME structure output will always contain &quot;1&quot;, which refers to the entire message. In this case it happens to be a multipart/mixed message. &quot;1.1&quot; refers to the first section of the multipart message, which happens to be a text/plain section. &quot;1.2&quot; refers to the second section of the message, which happens to be an application/octet-stream section.</p>
<p>If the message is not a MIME message, or it does not contain any attachments, <b>reformime</b> prints only &quot;1&quot;, that refers to the entire message itself:</p>
 <pre>1</pre> <p>Here's the output from <b>reformime</b> when the first part of the message was itself a multipart/alternative section:</p>
 <pre>1
1.1
1.1.1
1.1.2
1.2</pre> <p>Arbitrarily complex MIME constructs are possible.</p> <h2>OPTIONS</h2>
<p>-d</p>
<p>Parse a delivery status notification MIME message (<b>RFC 3464</b>[2]). <b>reformime</b> expects to see on standard input a MIME message that consists of a delivery status notification, as defined by RFC 1894. <b>reformime</b> reads the message and prints on standard output a list of addresses and their corresponding delivery status, as specified in the delivery status notification. Each line printed by <b>reformime</b> consists of a delivery status, a space, and the address. <b>reformime</b> then terminates with a 0 exit status. <b>reformime</b> produces no output and terminates with an exit status of 1 if the standard input does not contain a delivery status notification.</p><p>International domain names get converted to the system locale's encoding. If the conversion is not possible: an address given in the delivery status notification directly in UTF-8 has its non-converted characters replaced by their hexadecimal values; a punycode-encoded address gets displayed as is. For best results the system locale's encoding should be UTF-8.</p> <p>-D</p>
<p>Like the <b>-d</b> except that <b>reformime</b> lists the address found in the Original-Recipient: header, if it exists.</p>
<p>-e</p>
<p>Extract the contents of the indicated MIME section, and display it on standard output. The <b>-s</b> option is required when <b>-e</b> is specified. If the specified section or sections use either the base64 or quoted-printable encoding method, <b>reformime</b> automatically decodes it. In this case you're better off redirecting the standard output into a file.</p>
<p>-i</p>
<p>Display MIME information for each section. <b>reformime</b> displays the contents of the Content-Type: header, any encoding used, and the character set. <b>reformime</b> also displays the byte offset in the message where each section starts and ends (and where the actual contents of the section start, after skipping all the headers).</p>
<p>-V</p>
<p>Check for correctness of each section's MIME metadata. No output is produced when all MIME sections pass all tests. Any issues are reported, together with their MIME section, for example:</p> <pre>Warnings (1.1):
    Bad hexadecimal quoted-printable encoding
</pre>
<p>Warning messages indicate which MIME section they're reported for, section 1.1 in this example had a problem with its encoding.</p><p>Issues that affect the ability to parse the MIME message itself are reported as fatal errors (together with any warnings, if any, for whatever it's worth). Fatal errors result in <b>reformime</b> terminating with a non-0 exit code.</p> <p>-m</p>
<p>Create a multipart/digest MIME message digest.</p>
<p>-r</p>
<p>Rewrite message, adding or standardizing <b>RFC 2045</b>[1] MIME headers.</p>
<p>-r7</p>
<p>Like <b>-r</b> but also convert 8bit-encoded MIME sections to quoted-printable.</p>
<p>-r8</p>
<p>Like <b>-r</b> but also convert quoted-printable-encoded MIME sections to 8bit, except in some situations, see below.</p>
<p>-rU</p>
<p>Unconditionally convert quoted-printable-encoded MIME sections to 8bit, even when the resulting message may not necessarily comply with Internet message formatting standards. See below for more information.</p>
<p>-s <i>section</i></p>
<p>Display MIME information for this section only. <i>section</i> is a MIME specification tag. The <b>-s</b> option is required if <b>-e</b> is also specified, and is optional with <b>-i</b>.</p><p>Multiple sections may be specified by separating them with commas. <b>reformime</b> processes each section using the other options that were specified.</p> <p>-x</p>
<p>Extract the contents of the indicated MIME section to a file.</p>
<p>-X</p>
<p>Pipe the contents of the indicated MIME section to a program.</p> <h3>Extracting RFC 2045 MIME section(s) to file(s)</h3>
<p>The <b>-x</b> and <b>-X</b> options extract a specific MIME section to a file or to a pipe to an external program. Use the <b>-s</b> option to identify the MIME section to extract. If the <b>-s</b> option is not specified, every MIME section in the message is extracted, one at a time. If <b>-s</b> lists multiple sections, each section gets extracted separately. quoted-printable and base64 encoding are automatically decoded.</p>
<p>-x</p>
<p>Interactive extraction. <b>reformime</b> prints the MIME content type of each section. Answer with 'y' or 'Y' to extract the MIME section. Specify the filename at the next prompt. <b>reformime</b> prompts with a default filename. <b>reformime</b> tries to choose the default filename based on the MIME headers, if possible. If not, a randomly-generated filename is the default option.</p>
<p>-x<i>PREFIX</i></p>
<p>Automatic extraction. <b>reformime</b> automatically extracts one or more MIME sections, and saves them to a file. The filename is formed by taking <i>PREFIX</i>, and appending the default filename to it. Note that there's no space between &quot;-x&quot; and &quot;PREFIX&quot;. For example:</p> <pre>reformime -xfiles-</pre>
<p>This command saves MIME sections as files-attachment1.dat, then files-attachment2.dat, etc. <b>reformime</b> tries to append the filename specified in the MIME headers for each section, where possible. <b>reformime</b> replaces all suspect characters with the underscore character.</p>
<p>-X prog arg1 arg2 ...</p>
<p>The <b>-X</b> option must be the last option to <b>reformime</b>. <b>reformime</b> runs an external program <b>prog</b>, and pipes the contents of the MIME section to the program. <b>reformime</b> sets the environment variable <b>CONTENT_TYPE</b> to the MIME content type. The environment variable <b>FILENAME</b> gets set to the default filename of <b>reformime</b>'s liking. If the <b>-s</b> option is not specified, the program runs once for every MIME section in the message. The external program, <b>prog</b> must terminate with a zero exit status in order for <b>reformime</b> to proceed to the next MIME section in the message (or the next section specified by <b>-s</b>). In any case, if <b>prog</b> terminates with a non-zero exit status, <b>reformime</b> terminates with the exit status of 20 plus <b>prog</b>'s exit status.</p>

<p><br/>
<b>Note</b>
</p><p><b>reformime</b> extracts every MIME section in the message unless the <b>-s</b> option is specified. This includes even the text/plain MIME content that usually precedes a binary attachment.</p>
 <h3>Adding RFC 2045 MIME headers</h3>
<p>The <b>-r</b> option performs the following actions:</p>
<p>If there is no Mime-Version:, Content-Type:, or Content-Transfer-Encoding: header, <b>reformime</b> adds one.</p>
<p>If the Content-Transfer-Encoding: header contains 8bit or raw, but only seven-bit data is found, <b>reformime</b> changes the Content-Transfer-Encoding header to 7bit.</p>
<p><b>-r7</b> does the same thing, but also converts 8bit-encoded content that contains eight-bit characters to quoted-printable encoding.</p>
<p><b>-r8</b> does the same thing, but also converts quoted-printable-encoded content to 8bit, except in some situations. The content remains quoted-printable if converting it results in excessively long lines of text.</p>
<p><b>-rU</b> always converts quoted-printable-encoded content to 8bit potentially resulting in excessively long lines of text. The resulting message should not be resubmitted for mail delivery, as a delivery failure may occur.</p> <h3>Creating multipart/digest MIME digests</h3>
<p>The <b>-m</b> option creates a MIME digest. <b>reformime</b> reads a list of filenames on standard input. Each line read from standard input contains the name of a file that is presumed to contain an RFC 2822-formatted message. <b>reformime</b> splices all files into a <b>multipart/digest</b> MIME section, and writes it to standard output.</p> <h3>Translating MIME headers</h3>
<p>The following options do not read a message from standard input. These options process MIME headers via the command line, and are designed to be conveniently used by mail-handling scripts.</p>
<p>-h &quot;<i>header</i>&quot;</p>
<p>Decode a MIME-encoded &quot;<i>header</i>&quot; and print the decoded 8-bit content on standard output. The decoding gets carried out as if the contents occurred in the “Subject” header. Example:</p> <pre>$ reformime -h '=?iso-8859-1?Q?H=F3la!?='
Hóla!</pre> <p>-H &quot;<i>header</i>&quot;</p>
<p>Like <b>-h</b> except that <i>header</i> is parsed as a list of email addresses, like “From” or “To”.</p>
<p>-o &quot;<i>text</i>&quot;</p>
<p>MIME-encode &quot;<i>text</i>&quot;, and print the results on standard output.</p>
<p>-O &quot;<i>text</i>&quot;</p>
<p>Like the <b>-o option</b>, except that <i>text</i> is a structured header with RFC 2822 addresses.</p>
<p>-c &quot;<i>charset</i>&quot;</p>
<p>Use <i>charset</i> as the character set setting, by the <b>-h</b>, <b>-H</b>, <b>-o</b> and <b>-O</b> options.</p>
<p>-u</p>
<p>This “undocumented” option reads a MIME message on standard input, and converts its contents to an UTF-8-encoded character stream, which is written to standard output.</p><p>The standard output receives a concatenated amalgam of the headers and “text” MIME object data. It is meant to be used as part of a generic search function. This option decodes various kinds of header MIME encoding, the quoted-printable and base64 transfer encodings of “text” MIME objects. An extra newline character is appended to each MIME entity, ensuring that MIME entities that don't end with a trailing newline will not end up having the next MIME entity's first header line glued to it.</p> <h2>SEE ALSO</h2>
<p><b></b><b><a href="/docs/linux/man/1-reformail/">reformail</a></b>(1)[3], <b>sendmail</b>(8), <b></b><b><a href="/docs/linux/man/1-mailbot/">mailbot</a></b>(1)[4], <b></b><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)[5], <b></b><b>maildropfilter</b>(5)[6], <b><a href="/docs/linux/man/1-egrep/">egrep</a></b>(1), <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b>sendmail</b>(8).</p> <h2>AUTHOR</h2>
<p><b>Sam Varshavchik</b></p>
<p>Author</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 2045</dd>
</dl>
<p>http://www.rfc-editor.org/rfc/rfc2045.txt</p>
<dl> 
<dt> 2.</dt> 
<dd>RFC 3464</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc3464.txt</p>
<dl> 
<dt> 3.</dt> 
<dd><b><a href="/docs/linux/man/1-reformail/">reformail</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/reformail.html</p>
<dl> 
<dt> 4.</dt> 
<dd><b><a href="/docs/linux/man/1-mailbot/">mailbot</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/mailbot.html</p>
<dl> 
<dt> 5.</dt> 
<dd><b><a href="/docs/linux/man/1-maildrop/">maildrop</a></b>(1)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildrop.html</p>
<dl> 
<dt> 6.</dt> 
<dd><b>maildropfilter</b>(5)</dd>
</dl>
<p>http://www.courier-mta.org/maildrop/maildropfilter.html</p>
