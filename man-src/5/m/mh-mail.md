---
title: "mh-mail(5)"
name: "mh-mail"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mh-mail/"
description: "mh-mail – message format for nmh message system"
---

<p>mh-mail – message format for nmh message system</p> <h2>DESCRIPTION</h2>
<p><b>nmh</b> processes messages in a particular format. It should be noted that although neither Bell nor Berkeley mailers produce message files in the format that <b>nmh</b> prefers, <b>nmh</b> can read message files in that format.</p>
<p>Each user possesses a mail drop which initially receives all messages processed by <b>post</b>. <b>inc</b> will read from that mail drop and incorporate new messages found there into the user's own mail folders (typically “<i>+inbox</i>”). The mail drop consists of one or more messages.</p>
<p>Messages are expected to consist of lines of text. Graphics and binary data are not handled. No data compression is accepted. All text is clear ASCII 7-bit data.</p>
<p>The general “memo” framework of RFC 822 is used. A message consists of a block of information in a rigid format, followed by general text with no specified format. The rigidly formatted first part of a message is called the header, and the free-format portion is called the body. The header must always exist, but the body is optional. These parts are separated by an empty line, i.e., two consecutive newline characters. Within <b>nmh</b>, the header and body may be separated by a line consisting of dashes:</p>
 <pre>From: Local Mailbox &lt;user@example.com&gt;
