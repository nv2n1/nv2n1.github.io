---

title: "scan(1)"
name: "scan"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scan/"
description: "scan – produce a summary listing of nmh messages"
---

<p>scan – produce a summary listing of nmh messages</p> <h2>SYNOPSIS</h2>
<pre><code>scan [-help] [-version] [+folder] [msgs] [-clear | -noclear] [-form formatfile] [-format string] [-header | -noheader] [-width columns] [-reverse | -noreverse] [-file filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>scan</b> produces a one-line-per-message listing of the specified folder or messages. Each <b>scan</b> line contains the message number (name), the date, the “From:” field, the “Subject” field, and, if room allows, some of the body of the message. For example:</p>
 <pre>15+	10/05 crocker	nned  &lt;&lt;Last week I asked some of
16-	10/05 crocker	message id format  &lt;&lt;I recommend
18	10/06 brien	Re: Exit status from mkdir
19	10/07*brien	“scan” listing format in nmh</pre> <p>The `+' on message 15 indicates that it is the current message.</p>
<p>The `-' on message 16 indicates that it has been replied to, as indicated by a “Replied:” component (produced by the <b>-annotate</b> switch to the <b>repl</b> command).</p>
<p>The `*' on message 19 indicates that no “Date:” header was present. The time of last modification of the message is given instead.</p>
<p>If there is sufficient room left on the <b>scan</b> line after the subject, the line will be filled with text from the body, preceded by “&lt;&lt;”, and terminated by “&gt;&gt;” if the body is sufficiently short. <b>scan</b> actually reads each of the specified messages and parses them to extract the desired fields. During parsing, appropriate error messages will be produced if there are format errors in any of the messages.</p>
<p>By default, <b>scan</b> will decode RFC 2047 (MIME) encoding in these scan listings. <b>scan</b> will only decode these fields if your terminal can natively display the character set used in the encoding. You should set the appropriate <i><a href="/docs/linux/man/1-locale/">locale</a></i>(1) environment variables to your native character set, if it is not US-ASCII. See <i><a href="/docs/linux/man/1-locale/">locale</a></i>(1) for more details on the appropriate environment variables.</p>
<p>The switch <b>-reverse</b>, makes <b>scan</b> list the messages in reverse order.</p>
<p>The <b>-file</b> <i>filename</i> switch allows the user to obtain a <b>scan</b> listing of a mail drop. This listing includes every message in the mail drop (you can't scan individual messages). The switch <b>-reverse</b> is ignored with this option. If <i>filename</i> is a file, it can be in <b>mbox</b> or <b>MMDF</b> format, as produced by <b>packf</b>. If <i>filename</i> is a directory, it is considered to be in <b>Maildir</b> format.</p>
<p>The switch <b>-width</b> <i>columns</i> may be used to specify the width of the scan line. The default is to use the width of the terminal.</p>
<p>The <b>-header</b> switch produces a header line prior to the <b>scan</b> listing. Currently, the name of the folder and the current date and time are output (see the <b>HISTORY</b> section for more information).</p>
<p>If the <b>-clear</b> switch is used and <b>scan</b>'s output is directed to a terminal, then <b>scan</b> will consult the environment variables <b>$TERM</b> and <b>$TERMCAP</b> to determine your terminal type in order to find out how to clear the screen prior to exiting. If the <b>-clear</b> switch is used and <b>scan</b>'s output is not directed to a terminal (e.g., a pipe or a file), then <b>scan</b> will send a formfeed prior to exiting.</p>
<p>For example, the command:</p>

<p>(scan -clear -header; show all -show pr -f) | lpr</p>
<p>produces a scan listing of the current folder, followed by a formfeed, followed by a formatted listing of all messages in the folder, one per page. Omitting “<b>-show pr -f</b>” will cause the messages to be concatenated, separated by a one-line header and two blank lines.</p>
<p>To override the output format used by <b>scan</b>, the <b>-format</b> <i>string</i> or <b>-form</b> <i>file</i> switches are used. This permits individual fields of the scan listing to be extracted with ease. The string is simply a format string and the file is simply a format file. See <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) for the details.</p>
<p>In addition to the standard <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) escapes, <b>scan</b> also recognizes the following additional <i>component</i> escapes:</p>
 <pre><i>Escape	Returns	Description</i>
body	string	the (compressed) first part of the body
dtimenow	date	the current date
folder	string	the name of the current folder</pre> <p>{<b>body</b>} returns a string without MIME decoding, i.e. the MIME boundary separator may be the first text shown.</p>
<p>If no date header is present in the message, the <i>function</i> escapes which operate on {<b>date</b>} will return values for the date of last modification of the message file itself. This feature is handy for scanning a draft folder, as message drafts usually aren't allowed to have dates in them.</p>
<p>The <b>/etc/nmh</b> directory contains several format files as examples of customized <b>scan</b> output.</p>
<p><b>scan</b> will update the <b>nmh</b> context prior to starting the listing, so interrupting a long <b>scan</b> listing preserves the new context. <b>nmh</b> purists hate this idea.</p> <h2>FILES</h2>
<pre>^$HOME/.mh_profile~^The user profile</pre> <h2>PROFILE COMPONENTS</h2>
<pre>^Path:~^To determine the user's nmh directory
^Alternate-Mailboxes:~^To determine the user's mailboxes
^Current-Folder:~^To find the default current folder</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-pick/">pick</a></i>(1), <i><a href="/docs/linux/man/1-show/">show</a></i>(1), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5)</p> <h2>DEFAULTS</h2>
<pre>`<b>+folder</b>' defaults to the current folder
`<b>msgs</b>' defaults to all
`<b>-format</b>' defaulted as described above
`<b>-noheader</b>'
`<b>-width</b>' defaulted to the width of the terminal</pre> <h2>CONTEXT</h2>
<p>If a folder is given, it will become the current folder.</p> <h2>HISTORY</h2>
<p>Prior to using the format string mechanism, <b>-header</b> used to generate a heading saying what each column in the listing was. Format strings prevent this from happening.</p> <h2>BUGS</h2>
<p>The value of each <i>component</i> escape is set by <b>scan</b> to the contents of the first message header <b>scan</b> encounters with the corresponding component name; any following headers with the same component name are ignored.</p>
