---

title: "mhfixmsg(1)"
name: "mhfixmsg"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhfixmsg/"
description: "mhfixmsg – nmh's MIME-email rewriter with various transformations"
---

<p>mhfixmsg – nmh's MIME-email rewriter with various transformations</p> <h2>SYNOPSIS</h2>
<pre><code>mhfixmsg [-help] [-version] [+folder] [msgs | absolute pathname | -file file] [-decodetext 8bit|7bit|binary | -nodecodetext] [-decodetypes type/[subtype][,...]] [-decodeheaderfieldbodies utf-8 | -nodecodeheaderfieldbodies] [-crlflinebreaks | -nocrlflinebreaks] [-textcharset charset | -notextcharset] [-reformat | -noreformat] [-replacetextplain | -noreplacetextplain] [-fixboundary | -nofixboundary] [-fixcte | -nofixcte] [-checkbase64 | -nocheckbase64] [-fixtype mimetype] [-outfile outfile] [-rmmproc program] [-normmproc] [-changecur | -nochangecur] [-verbose | -noverbose]</code></pre><h2>DESCRIPTION</h2>
<p><b>mhfixmsg</b> rewrites MIME messages, applying specific transformations such as decoding of MIME-encoded message parts and repairing invalid MIME headers.</p>
<p>MIME messages are specified in RFC 2045 to RFC 2049 (see <i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1)). The <b>mhlist</b> command is invaluable for viewing the content structure of MIME messages. <b>mhfixmsg</b> passes non-MIME messages through without any transformations. If no transformations apply to a MIME message, the original message or file is not modified or removed. Thus, <b>mhfixmsg</b> can safely be run multiple times on a message.</p>
<p>The <b>-decodetext</b> switch enables a transformation to decode each base64 and quoted-printable text message part to the selected 8-bit, 7-bit, or binary encoding. If 7-bit is selected for a base64 part but it will only fit 8-bit, as defined by RFC 2045, then it will be decoded to 8-bit quoted-printable. Similarly, with 8-bit, if the decoded text would be binary, then the part is not decoded (and a message will be displayed if <b>-verbose</b> is enabled). Note that <b>-decodetext</b> binary can produce messages that are not compliant with RFC 5322, §2.1.1.</p>
<p>When the <b>-decodetext</b> switch is enabled, each carriage return character that precedes a linefeed character is removed from text parts encoded in ASCII, ISO-8859-x, UTF-8, or Windows-12xx.</p>
<p>The <b>-decodetypes</b> switch specifies the message parts, by type and optionally subtype, to which <b>-decodetext</b> applies. Its argument is a comma-separated list of type/subtype elements. If an element does not contain a subtype, then <b>-decodetext</b> applies to all subtypes of the type. The default <b>-decodetypes</b> includes <i>text</i>; it can be overridden, e.g., with <b>-decodetypes</b> <i>text/plain</i> to restrict <b>-decodetext</b> to just text/plain parts.</p>
<p>The <b>-decodeheaderfieldbodies</b> switch enables decoding of header field bodies to the specified character set. The <b>-nodecodeheaderfieldbodies</b> inhibits this transformation. The transformation can produce a message that does not conform with RFC 2047, §1, paragraph 6, because the decoded header field body could contain unencoded non-ASCII characters. It is therefore not enabled by default. Decoding of most header field bodies, or to a character set that is different from that of the user's locale, requires that <b>nmh</b> be built with <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3); see <i><a href="/docs/linux/man/1-mhparam/">mhparam</a></i>(1) for how to determine whether your <b>nmh</b> installation includes that.</p>
<p>By default, carriage return characters are preserved or inserted at the end of each line of text content. The <b>-crlflinebreaks</b> switch selects this behavior and is enabled by default. The <b>-nocrlflinebreaks</b> switch causes carriage return characters to be stripped from, and not inserted in, text content when it is decoded and encoded. Note that its use can cause the generation of MIME messages that do not conform with RFC 2046, §4.1.1, paragraph 1.</p>
<p>The <b>-textcharset</b> switch specifies that all text/plain parts of the message(s) should be converted to <i>charset</i>. Charset conversions require that <b>nmh</b> be built with <i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3); see <i><a href="/docs/linux/man/1-mhparam/">mhparam</a></i>(1) for how to determine whether your <b>nmh</b> installation includes that. To convert text parts other than text/plain, an external program can be used, via the <b>-reformat</b> switch. The <b>-textcharset</b> switch can also be used, depending on the <b>nmh</b> installation as described below, to specify the Content-Type charset parameter for text/plain parts added with <b>-reformat</b>.</p>
<p>The <b>-reformat</b> switch enables a transformation for text parts in the message. For each text part that is not text/plain and that does not have a corresponding text/plain in a multipart/alternative part, <b>mhfixmsg</b> looks for a mhfixmsg-format-text/subtype profile entry that matches the subtype of the part. If one is found and can be used to successfully convert the part to text/plain, <b>mhfixmsg</b> inserts that text/plain part at the beginning of the containing multipart/alternative part, if present. If not, it creates a multipart/alternative part.</p>
<p>With the <b>-reformat</b> switch, multipart/related parts are handled differently than multipart/alternative. If the multipart/related has only a single part that is not text/plain and can be converted to text/plain, a text/plain part is added and the type of the part is changed to multipart/alternative. If the multipart/related has more than one part but does not have a text/plain part, <b>mhfixmsg</b> tries to add one.</p>
<p>The <b>-replacetextplain</b> switch broadens the applicability of <b>-reformat</b>, by always replacing a corresponding text/plain part, if one exists. If <b>-verbose</b> is enabled, the replacement will be shown as two steps: a removal of the text/plain part, followed by the usual insertion of a new part.</p>
<p><b>-reformat</b> requires a profile entry for each text part subtype to be reformatted. The mhfixmsg-format-text/subtype profile entries are based on external conversion programs, and are used in the same way that <b>mhshow</b> uses its mhshow-show-text/subtype entries. When <b>nmh</b> is installed, it searches for a conversion program for text/html content, and if one is found, inserts a mhfixmsg-format-text/html entry in /etc/nmh/mhn.defaults. An entry of the same name in the user's profile takes precedence. The user can add entries for other text subtypes to their profile.</p>
<p>The character set (charset) of text/plain parts added by <b>-reformat</b> is determined by the external program that generates the content. Detection of the content charset depends on how the <b>nmh</b> installation was configured. If a program, such as <b>file</b> with a <b>--mime-encoding</b> option, was found that can specify the charset of a file, then that will be used for the Content-Type charset parameter. To determine if your <b>nmh</b> was so configured, run <b>mhparam mimeencodingproc</b> and see if a non-empty string is displayed.</p>
<p>If your <b>nmh</b> was not configured with a program to determine the charset of a file, then the value of the <b>-textcharset</b> switch is used. It is up to the user to ensure that the <b>-textcharset</b> value corresponds to the character set of the content generated by the external program.</p>
<p>The <b>-fixboundary</b> switch enables a transformation to repair the boundary portion of the Content-Type header field of the message to match the boundaries of the outermost multipart part of the message, if it does not. That condition is indicated by a “bogus multipart content in message” error message from <b>mhlist</b> and other <b>nmh</b> programs that parse MIME messages.</p>
<p>The <b>-fixcte</b> switch enables a transformation to change the Content-Transfer-Encoding from an invalid value to 8-bit in message parts with a Content-Type of multipart and message, as required by RFC 2045, §6.4. That condition is indicated by a “must be encoded in 7bit, 8bit, or binary” error message from <b>mhlist</b> and other <b>nmh</b> programs that parse MIME messages.</p>
<p>The <b>-checkbase64</b> switch enables a check of the encoding validity in base64-encoded MIME parts. The check looks for a non-encoded text footer appended to a base64-encoded part. Per RFC 2045 §6.8, the occurrence of a &quot;=&quot; character signifies the end of base-64 encoded content. If none is found, a heuristic is used: specifically, two consecutive invalid base64 characters signify the beginning of a plain text footer. If a text footer is found and this switch is enabled, <b>mhfixmsg</b> separates the base64-encoded and non-encoded content and places them in a pair of subparts to a newly constructed multipart/mixed part. That multipart/mixed part replaces the original base64-encoded part in the MIME structure of the message.</p>
<p>The <b>-fixtype</b> switch ensures that each part of the message has the correct MIME type shown in its Content-Type header. It may be repeated. It is typically used to replace “application/octet-stream” with a more descriptive MIME type. It may not be used for multipart and message types.</p>
<p><b>mhfixmsg</b> applies two transformations unconditionally. The first removes an extraneous trailing semicolon from the parameter lists of MIME header field values. The second replaces RFC 2047 encoding with RFC 2231 encoding of name and filename parameters in Content-Type and Content-Disposition header field values, respectively.</p>
<p>The <b>-verbose</b> switch directs <b>mhfixmsg</b> to output informational message for each transformation applied.</p>
<p>The return status of <b>mhfixmsg</b> is 0 if all of the requested transformations are performed, or non-zero otherwise. (<b>mhfixmsg</b> will not decode to binary content with the default <b>-decodetext</b> setting, but a request to do so is not considered a failure, and is noted with <b>-verbose</b>.) If a problem is detected with any one of multiple messages such that the return status is non-zero, then none of the messages will be modified.</p>
<p>The <b>-file</b> <i>file</i> switch directs <b>mhfixmsg</b> to use the specified file as the source message, rather than a message from a folder. Only one file argument may be provided. The <b>-file</b> switch is implied if <i>file</i> is an absolute pathname. If the file is “-”, then <b>mhfixmsg</b> accepts the source message on the standard input stream. If the <b>-outfile</b> switch is not enabled when using the standard input stream, <b>mhfixmsg</b> will not produce a transformed output message.</p>
<p><b>mhfixmsg</b>, by default, transforms the message in place. If the <b>-outfile</b> switch is enabled, then <b>mhfixmsg</b> does not modify the input message or file, but instead places its output in the specified file. An outfile name of “-” specifies the standard output stream.</p>
<p>Combined with the <b>-verbose</b> switch, the <b>-outfile</b> switch can be used to show what transformations <b>mhfixmsg</b> would apply without actually applying them, e.g.,</p>

