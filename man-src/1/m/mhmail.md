---

title: "mhmail(1)"
name: "mhmail"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mhmail/"
description: "mhmail – send or read mail non-interactively with nmh"
---

<p>mhmail – send or read mail non-interactively with nmh</p> <h2>SYNOPSIS</h2>
<p>mhmail [-help] [-version] [-to] addrs ... [-attach file] [-body text] [-cc addrs ...] [-from addr] [-headerfield name:value] [-subject subject] [-resent] [switches for post ... | -profile [switches for send ...]] [-send | -nosend]</p><p>mhmail with no arguments is equivalent to inc</p><h2>DESCRIPTION</h2>
<p><b>mhmail</b> is intended as a replacement, compatible with <b>nmh</b>, for the standard Berkeley mail program (<b>mail</b> or <b>mailx</b>). <b>nmh</b> is intended for the use of programs such as <b>cron</b>, which expect to send mail automatically. It is also used by some <b>nmh</b> commands to mail error notifications. Although <b>mhmail</b> can be used interactively, it is recommended that <b>comp</b> and <b>send</b> be used instead, to send messages.</p>
<p>When invoked without arguments, <b>mhmail</b> simply invokes <b>inc</b> to incorporate new messages from the user's mail drop.</p>
<p>When one or more addresses are specified, a message is read from the standard input and spooled to a temporary file. <b>mhmail</b> then invokes by default, with the name of the temporary file as its argument, to by default, with the name of the temporary file as its argument to deliver the message to the specified address.</p>
<p>The <b>-subject</b> switch can be used to specify the “Subject:” field of the message. “Subject:” field of the message.</p>
<p>The <b>-resent</b> switch indicates that the message body is a fully formed message that will be resent, as <b>dist</b> would do. For example:</p>
 <pre>mhmail u2@example.com -resent &lt;`mhpath cur`</pre> <p>By default, <b>mhmail</b> will read the message to be sent from the standard input. You can specify the text of the message at the command line with the <b>-body</b> <i>text</i> switch. If the standard input has zero length, <b>mhmail</b> will not send the message and return with status 1. You can use the switch <b>-body</b> “” to force an empty message.</p>
<p>Normally, addresses appearing as arguments are put in the “To:” field. At least one such address is required when sending a message, i.e., if any other switches are supplied. If the <b>-cc</b> switch is used, all addresses following it, even if there are intervening switches other than <b>-to</b>, are placed in the “cc:” field. The optional <b>-to</b> switch can appear in front of any addresses to signify their placement in the “To:” field. The <b>-to</b> and <b>-cc</b> switches may be given multiple times.</p>
<p>By using <b>-from</b> <i>addr</i>, you can specify the “From:” header of the draft. If no <b>-from</b> switch is used when sending, <b>mhmail</b> will supply a “From:” header field using the sender's local mailbox, see <i>localmbox</i> in <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5). Naturally, <b>post</b> will fill in the “Sender:” header correctly.</p>
<p>The <b>-headerfield</b> <i>name:value</i> switch adds a header field with the specified name and value to the message. (The <i>value</i> is called the <i>field body</i> in RFC 2822, but that's too easily confused with the message body.) There need not be a space after the colon that separates the name and value in the argument to this switch. It is usually best to enclose the argument in quotes to protect it from the shell. The <b>-headerfield</b> switch may be given multiple times to add multiple header fields, for example,</p>
 <pre>mhmail -from sender@example.com \
-headerfield 'MIME-Version:1.0' \
-headerfield 'Content-Type:text/plain; charset=utf-8' \
-headerfield 'Content-Transfer-Encoding:8bit' \
recipient@example.com</pre> <p>Note about this example: the <b>-attach</b> switch causes <i>MIME-Version</i> and <i>Content-Type</i> headers to be added to the message.</p>
<p>The <b>-profile</b> switch instructs <b>mhmail</b> to use <b>send</b> instead of <b>post</b> to send the message. This allows use of the user's context and aliases.</p>
<p>The <b>-attach</b> <i>file</i> switch attaches the specified file to the message. Use of <b>-attach</b> enables <b>-profile</b> because <b>mhmail</b> uses <b>send</b> to handle the attachment. It is usually best to enclose the argument in quotes to protect it from the shell. The <b>-attach</b> switch may be given multiple times to add multiple attachments.</p>
<p>The <b>-nosend</b> option shows the draft file that would be posted/sent on the command's standard output but does not post or send it. <b>-send</b> provides the default behavior of posting or sending the message. It can be used to disable <b>-nosend</b>, for example, when using a shell alias.</p>
<p>All other switches are passed to <b>post</b> if <b>-profile</b> is not used, or <b>send</b> if <b>-profile</b> is used.</p> <h2>FILES</h2>
<pre>^/usr/bin/mh/inc~^Program to incorporate mail drop into folder
^/usr/lib/mh/post~^Program to deliver a message
^/tmp/mhmail*~^Temporary copy of message</pre> <h2>PROFILE COMPONENTS</h2>
<p><b>mhmail</b> does <i>not</i> consult the user's <i>.mh_profile</i></p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-dist/">dist</a></i>(1), <i><a href="/docs/linux/man/1-send/">send</a></i>(1), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5), <i><a href="/docs/linux/man/1-send/">send</a></i>(1), <i><a href="/docs/linux/man/8-post/">post</a></i>(8)</p> <h2>DEFAULTS</h2>
<pre>`<b>-from localmbox</b>'
`<b>-profile</b>' is enabled by default only with <b>-attach</b>
`<b>-send</b>'</pre> <h2>CONTEXT</h2>
<p>If <b>inc</b> is invoked, then <b>inc</b>'s context changes occur. With the <b>-profile</b> switch, the context of <b>send</b> is used. <b>mhmail</b> does not read the context file itself.</p>
