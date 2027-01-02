---
title: "profanity-sendfile(1)"
name: "profanity-sendfile"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-sendfile/"
description: "/sendfile – the Profanity /sendfile command."
---

<p>/sendfile – the Profanity /sendfile command.</p>
 <h2>DESCRIPTION</h2>
<p>Send a file using XEP-0363 HTTP file transfer. If you are in an OMEMO session then the file will be encrypted (XEP-0454) as well.</p>
 <h2>SYNOPSIS</h2>
<pre><code>/sendfile &lt;file&gt;</code></pre><h2>ARGUMENTS</h2>
<p><b>&lt;file&gt;</b></p>
<p>Path to the file.</p>
 <h2>EXAMPLES</h2>
<p>/sendfile /etc/hosts</p>

<p>/sendfile ~/images/sweet_cat.jpg</p>
