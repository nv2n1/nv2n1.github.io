---
title: "iwd.debug(7)"
name: "iwd-debug"
section: "7"
letter: "i"
url: "/docs/linux/man/7-iwd-debug/"
description: "iwd.debug – Debugging information for wireless daemon"
---

<p>iwd.debug – Debugging information for wireless daemon</p> <h2>SYNOPSIS</h2>
<pre><code>Debugging information for wireless daemon</code></pre><h2>DESCRIPTION</h2>
<p>Common methods of obtaining extra debugging information.</p> <h2>ENVIRONMENT</h2>
<p><i>$IWD_RTNL_DEBUG</i> set to <b>1</b> enables RTNL debugging.</p>
<p><i>$IWD_GENL_DEBUG</i> set to <b>1</b> enables printing Generic Netlink communication with the kernel.</p>
<p><i>$IWD_DHCP_DEBUG</i> set to <b>1</b> enables DHCP debugging.</p>
<p><i>$IWD_TLS_DEBUG</i> set to <b>1</b> enables TLS debugging.</p>
<p><i>$IWD_WSC_DEBUG_KEYS</i> set to <b>1</b> enables printing received WSC keys.</p>
<p>The granularity of the DHCP logging can also be tailored by setting <i>$IWD_DHCP_DEBUG</i> to the maximum verbosity level, &quot;debug&quot;, &quot;info&quot;, &quot;warn&quot;, or &quot;error&quot;.</p> <h2>SEE ALSO</h2>
<p>iwd(8), iwmon(1)</p> <h2>AUTHOR</h2>
<p>Marcel Holtmann &lt;marcel@holtmann.org&gt;, Denis Kenzior &lt;denkenz@gmail.com&gt;, Andrew Zaborowski &lt;andrew.zaborowski@intel.com&gt;, Tim Kourt &lt;tim.a.kourt@linux.intel.com&gt;, James Prestwood &lt;prestwoj@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>2013-2019 Intel Corporation</p>