To:
cc:
Fcc: +outbox
Subject:</pre> <p>The header is composed of one or more header items. Each header item can be viewed as a single logical line of ASCII characters. If the text of a header item extends across several real lines, the continuation lines are indicated by leading spaces or tabs.</p>
<p>Each header item is called a component and is composed of a keyword or name, along with associated text. The keyword begins at the left margin, may <i>not</i> contain spaces or tabs, may not exceed 63 characters (as specified by RFC 822), and is terminated by a colon (`:'). Certain components (as identified by their keywords) must follow rigidly defined formats in their text portions.</p>
<p>The text for most formatted components (e.g., “Date:” and “Message-Id:”) is produced automatically. The only ones entered by the user are address fields such as “To:”, “cc:”, etc. Internet addresses are assigned mailbox names and host computer specifications. The rough format is “local@domain”, such as “MH@UCI”, or “MH@UCI-ICSA.ARPA”. Multiple addresses are separated by commas. A missing host/domain is assumed to be the local host/domain.</p>
<p>As mentioned above, a blank line (or a line of dashes) signals that all following text up to the end of the file is the body. No formatting is expected or enforced within the body.</p>
<p>Following is a list of header components that are considered meaningful to various <b>nmh</b> programs.</p>
<p><b>Date</b>:</p>
<p>Added by <b>post</b>, contains date and time of the message's entry into the mail transport system.</p>
<p><b>From</b>:</p>
<p>This header is filled in by default with the system's idea of the user's local mailbox. This can be changed with the <b>Local-Mailbox</b> profile entry. It contains the address of the author or authors (may be more than one if a “Sender:” field is present). For a standard reply (using <b>repl</b>), the reply address is constructed by checking the following headers (in this order): “Mail-Reply-To:”, “Reply-To:”, “From:”, “Sender:”. A “From:” header MUST exist when the message is sent to <b>post</b>, otherwise the message will be rejected.</p>
<p><b>Envelope-From</b>:</p>
<p>Used by <b>post</b> to specify a value for the sender's envelope address to the mail transport system. If omitted, <b>post</b> will use the value of the “Sender:” or the “From:” header. See <i><a href="/docs/linux/man/1-send/">send</a></i>(1) for more details.</p>
<p><b>Mail-Reply-To</b>:</p>
<p>For a standard reply (using <b>repl</b>), the reply address is constructed by checking the following headers (in this order): “Mail-Reply-To:”, “Reply-To:”, “From:”, “Sender:”.</p>
<p><b>Mail-Followup-To</b>:</p>
<p>When making a “group” reply (using <b>repl</b> <b>-group</b>), any addresses in this field will take precedence, and no other reply address will be added to the draft. If this header is not available, then the return addresses will be constructed from the “Mail-Reply-To:”, or “Reply-To:”, or “From:”, along with adding the addresses from the headers “To:”, “cc:”, as well as adding your personal address.</p>
<p><b>Reply-To</b>:</p>
<p>For a standard reply (using <b>repl</b>), the reply address is constructed by checking the following headers (in this order): “Mail-Reply-To:”, “Reply-To:”, “From:”, “Sender:”.</p>
<p><b>Sender</b>:</p>
<p>Required by <b>post</b> in the event that the message has multiple addresses on the “From:” line. It is otherwise optional. This line should contain the address of the actual sender.</p>
<p><b>To</b>:</p>
<p>Contains addresses of primary recipients.</p>
<p><b>cc</b>:</p>
<p>Contains addresses of secondary recipients.</p>
<p><b>Bcc</b>:</p>
<p>Still more recipients. However, the “Bcc:” line is not copied onto the message as delivered, so these recipients are not listed. <b>nmh</b> uses an encapsulation method for blind copies, see <i><a href="/docs/linux/man/1-send/">send</a></i>(1).</p>
<p><b>Dcc</b>:</p>
<p>Still more recipients. However, the “Dcc:” line is not copied onto the messages as delivered. Recipients on the “Dcc:” line receive the same message as recipients on the “To:” and “cc:” lines. See <i><a href="/docs/linux/man/1-send/">send</a></i>(1) for more details. <b>Dcc</b> is not supported with the <b>sendmail/pipe</b> mail transport method.</p>
<p><b>Fcc</b>:</p>
<p>Causes <b>post</b> to copy the message into the specified folder for the sender, if the message was successfully given to the transport system.</p>
<p><b>Message-ID</b>:</p>
<p>A unique message identifier added by <b>post</b> if the <b>-msgid</b> flag is set.</p>
<p><b>Subject</b>:</p>
<p>Sender's commentary. It is displayed by <b>scan</b>.</p>
<p><b>In-Reply-To</b>:</p>
<p>A commentary line added by <b>repl</b> when replying to a message.</p>
<p><b>Resent-Date</b>:</p>
<p>Added when redistributing a message by <b>post</b>.</p>
<p><b>Resent-From</b>:</p>
<p>Used instead of the “From:” header when <b>post</b> redistributes a message. See “From:”.</p>
<p><b>Resent-To</b>:</p>
<p>New recipients for a message resent by <b>dist</b>.</p>
<p><b>Resent-cc</b>:</p>
<p>Still more recipients. See “cc:” and “Resent-To:”.</p>
<p><b>Resent-Bcc</b>:</p>
<p>Even more recipients. See “Bcc:” and “Resent-To:”.</p>
<p><b>Resent-Fcc</b>:</p>
<p>Copy resent message into a folder. See “Fcc:” and “Resent-To:”.</p>
<p><b>Resent-Message-Id</b>:</p>
<p>A unique identifier glued on by <b>post</b> if the <b>-msgid</b> flag is set. See “Message-Id:” and “Resent-To:”.</p>
<p><b>Resent</b>:</p>
<p>Annotation for <b>dist</b> under the <b>-annotate</b> option.</p>
<p><b>Forwarded</b>:</p>
<p>Annotation for <b>forw</b> under the <b>-annotate</b> option.</p>
<p><b>Replied</b>:</p>
<p>Annotation for <b>repl</b> under the <b>-annotate</b> option.</p>
<p><b>Attach</b>:</p>
<p>Used by <b>mhbuild</b> to specify a filename to attach to this message. See <i><a href="/docs/linux/man/1-mhbuild/">mhbuild</a></i>(1) for more information.</p> <h2>FILES</h2>
<dl> 
<dt>/var/mail/$USER</dt> 
<dd>Location of mail drop.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Standard for the Format of ARPA Internet Text Messages</i> (RFC 822)</p> <h2>CONTEXT</h2>
<p>None</p>
