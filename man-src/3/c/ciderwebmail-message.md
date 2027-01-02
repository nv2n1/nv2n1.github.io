---
title: "CiderWebmail::Message(3)"
name: "ciderwebmail-message"
section: "3"
letter: "c"
url: "/docs/linux/man/3-ciderwebmail-message/"
description: "CiderWebmail::Message"
---

<h3>get_part_by_part_id({ part_id =&gt; '1.2.3' })</h3>
<p>takes the part_id of a message part and returns the CiderWebmail::Part object of a bodypart of this message</p> <h3>get_part_by_body_id({ body_id =&gt; $body_id })</h3>
<p>takes the body_id (cid) of a message part and returns the CiderWebmail::Part object of a bodypart of this message</p> <h3>get_header($header)</h3>
<p>Returns the first value found for the named header</p> <h3><b>flags()</b></h3>
<p>returns hashref of IMAP flags for this message</p> <h3><b>subject()</b></h3>
<p>Shortcut getting the subject or 'No Subject' if none is available.</p> <h3><b>from()</b></h3>
<p>Shortcut for getting the 'from' header</p> <h3><b>to()</b></h3>
<p>Shortcut for getting the 'to' header</p> <h3><b>reply_to()</b></h3>
<p>Shortcut for getting the 'reply-to' header</p> <h3><b>list_post()</b></h3>
<p>Shortcut for getting the 'list-post' header</p> <h3><b>cc()</b></h3>
<p>Shortcut for getting the 'CC' header</p> <h3><b>message_id()</b></h3>
<p>Shortcut for getting the 'Message-ID' header</p> <h3><b>references()</b></h3>
<p>Shortcut for getting the 'References' header</p> <h3><b>mark_read()</b></h3>
<p>Mark the message as read</p> <h3><b>mark_answered()</b></h3>
<p>Mark the message as answered</p> <h3><b>date()</b></h3>
<p>Returns the 'date' header as datetime object</p> <h3><b>delete()</b></h3>
<p>Deletes the message from the server.</p> <h3><b>toggle_important()</b></h3>
<p>Toggles the important/flagged IMAP flag of the message.</p> <h3>move({target_folder =&gt; 'Folder 1'})</h3>
<p>Moves the message on the server to the named folder.</p> <h3>as_string</h3>
<p>Returns the full message source text.</p>
