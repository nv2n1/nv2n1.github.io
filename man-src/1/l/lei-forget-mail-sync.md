---
title: "lei-forget-mail-sync(1)"
name: "lei-forget-mail-sync"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-forget-mail-sync/"
description: "lei-forget-mail-sync – forget sync information for a mail folder"
---

<p>lei-forget-mail-sync – forget sync information for a mail folder</p> <h2>SYNOPSIS</h2>
<pre><code>lei forget-mail-sync [OPTIONS] LOCATION [LOCATION...]</code></pre><h2>DESCRIPTION</h2>
<p>Forget synchronization information for &quot;LOCATION&quot;, an IMAP or Maildir folder. Note that this won't delete any messages on the filesystem. Users using <b>lei-index</b>(1) without <b>lei-import</b>(1) will be left with dangling references in search results.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2021 all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-ls-mail-sync</b>(1), <b>lei-index</b>(1)</p>
