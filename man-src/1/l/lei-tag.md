---
title: "lei-tag(1)"
name: "lei-tag"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-tag/"
description: "lei-tag – set/unset metadata on messages"
---

<p>lei-tag – set/unset metadata on messages</p> <h2>SYNOPSIS</h2>
<p>lei tag [OPTIONS] FILE [FILE...] METADATA [METADATA...]</p><p>lei tag [OPTIONS] (-|--stdin) METADATA [METADATA...]</p><h2>DESCRIPTION</h2>
<p>Set or unset volatile metadata on messages. In JMAP terms, &quot;volatile metadata&quot; includes &quot;mailboxes&quot; (analogous to a folder or label) and a restricted set of &quot;keywords&quot;. This supported keywords are the combination of system keywords (seen, answered, flagged, and draft), which map to Maildir flags and mbox Status/X-Status headers, as well as reserved keywords (forwarded, phishing, junk, and notjunk).</p>
<p>To add a label or keyword, prefix it with &quot;+L:&quot; and &quot;+kw:&quot;, respectively. To remove a label or keyword, use &quot;-L:&quot; or &quot;-kw:&quot;. For example, &quot;+kw:flagged&quot; would set the &quot;flagged&quot; keyword for the specified messages, and &quot;-L:INBOX&quot; would remove the &quot;INBOX&quot; label.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-F MAIL_FORMAT</dt> 
 
<dt>--in-format=MAIL_FORMAT</dt> 
<dd>Message input format: &quot;eml&quot;, &quot;mboxrd&quot;, &quot;mboxcl2&quot;, &quot;mboxcl&quot;, or &quot;mboxo&quot;. <p>Default: &quot;eml&quot;</p> </dd> 
<dt>-q</dt> 
 
<dt>--quiet</dt> 
<dd>Suppress feedback messages.</dd>
</dl> <h2>LABELS</h2>
<p>Labels are user-defined values analogous to IMAP/JMAP mailbox names. They must only contain lowercase characters, digits, and a limited amount of punctuation (e.g. &quot;.&quot;, &quot;-&quot;, &quot;@&quot;).</p>
<p>Messages may have multiple labels.</p> <h2>KEYWORDS</h2>
<p>Keywords are &quot;flags&quot; in Maildir and IMAP terminology. Common keywords include: &quot;seen&quot;, &quot;answered&quot;, &quot;flagged&quot;, and &quot;draft&quot;, though &quot;forwarded&quot;, &quot;phishing&quot;, &quot;junk&quot;, and &quot;notjunk&quot; are also supported.</p>
<p>When writing to various mboxes, the common keywords will be mapped to the &quot;Status&quot; and &quot;X-Status&quot; headers.</p>
<p>Messages may have multiple keywords.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-add-external</b>(1)</p>
