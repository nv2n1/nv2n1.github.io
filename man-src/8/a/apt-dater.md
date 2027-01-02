---
title: "apt-dater(8)"
name: "apt-dater"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-dater/"
description: "apt-dater – terminal-based remote package update manager"
---

<p>apt-dater – terminal-based remote package update manager</p> <h2>SYNOPSIS</h2>
<pre><code>apt-dater [[-(c config|v|[n]r)]]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>apt-dater</b> command.</p>
<p><b>apt-dater</b> is a program to manage package updates on a large number of remote hosts using SSH.</p> <h2>OPTIONS</h2>
<p><b>apt-dater</b> accepts the following command parameters:</p>
<p><b>-c </b><b></b><i>config</i></p>
<p>Use alternative config file. Default is <i>$XDG_CONFIG_HOME/apt-dater/apt-dater.xml</i>.</p>
<p><b>-v</b></p>
<p>Show apt-dater version and copyright statement.</p>
<p><b>-r</b></p>
<p>Refresh hosts and create XML report on stdout. apt-dater must be compiled with XMLREPORT feature.</p>
<p><b>-n</b></p>
<p>Prevent hosts to be refreshed before create XML report (useful for cronjobs which do not have access to SSH key(s)).</p> <h2>ENVIRONMENT</h2>
<p><b>MAINTAINER</b></p>
<p>The maintainer's name (i.e. used by <b>debtrack</b>). If not set, the GECOS entry for the current user will be used. This environment variable could be forwarded to remote hosts with the <a href="/docs/linux/man/1-ssh/">ssh</a>(1) SendEnv+AcceptEnv options.</p> <h2>FILES</h2>
<p><i>~/.config/apt-dater/apt-dater.xml</i></p>
<p>The configuration file of apt-dater</p>
<p><i>~/.config/apt-dater/hosts.xml</i></p>
<p>Contains all hosts you would like to manage</p> <h2>SEE ALSO</h2>
<p>apt-dater.xml(5), apt-get(1), debtrack, <a href="/docs/linux/man/1-ssh/">ssh</a>(1), <b>XDG Base Directory Specification</b>[1].</p> <h2>AUTHORS</h2>
<p><b>Thomas Liske</b> &lt;liske@ibh.de&gt;</p>
<p>maintainer</p>
<p><b>Andre Ellguth</b></p>
<p>ex-maintainer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2014 IBH IT-Service GmbH [<b>https://www.ibh.de/</b>]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>XDG Base Directory Specification</dd>
</dl>
<p>http://www.freedesktop.org/Standards/basedir-spec</p>
