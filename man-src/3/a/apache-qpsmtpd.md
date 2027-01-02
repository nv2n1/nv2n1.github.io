---
title: "Apache::Qpsmtpd(3)"
name: "apache-qpsmtpd"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache-qpsmtpd/"
description: "Apache::Qpsmtpd – a mod_perl-2 connection handler for qpsmtpd"
---

<p>Apache::Qpsmtpd – a mod_perl-2 connection handler for qpsmtpd</p> <h2>SYNOPSIS</h2>
<pre><code>  Listen 0.0.0.0:25 smtp
  AcceptFilter smtp none
  ## "smtp" and the AcceptFilter are required for Linux, FreeBSD 
  ## with apache &gt;= 2.1.5, for others it doesn't hurt. See also
  ## http://httpd.apache.org/docs/2.2/mod/core.html#acceptfilter
  ## and http://httpd.apache.org/docs/2.2/mod/mpm_common.html#listen
  LoadModule perl_module modules/mod_perl.so
  &lt;Perl&gt;
  use lib qw( /path/to/qpsmtpd/lib );
  use Apache::Qpsmtpd;
  $ENV{QPSMTPD_CONFIG} = "/path/to/qpsmtpd/config";
  &lt;/Perl&gt;
  &lt;VirtualHost _default_:25&gt;
  PerlModule Apache::Qpsmtpd
  PerlProcessConnectionHandler Apache::Qpsmtpd
  # can specify this in config/plugin_dirs if you wish:
  PerlSetVar qpsmtpd.plugin_dirs /path/to/qpsmtpd/plugins
  PerlSetVar qpsmtpd.loglevel 4
  &lt;/VirtualHost&gt;</code></pre><p>Using multiple instances of Qpsmtpd on the same server is also possible by setting:</p><pre><code>  $ENV{QPSMTPD_CONFIG} = "USE-VIRTUAL-DOMAINS";</code></pre><p>Then in the VirtualHost of each config define the configuration directory:</p><pre><code>  PerlSetVar qpsmtpd.config_dir /path/to/qpsmtpd/config</code></pre><p>Several different configurations can be running on the same server.</p><h2>DESCRIPTION</h2>
<p>This module implements a mod_perl/apache 2.0 connection handler that turns Apache into an SMTP server using Qpsmtpd.</p>
<p>It also allows you to set single-valued config options (such as <i>loglevel</i>, as seen above) using &quot;PerlSetVar&quot; in <i>httpd.conf</i>.</p>
<p>This module should be considered beta software as it is not yet widely tested. However it is currently the fastest way to run Qpsmtpd, so if performance is important to you then consider this module.</p> <h2>BUGS</h2>
<p>Probably a few. Make sure you test your plugins carefully.</p>
<p>The Apache scoreboard (/server-status/) mostly works and shows connections, but could do with some enhancements specific to SMTP.</p> <h2>AUTHOR</h2>
<p>Matt Sergeant, &lt;matt@sergeant.org&gt;</p>
<p>Some credit goes to &lt;mock@obscurity.org&gt; for Apache::SMTP which gave me the inspiration to do this. &lt;peter@boku.net&gt; added the virtual host support.</p>
