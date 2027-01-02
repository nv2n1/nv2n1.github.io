---
title: "lei-add-watch(1)"
name: "lei-add-watch"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lei-add-watch/"
description: "lei-add-watch – watch for new messages and flag changes"
---

<p>lei-add-watch – watch for new messages and flag changes</p> <h2>SYNOPSIS</h2>
<pre><code>lei add-watch [OPTIONS] LOCATION [LOCATION...]</code></pre><h2>DESCRIPTION</h2>
<p>Tell lei to watch &quot;LOCATION&quot; for new messages and flag changes. Currently only Maildir locations are supported.</p>
<p>WARNING: watches are not always reliable, occasional use of <b>lei-index</b>(1) and <b>lei-refresh-mail-sync</b>(1) is recommended if <b>lei-daemon</b>(8) crashes or needs to be restarted. This will be improved in the future.</p> <h2>CONTACT</h2>
<p>Feedback welcome via plain-text mail to &lt;mailto:meta@public-inbox.org&gt;</p>
<p>The mail archives are hosted at &lt;https://public-inbox.org/meta/&gt; and &lt;http://4uok3hntl7oi7b4uf4rtfwefqeexfzil2w6kgk2jn5z2f764irre7byd.onion/meta/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright all contributors &lt;mailto:meta@public-inbox.org&gt;</p>
<p>License: AGPL-3.0+ &lt;https://www.gnu.org/licenses/agpl-3.0.txt&gt;</p> <h2>SEE ALSO</h2>
<p><b>lei-ls-watch</b>(1), <b>lei-rm-watch</b>(1)</p>
