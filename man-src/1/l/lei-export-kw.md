---
title: "lei-export-kw(1)"
name: "lei-export-kw"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-export-kw/"
description: "lei-export-kw – export keywords (flags) to Maildir and IMAP folders"
---

<p>lei-export-kw – export keywords (flags) to Maildir and IMAP folders</p> <h2>SYNOPSIS</h2>
<p>lei export-kw --all=[&lt;remote|local&gt;]</p><p>lei export-kw MFOLDER [MFOLDER...]</p><h2>DESCRIPTION</h2>
<p>&quot;lei export-kw&quot; propagates keywords (e.g. &quot;seen&quot;, &quot;answered&quot;, &quot;flagged&quot;, etc.) from lei/store to IMAP folders and/or Maildirs. It only works for messages lei knows about (e.g. was used as a &quot;lei q --output&quot;, or imported via <b>lei-import</b>(1), or indexed via <b>lei-index</b>(1)).</p>
<p>It does not delete, write, nor modify messages themselves; it only sets metadata on Maildirs and IMAP folders.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--all</dt> 
<dd>Export to all local Maildirs and remote IMAP folders</dd> 
<dt>--all=local</dt> 
<dd>Export all local Maildirs</dd> 
<dt>--all=remote</dt> 
<dd>Export all remote IMAP folders</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-refresh-mail-sync</b>(1), <b>lei-tag</b>(1)</p>
