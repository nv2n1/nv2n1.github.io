---
title: "iwd(8)"
name: "iwd"
section: "8"
letter: "i"
url: "/docs/linux/man/8-iwd/"
description: "iwd – Internet wireless daemon"
---

<p>iwd - Internet wireless daemon</p> <h2>SYNOPSIS</h2>
<pre><code>iwd [options ...]</code></pre><h2>DESCRIPTION</h2>
<p>Daemon for managing Wireless devices on Linux.</p>
<p>The iNet Wireless Daemon (iwd) project aims to provide a comprehensive Wi-Fi connectivity solution for Linux based devices. The core goal of the project is to optimize resource utilization: storage, runtime memory and link-time costs. This is accomplished by not depending on any external libraries and utilizes features provided by the Linux Kernel to the maximum extent possible. The result is a self-contained environment that only depends on the Linux Kernel and the runtime C library.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--version<i>,</i><b> -v</b></b></dt> 
<dd>Show version number and exit.</dd> 
<dt><b>--help<b>,</b><b> -h</b></b></dt> 
<dd>Show help message and exit.</dd>
</dl><h2>ENVIRONMENT</h2>
<p><i>$STATE_DIRECTORY</i> is used for network configuration files. See <i>iwd.network</i> for details.</p>
<p><i>$CONFIGURATION_DIRECTORY</i> is used for daemon configuration settings. Only the file <b>main.conf</b> is currently read from this directory. See <i>iwd.config</i> for details.</p>
<p>See <i>iwd.debug</i> for further environment variables for debugging.</p> <h2>SEE ALSO</h2>
<p>iwd.config(5), iwd.network(5), iwd.debug(7), iwctl(1), iwmon(1), hwsim(1), ead(8), <a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a>(5)</p>
<p>&lt;http://iwd.wiki.kernel.org&gt;</p> <h2>Author</h2>
<p>Marcel Holtmann &lt;marcel@holtmann.org&gt;, Denis Kenzior &lt;denkenz@gmail.com&gt;, Andrew Zaborowski &lt;andrew.zaborowski@intel.com&gt;, Tim Kourt &lt;tim.a.kourt@linux.intel.com&gt;, James Prestwood &lt;prestwoj@gmail.com&gt;</p> <h2>Copyright</h2>
<p>2013-2019 Intel Corporation</p>
