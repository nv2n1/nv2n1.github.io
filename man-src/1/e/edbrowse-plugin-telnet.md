---
title: "edbrowse-plugin-telnet(1)"
name: "edbrowse-plugin-telnet"
section: "1"
letter: "e"
url: "/docs/linux/man/1-edbrowse-plugin-telnet/"
description: "edbrowse-plugin-telnet – open a telnet or telnets URL for edbrowse"
---

<p>edbrowse-plugin-telnet – open a telnet or telnets URL for edbrowse</p> <h2>SYNOPSIS</h2>
<pre><code>edbrowse-plugin-telnet url</code></pre><h2>DESCRIPTION</h2>
<p><b>edbrowse-plugin-telnet</b> is a helper invoked by <b>edbrowse</b>(1) through the plugin config fragments installed in <i>/usr/share/edbrowse/plugins</i>. It is not normally run by hand.</p>
<p>The script splits <i>url</i> into scheme and host using <b>trurl</b>(1) and then execs <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1) against that host, letting <i>/etc/services</i> resolve the port from the scheme name. For a <b>telnets</b> URL it additionally passes <b>-z certrequired,secure,ssl</b> so that TLS is required and the server certificate is verified. Any other scheme is rejected.</p> <h2>EXIT STATUS</h2>
<p>Non-zero if no URL was given, if the scheme is neither <b>telnet</b> nor <b>telnets</b>, or if telnet itself fails.</p> <h2>SEE ALSO</h2>
<p><b>edbrowse</b>(1), <b><a href="/docs/linux/man/1-telnet/">telnet</a></b>(1), <b>trurl</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written for the Debian distribution.</p>