<p>mhfixmsg -outfile /dev/null -verbose</p>
<p>As always, this usage obeys any <b>mhfixmsg</b> switches in the user's profile.</p>
<p><b>-outfile</b> can be combined with <b>rcvstore</b> to add a single transformed message to a different folder, e.g.,</p>

<p>mhfixmsg -outfile - | \</p><p>/usr/lib/mh/rcvstore +folder</p> <h3>Summary of Applicability</h3>
<p>The transformations apply to the parts of a message depending on content type and/or encoding as follows:</p>
 <pre>-decodetext              base64 and quoted-printable encoded text parts
-decodetypes             limits parts to which -decodetext applies
-decodeheaderfieldbodies all message parts
-crlflinebreaks          text parts
-textcharset             text/plain parts
-reformat                text parts that are not text/plain
-fixboundary             outermost multipart part
-fixcte                  multipart or message part
-checkbase64             base64 encoded parts
-fixtype                 all except multipart and message parts</pre> <h3>Backup of Original Message/File</h3>
<p>If it applies any transformations to a message or file, and the <b>-outfile</b> switch is not used, <b>mhfixmsg</b> backs up the original the same way as <b>rmm</b>. That is, it uses the <i>rmmproc</i> profile component, if present. If not present, <b>mhfixmsg</b> moves the original message to a backup file. The <b>-rmmproc</b> switch may be used to override this profile component. The <b>-normmproc</b> switch disables the use of any <i>rmmproc</i> profile component and negates all prior <b>-rmmproc</b> switches.</p> <h3>Integration with inc</h3>
<p><b>mhfixmsg</b> can be used as an add-hook, as described in /usr/share/doc/nmh/README-HOOKS. Note that add-hooks are called from all <b>nmh</b> programs that add a message to a folder, not just <b>inc</b>. Alternatively, a simple shell alias or function can be used to call <b>mhfixmsg</b> immediately after a successful invocation of <b>inc</b>. One approach could be based on:</p>

