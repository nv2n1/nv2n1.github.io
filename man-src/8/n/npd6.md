---
title: "npd6(8)"
name: "npd6"
section: "8"
letter: "n"
url: "/docs/linux/man/8-npd6/"
description: "npd6 – neighbor proxy daemon ipv6"
---

<p>npd6 – neighbor proxy daemon ipv6</p> <h2>SYNOPSIS</h2>
<pre><code>npd6 [ -hvcdDf] [ -c configfile ] [ -l logfile ]</code></pre><h2>DESCRIPTION</h2>
<p>npd6 is a daemon which listens on nominated interfaces for IPv6 Neighbor Solicitations which match defined prefixes. It will answer them with an appropriate Neighbor Advertisement.</p>
<p>npd6 is configured using a config file (default /etc/npd6.conf) and also has a number of cli options to enable various levels of logging, debug, etc.</p>
<p>Please read the man page for the config file for much more information.</p>

 <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Displays short usage summary and then exits.</p><p><b>-v, --version</b></p><p>Displays the version of npd6 and then exits.</p> <dl> 
<dt><b>-c </b><i>configfile</i><b>, --config </b><i>configfile</i></dt> 
<dd>Alternate config file. Default is /etc/npd6.conf See npd6.conf(5).  </dd>
</dl><p><br/>
<b>-d, --debug</b></p><p>Enable debug logging - moderate.</p><p><b>-D, --debug2</b></p><p>Enable more debug logging - lots.</p><p><b>-f, --foreground</b></p><p>Run npd6 in the foreground, staying attached to the terminal. Default is that it daemonizes otherwise. Typically used for debugging, etc.</p> <dl> 
<dt><b>-l </b><i>logfile</i><b>, --logfile </b><i>logfile</i></dt> 
<dd>The default is that npd6 logs via syslog. This parameter tells it to log directly to the nominated file.  </dd>
</dl>
 <h2>FILES</h2>
<p><i>/etc/npd6.conf</i></p>
<p>Default configuration file.</p><p><i>/var/log/npd6</i></p><p>Default log file (if used)</p> <h2>SEE ALSO</h2>
<p>npd6.conf(5)</p>
 <h2>BUGS</h2>
<p>No known bugs - Please report them to npd6Project@gmail.com</p> <h2>AUTHOR</h2>
<p>Sean Groarke (sgroarke@gmail.com)</p>
