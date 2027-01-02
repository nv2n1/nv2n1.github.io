---
title: "Net::Gmail::IMAP::Label(3)"
name: "net-gmail-imap-label"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-gmail-imap-label/"
description: "Net::Gmail::IMAP::Label – IMAP proxy for Google's Gmail that retrieves message labels"
---

<p>Net::Gmail::IMAP::Label – IMAP proxy for Google's Gmail that retrieves message labels</p> <h2>VERSION</h2>
<p>version 0.008</p> <h2>SYNOPSIS</h2>
<pre><code>    gmail-imap-label [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a proxy that sits between an IMAP client and Gmail's IMAPS server and adds GMail labels to the X-Label header. This proxy uses the Gmail IMAP extensions &lt;https://developers.google.com/gmail/imap/imap-extensions#access_to_gmail_labels_x-gm-labels&gt;.</p>
<p>To use this proxy, your e-mail client will need to connect to the proxy using the IMAP protocol (without SSL).</p> <h2>EXAMPLES</h2>
<p>The simplest way of starting is to run the proxy on the default port of 10143:</p>

<pre>    gmail-imap-label
</pre>
<p>An alternative port can be specified using the <b>--port</b> option</p>

<pre>    gmail-imap-label --port 993
</pre>
<p>The proxy has been tested with both mutt (v1.5.21) and offlineimap (v6.3.4). Example configuration files for these are available in the &quot;doc&quot; directory.</p>
<p>With mutt, you may have to clear the header cache every so often so that any updated labels are available inside the UI.</p> <h2>INSTALLATION</h2>
<p>You can either install the package from CPAN &lt;http://p3rl.org/Net::Gmail::IMAP::Label&gt; or from your package manager.</p>
<p>To install the Debian package &lt;https://packages.debian.org/libnet-gmail-imap-label-perl&gt;, run</p>

<pre>    apt-get install libnet-gmail-imap-label-perl
</pre> <h2>SEE ALSO</h2>
<p>See gmail-imap-label for a complete listing of options.</p> <h2>BUGS</h2>
<p>Report bugs and submit patches to the repository on Github &lt;https://github.com/zmughal/gmail-imap-label&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011 Zakariyya Mughal.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either:</p>
<ul> <li>the ISC license, or</li> <li>the Artistic License version 2.0.</li>
</ul> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Paul DeCarlo &lt;http://pjdecarlo.com/&gt; for pointing out the Gmail IMAP extensions that made this a whole lot easier than what I had originally planned on doing.</p> <h2>AUTHOR</h2>
<p>Zakariyya Mughal &lt;zmughal@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2011 by Zakariyya Mughal &lt;zmughal@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