<p>msgs=`inc -format '%(msg)'` &amp;&amp; [ -n &quot;$msgs&quot; ] &amp;&amp; scan $msgs &amp;&amp; mhfixmsg -nochangecur $msgs</p>
<p>Another approach would rely on adding a sequence to Unseen-Sequence, which <b>inc</b> sets with the newly incorporated messages. Those could then be supplied to <b>mhfixmsg</b>. An example is shown below.</p> <h3>Integration with procmail</h3>
<p>By way of example, here is an excerpt from a procmailrc file that filters messages through <b>mhfixmsg</b> before storing them in the user's <i>nmh-workers</i> folder. It also stores the incoming message in the <i>Backups</i> folder in a filename generated by <b>mkstemp</b>, which is a non-POSIX utility to generate a temporary file. Alternatively, <b>mhfixmsg</b> could be called on the message after it is stored.</p>
 <pre>PATH = /usr/bin/mh:$PATH
LANG = en_US.utf8
MAILDIR = `mhparam path`
#### The Backups directory is relative to MAILDIR.
MKSTEMP = 'mkstemp -directory Backups -prefix mhfixmsg'
MHFIXMSG = 'mhfixmsg -noverbose -file - -outfile -'
STORE = /usr/lib/mh/rcvstore
:0 w: nmh-workers/procmail.$LOCKEXT
* ^TOnmh-workers@nongnu.org
| tee `$MKSTEMP` | $MHFIXMSG | $STORE +nmh-workers</pre> <h2>EXAMPLES</h2> <h3>Basic usage</h3>
<p>To run <b>mhfixmsg</b> on the current message in the current folder, with default transformations to fix MIME boundaries and Content-Transfer-Encoding, to decode text and application/ics content parts to 8 bit, and to add a corresponding text/plain part where lacking:</p>
 <pre>mhfixmsg -verbose</pre> <h3>Specified folder and messages</h3>
