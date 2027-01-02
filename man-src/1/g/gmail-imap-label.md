---
title: "gmail-imap-label(1)"
name: "gmail-imap-label"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gmail-imap-label/"
description: "gmail-imap-label – IMAP proxy for Google's Gmail that retrieves message labels"
---

<p>gmail-imap-label – IMAP proxy for Google's Gmail that retrieves message labels</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>SYNOPSIS</h2>
<pre><code>    gmail-imap-label [-?hpv] [long options...]
      -p --port       local port to connect to (default: 10143)
      -v --verbose    increase verbosity (multiple flags for more verbosity)
      -? -h --help    print usage message and exit</code></pre><h2>NAME</h2>
<p>gmail-imap-label - IMAP proxy for Google's Gmail that retrieves message labels</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p </b><b><i>port-number</i></b>, <b>--port </b><b><i>port-number</i></b><b></b></dt> 
<dd>Set the local port for the IMAP proxy. The default port is 10143.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Set the verbosity level. Multiple flags increase the verbosity level (e.g. -v, -vv, -vvv).</dd> 
<dt><b>-h</b>, <b>-?</b>, <b>--help</b></dt> 
<dd>Print a brief help message and exits.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Description of proxy available in Net::Gmail::IMAP::Label.</p> <h2>AUTHOR</h2>
<p>Zakariyya Mughal &lt;zmughal@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2011 by Zakariyya Mughal &lt;zmughal@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
