---
title: "radvd(8)"
name: "radvd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-radvd/"
description: "radvd – router advertisement daemon for IPv6"
---

<p>radvd – router advertisement daemon for IPv6</p> <h2>SYNOPSIS</h2>
<pre><code>radvd [ -hsvc ] [ -d debuglevel
    ] [ -C configfile ] [ -p pidfile
    ] [ -m logmethod ] [ -l logfile
    ] [ -n nodaemon ] [ -f facility
    ] [ -t chrootdir ] [ -u username
    ]</code></pre><h2>DESCRIPTION</h2>
<p><b>radvd</b> is the router advertisement daemon for IPv6. It listens to router solicitations and sends router advertisements as described in &quot;Neighbor Discovery for IP Version 6 (IPv6)&quot; (RFC 4861). With these advertisements hosts can automatically configure their addresses and some other parameters. It also defines &quot;Neighbor Discovery Optimization for IPv6 over Low-Power Wireless Personal Area Networks (6LoWPANs)&quot; (RFC6775). They also can choose a default router based on these advertisements.</p>
<p>The configuration file must not be writable by others, and if non-root operation is requested, not even by self/own group.</p>
 <h2>OPTIONS</h2>
<p>For every one character option there is also a long option, which is listed right next to the &quot;short&quot; option name:</p>

<dl> 
<dt><b>-v</b>,<b> --version</b></dt> 
<dd>Displays the version of <i>radvd</i> and then aborts.</dd> 
<dt><b>-h</b>,<b> --help</b></dt> 
<dd>Displays a short usage description and then aborts.</dd> 
<dt><b>-c</b>,<b> --configtest</b></dt> 
<dd>Test configuration and do startup tests and then exit.</dd> 
<dt><b>-n</b>,<b> --nodaemon</b></dt> 
<dd>Prevent the daemonizing.</dd> 
<dt><b>-d </b>debuglevel,<b> --debug </b>debuglevel</dt> 
<dd>With this option you turn on debugging information. The debugging level is an integer in the range from 1 to 5, from quiet to very verbose. A debugging level of 0 completely turns off debugging. If a debugging level greater than 0 is used, <i>radvd</i> doesn't background itself on start. The default debugging level is 0.</dd> 
<dt><b>-C </b>configfile,<b> --config </b>configfile</dt> 
<dd>Specifies an alternate config file. Normally the compiled in default <i>/etc/radvd.conf</i> is used.</dd> 
<dt><b>-p </b>pidfile,<b> --pidfile </b>pidfile</dt> 
<dd>Specifies an alternate pidfile. Normally the compiled in default <i>/run/radvd.pid</i> is used.</dd> 
<dt><b>-m </b>method,<b> --logmethod </b>method</dt> 
<dd>Specifies the logging method to use. Possibly values are:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>Completely disables any logging.</dd> 
<dt><b>logfile</b></dt> 
<dd>Logs to the logfile which is specified by the <i>-l</i> option. If no logfile is specified on the command line, then a compiled in default is used (see next option).</dd> 
<dt><b>stderr</b></dt> 
<dd>Logs to standard error.</dd> 
<dt><b>stderr_syslog</b></dt> 
<dd>Logs only the high messages (of at least LOG_ERR priority) to standard error, and everything to syslog (default method).</dd> 
<dt><b>syslog</b></dt> 
<dd>Logs to syslog.</dd>
</dl> <dl> 
<dt><b>-l </b>logfile,<b> --logfile </b>logfile</dt> 
<dd>Specifies the logfile to use when using the logging method <i>logfile</i>. The default logfile is <i>/var/log/radvd.log</i>.</dd> 
<dt><b>-f </b>facility,<b> --facility </b>facility</dt> 
<dd>Specifies the facility (as an integer) when using syslog logging. Default is LOG_DAEMON.</dd> 
<dt><b>-t </b>chrootdir,<b> --chrootdir </b>chrootdir</dt> 
<dd>If specified, switches to <i>chrootdir</i> before doing anything else. This directory and its subdirectories must have been populated first. For security reasons, <i>-u</i> must always be used when using <i>chrootdir</i>. <p>Note that on Linux <i>radvd</i> requires access to the <i>/proc</i> filesystem, so it is more challenging to set up the chroot environment.</p> </dd> 
<dt><b>-u </b>username,<b> --username </b>username</dt> 
<dd>If specified, drops root privileges and changes user ID to <i>username</i> and group ID to the primary group of <i>username</i>. This is recommended for security reasons. You might also need to use <i>-p</i> to point to a file in a <i>username</i> -writable directory (e.g. /var/run/radvd/radvd.pid).</dd>
</dl> <h2>FILES</h2>
<pre>/usr/sbin/radvd
/etc/radvd.conf
/run/radvd.pid
/var/log/radvd.log</pre> <h2>BUGS</h2>
<p>There certainly are some bugs. If you find them or have other suggestions please contact Reuben Hawkins &lt;reubenhwk@gmail.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-radvd-conf/">radvd.conf</a></b>(5), <b><a href="/docs/linux/man/8-radvdump/">radvdump</a></b>(8)</p> <h2>AUTHORS</h2>
<pre>Pedro Roque	&lt;roque@di.fc.ul.pt&gt;	- wrote first version for Linux
Lars Fenneberg	&lt;lf@elemental.net&gt;	- previous maintainer
Nathan Lutchansky	&lt;lutchann@litech.org&gt;	- previous maintainer
Pekka Savola   &lt;pekkas@netcore.fi&gt;     - previous maintainer
Craig Metz	&lt;cmetz@inner.net&gt;	- port to NRL's IPv6 code for BSD4.4
Marko Myllynen	&lt;myllynen@lut.fi&gt;	- RFC 2461 update, Mobile IPv6 support
Jim Paris	&lt;jim@jtan.com&gt;		- Privilege separation support
Reuben Hawkins  &lt;reubenhwk@gmail.com&gt;   - previous maintainer
Pierre Ossman   &lt;pierre@ossman.eu&gt;      - RFC6106 (DNSSL) support
Varka Bhadram 	&lt;varkabhadram@gmail.com&gt; - 6LoWPAN-ND (RFC6775) support
Robin H. Johnson	&lt;robbat2@gentoo.org&gt;	- current maintainer, RA splitting per RFC 6980 &amp; RFC4861#6.2.3
Radek Zajic	&lt;radek@zajic.v.pytli.cz&gt;	- NAT64 pref64 support (RFC8781)
Geert Stappers &lt;stappers@stappers.it&gt;   - contributor
</pre>
