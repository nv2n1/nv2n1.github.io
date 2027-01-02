---
title: "kramdown-rfc2629(1)"
name: "kramdown-rfc2629"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kramdown-rfc2629/"
description: "kramdown-rfc – tool to generate XML2RFC XML from Markdown"
---

<p><b>kramdown-rfc</b> - tool to generate XML2RFC XML from Markdown</p> <h2>SYNOPSIS</h2>
<pre><code>kramdown-rfc [mydraft.mkd]</code></pre><h2>DESCRIPTION</h2>
<p><b>kramdown</b>(1) is a markdown parser by Thomas Leitner, which has a number of backends for generating HTML, Latex, and markdown again.</p>
<p><b>kramdown-rfc</b> is an additional backend to that: it allows the generation of XML2RFC XML markup (also known as RFC 2629, RFC 7449, or RFC 7991 compliant markup), designed as a source format for documents in the Internet-Drafts (I-Ds) and Request for Comments (RFC) series, to be processed by the <b>xml2rfc</b> utility.</p>
<p>If no file specified, STDIN will be used. If you are typing input, you can send an EOF by pressing ^D.</p>
 <h2>EXAMPLE</h2><p> <b>kramdown-rfc</b> <i>mydraft.mkd</i> &gt; <i>mydraft.xml</i> <br/> <b>xml2rfc</b> <i>mydraft.xml</i></p>
 <h2>AUTHOR</h2>
<p><b>kramdown-rfc</b> is written by Carsten Bormann &lt;cabo@tzi.org&gt;. This manual page was written by Cédric Boutillier &lt;boutil@debian.org&gt; for the Debian project.</p>
 <h2>SEE ALSO</h2>
<p><b>kramdown</b>(1), <b>xml2rfc</b>(1).</p>
