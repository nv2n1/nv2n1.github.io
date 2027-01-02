---
title: "arno-iptables-firewall(8)"
name: "arno-iptables-firewall"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arno-iptables-firewall/"
description: "arno-iptables-firewall – Single- & multi-homed firewall script with DSL/ADSL support."
---

<p>arno-iptables-firewall – Single- &amp; multi-homed firewall script with DSL/ADSL support.</p> <h2>SYNOPSIS</h2>
<pre><code>arno-iptables-firewall start | restart | force-reload | stop | stop-block | status | status-plugins | check-conf</code></pre><h2>DESCRIPTION</h2>
<p><b>arno-iptables-firewall</b> is an iptables configuration script with support for both IPv4 &amp; IPv6. In general, it should not be called directly, but rather should be invoked via <i>/etc/init.d/arno-iptables-firewall</i> or <i>systemctl COMMAND arno-iptables-firewall.service</i>, depending on the init system in use. While it is extremely easy to set up a basic firewall one can nevertheless configure it to meet quite complex requirements.</p>
<p>All available options are explained in the extensively documented configuration file.</p>
<p>As a bare minimum the external interface of the system needs to be set up properly in the firewalls configuration (EXT_IF). The default behavior of the firewall is to deny all incoming connections.</p>
<p>Instead of editing the main configuration file, it is recommended to put configuration snippets into .conf files to be placed in the configuration directory. These are sourced after the main configuration file has been read and can be used to override previous (default) configurations.</p>
<p>For additional requirements not covered by the configuration file and not coverable by configuration snippets custom iptables rules can be placed in a custom rules file. This file is automatically parsed by the service script.</p>
<p>Logs are written to a dedicated log file if <b>rsyslogd</b> is in use. The <b>arno-fwfilter</b> script can be used to make the firewall logs more readable for humans (see manpage).</p>
<p>Several plugins implementing advanced features come with the firewall script. Each of them brings its own configuration file to be found in the plugins configuration directory.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/arno-iptables-firewall/firewall.conf</i></dt> 
<dd>main configuration file</dd> 
<dt><i>/etc/arno-iptables-firewall/conf.d/</i></dt> 
<dd>firewall configuration directory</dd> 
<dt><i>/etc/arno-iptables-firewall/plugins/</i></dt> 
<dd>plugins configuration directory</dd> 
<dt><i>/etc/arno-iptables-firewall/custom-rules</i></dt> 
<dd>custom iptables rules file</dd> 
<dt><i>/etc/arno-iptables-firewall/blocked-hosts</i></dt> 
<dd>host blacklist. This file does not pre-exist and its use is disabled in the main configuration file by default.</dd> 
<dt><i>/var/log/arno-iptables-firewall</i></dt> 
<dd>log file maintained by rsyslogd</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)<b>,</b> <b>arno-fwfilter</b>(1)<b>,</b> <i>/usr/share/doc/arno-iptables-firewall/README.gz,</i> <i>https://github.com/arno-iptables-firewall/aif</i></p> <h2>AUTHORS</h2>
<p>arno-iptables-firewall was written by Arno van Amersfoort &lt;arnova@rocky.eld.leidenuniv.nl&gt; and Lonnie Abelbeck &lt;lonnie@abelbeck.com&gt;.</p>
<p>This manual page was initially written by Michael Hanke &lt;michael.hanke@gmail.com&gt; and has been reworked by Sven Geuer &lt;debmaint@g-e-u-e-r.de&gt;, for the Debian project (but may be used by others).</p>
