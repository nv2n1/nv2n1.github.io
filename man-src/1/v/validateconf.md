---
title: "validateconf(1)"
name: "validateconf"
section: "1"
letter: "v"
url: "/docs/linux/man/1-validateconf/"
description: "validateconf – This utility can be used to validate the tsocks.conf configuration file."
---

<p><b>validateconf</b> - This utility can be used to validate the tsocks.conf configuration file.</p> <h2>SYNOPSIS</h2>
<pre><code>validateconf [-f config file] [-t hostnameip[:port]]</code></pre><h2>DESCRIPTION</h2>
<p><b>validateconf</b> can be used to verify the configuration file. It checks the format of the file and also the contents for errors. Having read the file it dumps the configuration to the screen in a formatted, readable manner. This can be extremely useful in debugging problems.</p>
<p>validateconf can read a configuration file from a location other than the location specified at compile time with the -f &lt;filename&gt; command line option.</p>
<p>Normally validateconf simply dumps the configuration read to the screen (in a nicely readable format), however it also has a useful 'test' mode. When passed a hostname/ip on the command line like -t &lt;hostname/ip&gt;, validateconf determines which of the SOCKS servers specified in the configuration file would be used by tsocks to access the specified host.</p> <h2>SEE ALSO</h2>
<p>tsocks.conf(5) <a href="/docs/linux/man/8-tsocks/">tsocks</a>(8)</p> <h2>AUTHOR</h2>
<p>This manpage was created by gustavo panizzo &lt;gfa@zumbi.com.ar&gt; for the Debian package of tsocks. It may be used by others.</p>
