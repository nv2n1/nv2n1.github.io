---
title: "public-inbox-glossary(7)"
name: "public-inbox-glossary"
section: "7"
letter: "p"
url: "/docs/linux/man/7-public-inbox-glossary/"
description: "public-inbox-glossary – glossary for public-inbox"
---

<p>public-inbox-glossary – glossary for public-inbox</p> <h2>DESCRIPTION</h2>
<p>public-inbox combines several independently-developed protocols and data formats with overlapping concepts. This document is intended as a guide to identify and clarify overlapping concepts with different names.</p>
<p>This is mainly intended for hackers of public-inbox, but may be useful for administrators of public-facing services and/or users building tools.</p> <h2>TERMS</h2>
<dl> 
<dt>IMAP UID, NNTP article number, on-disk Xapian docid</dt> 
<dd>A sequentially-assigned positive integer. These integers are per-inbox, or per-extindex. This is the &quot;num&quot; column of the &quot;over&quot; table in &quot;over.sqlite3&quot;</dd> 
<dt>tid, THREADID</dt> 
<dd>A sequentially-assigned positive integer. These integers are per-inbox or per-extindex. In the future, this may be prefixed with &quot;T&quot; for JMAP (RFC 8621) and RFC 8474. This may not be strictly compliant with RFC 8621 since inboxes and extindices are considered independent entities from each other. <p>This is the &quot;tid&quot; column of the &quot;over&quot; table in &quot;over.sqlite3&quot;</p> </dd> 
<dt>blob</dt> 
<dd>For email, this is the git blob object ID (SHA-(1|256)) of an RFC-(822|2822|5322) email message.</dd> 
<dt>IMAP EMAILID, JMAP Email Id</dt> 
<dd>To-be-decided. This will likely be the git blob ID prefixed with &quot;g&quot; rather than the numeric UID to accommodate the same blob showing up in both an extindex and inbox (or multiple extindices).</dd> 
<dt>newsgroup</dt> 
<dd>The name of the NNTP newsgroup, see <b>public-inbox-config</b>(5).</dd> 
<dt>IMAP (folder|mailbox) slice</dt> 
<dd>A 50K slice of a newsgroup to accommodate the limitations of IMAP clients with <b>public-inbox-imapd</b>(1). This is the &quot;newsgroup&quot; name with a &quot;.$INTEGER_SUFFIX&quot;, e.g. a newsgroup named &quot;inbox.test&quot; would have its first slice named &quot;inbox.test.0&quot;, and second slice named &quot;inbox.test.1&quot; and so forth. <p>If implemented, the RFC 8474 MAILBOXID of an IMAP slice will NOT have the same Mailbox Id as the public-facing full JMAP mailbox.</p> </dd> 
<dt>inbox name, public JMAP mailbox name</dt> 
<dd>The HTTP(S) name of the public-inbox (&quot;publicinbox.&lt;name&gt;.*&quot;). JMAP will use this name rather than the newsgroup name since public-facing JMAP will be part of the PSGI code and not need a separate daemon like <b>public-inbox-nntpd</b>(1) or <b>public-inbox-imapd</b>(1)</dd> 
<dt>epoch</dt> 
<dd>A git repository used for blob storage. See &quot;GIT EPOCHS&quot; in <b>public-inbox-v2-format</b>(5).</dd> 
<dt>keywords, (IMAP|Maildir) flags, mbox Status + X-Status</dt> 
<dd>Private, per-message keywords or flags as described in RFC 8621 section 10.4. These are conveyed in the &quot;Status:&quot; and &quot;X-Status:&quot; headers for <b><a href="/docs/linux/man/5-mbox/">mbox</a></b>(5), as system IMAP FLAGS (RFC 3501 section 2.3.2), or Maildir info flags. <p><b>public-inbox-watch</b>(1) ignores drafts and trashed (deleted) messages. <b>lei-import</b>(1) ignores trashed (deleted) messages, but it imports drafts.</p> </dd> 
<dt>labels, private JMAP mailboxes</dt> 
<dd>For <b>lei</b>(1) users only. This will allow lei users to place the same email into one or more virtual folders for ease-of-filtering. This is NOT tied to public-inbox names, as messages stored by lei may not be public. <p>These are similar in spirit to arbitrary freeform &quot;tags&quot; in mail software such as <b>notmuch</b>(1) and non-system IMAP FLAGS.</p> </dd> 
<dt>volatile metadata (VMD)</dt> 
<dd>For <b>lei</b>(1) users only, this refers to the combination of keywords and labels which are subject to frequent change independently of immutable message content.</dd> 
<dt>IMAP INTERNALDATE, JMAP receivedAt, rt: search prefix</dt> 
<dd>The first valid timestamp value of Received: headers (top first). If no Received: header exists, the Date: header is used, and the current time if neither header(s) exist. When mirroring via git, this is the git commit time.</dd> 
<dt>IMAP SENT*, JMAP sentAt, dt: and d: search prefixes</dt> 
<dd>The first valid timestamp value of the Date: header(s). If no Date: header exists, the time from the Received: header is used, and then the current time if neither header exists. When mirroring via git, this is the git author time.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;http://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>public-inbox-v2-format</b>(5), <b>public-inbox-v1-format</b>(5), <b>public-inbox-extindex-format</b>(5), <b><a href="/docs/linux/man/7-gitglossary/">gitglossary</a></b>(7)</p>
