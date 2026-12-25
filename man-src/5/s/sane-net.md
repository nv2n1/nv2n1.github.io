---
title: "sane-net(5)"
name: "sane-net"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-net/"
description: "sane-net – SANE network backend"
---

<p>sane-net – SANE network backend</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-net</b> library implements a SANE (Scanner Access Now Easy) backend that provides access to image acquisition devices through a network connection. This makes it possible to control devices attached to a remote host and also provides a means to grant users access to protected resources.</p>
 <h2>DEVICE NAMES</h2>
<p>This backend expects device names of the form:</p>

<p><i>host</i>:<i>device</i></p>
<p>Where <i>host</i> is the name (or IP address) of the (remote) host and <i>device</i> is the name of the device on this host that should be addressed. If the device name does not contain a colon (:), then the entire string is treated as the <i>device</i> string for the default host. The default host is the host listed last in the configuration file (see below).</p>
<p>An IPv6 address can be specified enclosed in square brackets:</p>

<p><i>[::1]</i>:<i>device</i></p> <h2>CONFIGURATION</h2>
<p>The <i>net.conf</i> file contains both backend options and a list of host names (or IP addresses) that should be contacted for scan requests. Anything that isn't one of the options listed below will be treated as an host name.</p>
<dl> 
<dt><b>connect_timeout = nsecs</b></dt> 
<dd>Timeout (in seconds) for the initial connection to the <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) server. This will prevent the backend from blocking for several minutes trying to connect to an unresponsive <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) host (network outage, host down, ...). The environment variable <b>SANE_NET_TIMEOUT</b> can also be used to specify the timeout at runtime.</dd>
</dl>
<p>Empty lines and lines starting with a hash mark (#) are ignored. Note that IPv6 addresses in this file do not need to be enclosed in square brackets. A sample configuration file is shown below:</p>

<p>scan-server.somedomain.firm
<br/>
192.168.0.1
<br/>
# this is a comment
<br/>
localhost
<br/>
::1</p>
<p>The above list of hosts can be extended at run-time using environment variable <b>SANE_NET_HOSTS</b>. This environment variable is a colon-separated list of hostnames or IP addresses that should be contacted in addition to the hosts mentioned in the configuration file. For example, a user could set the environment variable to the string:</p>

<p>new.scanner.com:[::1]:192.168.0.2:scanner.univ.edu</p>
<p>To request that hosts <i>new.scanner.com</i> , <i>[::1]</i> , <i>192.168.0.2</i> and <i>scanner.univ.edu</i> are contacted in addition to the hosts listed above.</p>
<p>For this backend to function properly, it is also necessary to define the <b>sane-port</b> service in <i>/etc/services</i> using a line of the following form:</p>

<p>sane-port 6566/tcp # SANE network scanner daemon</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/net.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below).</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-net.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-net.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_NET_HOSTS</b></dt> 
<dd>A colon-separated list of host names or IP addresses to be contacted by this backend.</dd> 
<dt><b>SANE_NET_TIMEOUT</b></dt> 
<dd>Number of seconds to wait for a response from the <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) server for the initial connection request.</dd> 
<dt><b>SANE_DEBUG_NET</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. E.g., a value of 128 requests all debug output to be printed. Smaller levels reduce verbosity.</dd>
</dl> <h2>BUGS</h2>
<p>If <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8) has timed out, the net backend may loop with authorization requests.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/8-saned/">saned</a></b>(8), <b><a href="/docs/linux/man/5-sane-dll/">sane-dll</a></b>(5), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1)</p>
<p><i>http://www.penguin-breeder.org/?page=sane-net</i></p> <h2>AUTHOR</h2>
<p>David Mosberger and Andreas Beck</p>