<p>To run <b>mhfixmsg</b> on specified messages, without its informational output:</p>
 <pre>mhfixmsg +inbox last:4</pre> <h3>View without modification</h3>
<p>By default, <b>mhfixmsg</b> transforms the message in place. To view the MIME structure that would result from running <b>mhfixmsg</b> on the current message, without modifying the message:</p>
 <pre>mhfixmsg -outfile - | mhlist -file -</pre> <h3>Search message without modification</h3>
<p>To search the current message, which possibly contains base64 or quoted printable encoded text parts, without modifying it, use the <b>-outfile</b> switch:</p>
 <pre>mhfixmsg -outfile - | grep <i>pattern</i></pre> <p><b>-outfile</b> can be abbreviated in usual MH fashion, e.g., to -o. The search will be on the entire message, not just text parts.</p> <h3>Translate text/plain parts to UTF-8</h3>
<p>To translate all text/plain parts in the current message to UTF-8, in addition to all of the default transformations:</p>
 <pre>mhfixmsg -textcharset utf-8</pre> <h3>Fix all messages in a folder</h3>
<p>To run <b>mhfixmsg</b> on all of the messages in a folder:</p>
 <pre>mhfixmsg +folder all</pre> <p>Alternatively, <b>mhfixmsg</b> can be run on each message separately, e.g., using a Bourne shell loop:</p>
 <pre>for msg in `pick +folder`; do mhfixmsg +folder $msg; done</pre> <p>The two appearances of the <b>+folder</b> switch in that command protect against concurrent context changes by other <b>nmh</b> command invocations.</p> <h3>Run on newly incorporated messages</h3>
<p>To run <b>mhfixmsg</b> on messages as they are incorporated:</p>
 <pre>inc  &amp;&amp;  mhfixmsg -nochangecur unseen</pre> <p>This assumes that the Unseen-Sequence profile entry is set to <b>unseen</b>, as shown in <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5).</p> <h2>FILES</h2>
<p><b>mhfixmsg</b> looks for mhn.defaults in multiple locations: absolute pathnames are accessed directly, tilde expansion is done on usernames, and files are searched for in the user's <i>Mail</i> directory as specified in their profile. If not found there, the directory “<i>/etc/nmh</i>” is checked.</p>

<pre>^$HOME/.mh_profile~^The user profile
^/etc/nmh/mhn.defaults~^Default mhfixmsg conversion entries</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Current-Folder:~^To find the default current folder
^rmmproc:~^Program to delete original messages or files</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/3-iconv/">iconv</a></i>(3), <i><a href="/docs/linux/man/1-inc/">inc</a></i>(1), <i><a href="/docs/linux/man/1-mh-mkstemp/">mh-mkstemp</a></i>(1), <i><a href="/docs/linux/man/5-mh-profile/">mh-profile</a></i>(5), <i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1), <i><a href="/docs/linux/man/1-mhlist/">mhlist</a></i>(1), <i><a href="/docs/linux/man/1-mhparam/">mhparam</a></i>(1), <i><a href="/docs/linux/man/1-mhshow/">mhshow</a></i>(1), <i><a href="/docs/linux/man/1-procmail/">procmail</a></i>(1), <i><a href="/docs/linux/man/5-procmailrc/">procmailrc</a></i>(5), <i><a href="/docs/linux/man/1-rcvstore/">rcvstore</a></i>(1), <i><a href="/docs/linux/man/1-rmm/">rmm</a></i>(1)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to cur
`<b>-decodetext 8bit</b>'
`<b>-decodetypes text,application/ics</b>'
`<b>-nodecodeheaderfieldbodies</b>'
`<b>-crlflinebreaks</b>'
`<b>-notextcharset</b>'
`<b>-reformat</b>'
`<b>-noreplacetextplain</b>'
`<b>-fixboundary</b>'
`<b>-fixcte</b>'
`<b>-checkbase64</b>'
`<b>-changecur</b>'
`<b>-noverbose</b>'</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder. The last message selected from a folder will become the current message, unless the <b>-nochangecur</b> switch is enabled. If the <b>-file</b> switch or an absolute pathname is used, the context will not be modified.</p>
