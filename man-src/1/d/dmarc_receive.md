---
title: "dmarc_receive(1)"
name: "dmarc_receive"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmarc_receive/"
description: "dmarc_receive – receive aggregate reports via IMAP, mbox, or message file(s)"
---

<p>dmarc_receive – receive aggregate reports via IMAP, mbox, or message file(s)</p> <h2>USAGE</h2>
<pre> dmarc_receive [ --imap | --mbox | --file ]
</pre> <h2>DESCRIPTION</h2>
<p>This script processes incoming DMARC reports from IMAP, files, or a mbox formatted file.</p> <h3>IMAP</h3>
<p>To process reports with IMAP, you must configure the [imap] settings in mail-dmarc.ini. This program will:</p>

<pre> * log into the IMAP account
 * select the specified folder (INBOX, dmarc, etc)
 * for every unread (Unseen) message, search for DMARC reports
</pre>
<p><i>IMAP Aggregate report</i></p>
<p>IMAP aggregate reports are detected by the presence of zip or gzip attachments. When an aggregate report is detected:</p>

<pre> * the attachment is decompressed
 * the XML is parsed
 * the report is saved to the report store
 * the message is marked as read/seen
 * move message to [imap][a_done] folder (if defined)
</pre>
<p><i>IMAP Forensic report</i></p>
<p>IMAP forensic reports are detected by the presence of the content-types message/feedback-report and text/rfc822-headers. When a forensic report is detected it is moved to the [imap][f_done] IMAP folder.</p> <h3>File as message</h3>
<p>Accepts the filename of a file containing a mail message. The message is parsed and stored.</p> <h3>Mbox</h3>
<p>Accepts the filename of a mbox format file containing mail messages. The messages are parsed and stored.</p>
