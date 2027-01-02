---
title: "public-inbox-compact(1)"
name: "public-inbox-compact"
section: "1"
letter: "p"
url: "/docs/linux/man/1-public-inbox-compact/"
description: "public-inbox-compact – compact Xapian DBs in an inbox"
---

<p>public-inbox-compact – compact Xapian DBs in an inbox</p> <h2>SYNOPSIS</h2>
<p>public-inbox-compact INBOX_DIR</p><p>public-inbox-compact --all</p><h2>DESCRIPTION</h2>
<p>public-inbox-compact is a wrapper for <b><a href="/docs/linux/man/1-xapian-compact/">xapian-compact</a></b>(1) which locks the inbox and prevents other processes such as <b>public-inbox-watch</b>(1) or <b>public-inbox-mda</b>(1) from writing while it operates.</p>
<p>It enforces the use of the &quot;--no-renumber&quot; option of <b><a href="/docs/linux/man/1-xapian-compact/">xapian-compact</a></b>(1) which is required to work with the rest of the public-inbox search code.</p>
<p>This command is rarely needed for active inboxes.</p>
<p>Using the &quot;--compact&quot; option of <b>public-inbox-index</b>(1) is recommended, instead, and only when doing a &quot;--reindex&quot;.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--all</dt> 
<dd>Compact all inboxes configured in ~/.public-inbox/config. This is an alternative to specifying individual inboxes directories on the command-line.</dd> 
<dt>--blocksize</dt> 
 
<dt>--no-full</dt> 
 
<dt>--fuller</dt> 
<dd>These options are passed directly to <b><a href="/docs/linux/man/1-xapian-compact/">xapian-compact</a></b>(1).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt>PI_CONFIG</dt> 
<dd>The default config file, normally &quot;~/.public-inbox/config&quot;. See <b>public-inbox-config</b>(5)</dd> 
<dt>XAPIAN_FLUSH_THRESHOLD</dt> 
<dd>The number of documents to update before committing changes to disk. This environment is handled directly by Xapian, refer to Xapian API documentation for more details. <p>Default: 10000</p> </dd>
</dl> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2018-2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-xapian-compact/">xapian-compact</a></b>(1), <b>public-inbox-index</b>(1)</p>
