---
title: "lit2epub(1)"
name: "lit2epub"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lit2epub/"
description: "lit2epub – simple LIT to EPUB conversion"
---

<p>lit2epub – simple LIT to EPUB conversion</p> <h2>SYNOPSIS</h2>
<pre><code>lit2epub lit-document [epub-document]</code></pre><h2>DESCRIPTION</h2>
<p><b>lit2epub</b> is a command line tool for converting a LIT document to an EPUB document. It uses <i>clit</i> and <i>zip</i> for the conversion.</p>
<p><b>lit2epub</b> needs to be run with at least one arguments, the LIT document to be converted. The second argument, <i>epub-document</i>, is the resulting EPUB document. If it is not specified, the output EPUB is named after the input LIT document, with the <i>.lit</i> extension changed in <i>.epub</i>, and placed in the same directory as the LIT document.</p>
 <h2>AUTHOR</h2>
<p>lit2epub was written by Ely Levy &lt;elylevy@cs.huji.ac.il&gt;.</p>
<p>This manual page was written by Pino Toscano &lt;pino@kde.org&gt;, for the Debian project (but may be used by others).</p>
