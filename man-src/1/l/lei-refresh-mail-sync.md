---
title: "lei-refresh-mail-sync(1)"
name: "lei-refresh-mail-sync"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-refresh-mail-sync/"
description: "lei-refresh-mail-sync – refresh sync info with Maildir, IMAP"
---

<p>lei-refresh-mail-sync – refresh sync info with Maildir, IMAP</p> <h2>SYNOPSIS</h2>
<p>lei refresh-mail-sync --all[=&lt;remote|local&gt;]</p><p>lei refresh-mail-sync MFOLDER [MFOLDER...]</p><h2>DESCRIPTION</h2>
<p>&quot;lei refresh-mail-sync&quot; is intended to keep old messages indexed with <b>lei-index</b>(1) retrievable if Maildir flags change a filename. It will prune invalid entries for messages which no longer exist in a Maildir.</p>
<p>It is also useful for ensuring <b>lei-export-kw</b>(1) can propagate keyword (flag) changes to Maildirs and IMAP folders.</p>
<p>It only needs read-only access to Maildirs and IMAP folders and will not attempt to write to them at all.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--all</dt> 
<dd>Refresh all local Maildirs and remote IMAP folders</dd> 
<dt>--all=local</dt> 
<dd>Refresh all local Maildirs</dd> 
<dt>--all=remote</dt> 
<dd>Refresh all remote IMAP folders</dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-index</b>(1), <b>lei-export-kw</b>(1), <b>lei-ls-mail-sync</b>(1)</p>
