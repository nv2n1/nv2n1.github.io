---
title: "dh_cme_upgrade(1)"
name: "dh_cme_upgrade"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_cme_upgrade/"
description: "dh_cme_upgrade – add cme based configuration merge"
---

<p>dh_cme_upgrade – add cme based configuration merge</p> <h2>VERSION</h2>
<p>version 1.049</p> <h2>SYNOPSIS</h2>
<pre><code> dh_cme_upgrade [ debhelper options ] [ -p pkg ]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_cme_upgrade is experimental</b></p>
<p>dh_cme_upgrade is a debhelper that will modify the package script to merge configuration on package upgrade. This merge is based on cme from Config::Model and will merge user's customisations with maintainer's configuration updates. This provides another way to preserve users modifications during upgrades.</p>
<p>Configuration information used by cme for upgrade are specified in a configuration file (see below)</p>
<p>Configuration information is specified in a configuration model. It must be provided by another package like &quot;libconfig-model-lcdproc-perl&quot;</p> <h2>REQUIREMENTS</h2>
<p>For this program to work, package maintainer must make sure that:</p>
<ul> <li>&quot;*.postinst&quot;, &quot;*.postrm&quot; and &quot;*.config&quot; have a &quot;#DEBHELPER#&quot; line (if these files exist)</li> <li>&quot;control&quot; file has a dependency on &quot;${misc:Depends}&quot;</li> <li>Configuration files upgraded by &quot;cme&quot; must not be conffiles. Any default configuration file provided by upstream must not be installed directly in &quot;/etc&quot;. They should be installed in &quot;/usr/share/doc/&quot; for reference. &quot;cme&quot; will create a default configuration file during package installation.</li>
</ul> <h2>OPTIONS</h2>
<p>This program accepts all debhelper options, including the &quot;-p&quot; option to specify which package(s) to act on.</p> <h2>Usage</h2>
<p>&quot;dh_cme_upgrade&quot; is designed be called in the rules file via the dh command:</p>

<pre> %:
   dh --with cme_upgrade
</pre>
<p>No options can be passed to &quot;dh_cme_upgrade&quot;. Its configuration must be specified in &quot;debian/*.config_model&quot; file. This file contains several lines, each in the form of &quot;key: value&quot;.</p>
<p>Here are the possible keys:</p>
<dl> 
<dt>cme-app-name</dt> 
<dd>Specifies the application or model name (à la &quot;Config::Model&quot;) that will be used to perform the upgrade. (mandatory)</dd> 
<dt>cme-model-package</dt> 
<dd>Specifies the debian package that provide the model specified by &quot;cme-app-name&quot;. (mandatory)</dd> 
<dt>cme-model-version</dt> 
<dd>Specifies the minimal version of the package that provides the model. (optional)</dd> 
<dt>cme-command</dt> 
<dd>Specify the command passed to cme. Defaults to &quot;migrate&quot;. Another useful value is &quot;fix&quot; which will migrate and fix the configuration file.</dd> 
<dt>cme-options</dt> 
<dd>Specify a list of options or command that will be passed verbatim to cme during upgrade. (optional)</dd> 
<dt>cme-purge</dt> 
<dd>Specify the configuration files or directory to be removed when purging the package. E.g &quot;/etc/LCDd.conf*&quot; or &quot;/etc/java/&quot;. Several files or directory can be purged by using a shell glob. If this option is empty, configuration files handled by cme will be left as-is after a purge.</dd> 
<dt>cme-conf-target</dt> 
<dd>Specifies where the target configuration files is expected. Defaults to &quot;/etc&quot;. This parameter is used to create a message to inform user who don't want automatic upgrade where to find the original configuration file (in &quot;/usr/share/doc/package_name&quot;) and where to copy it (in &quot;/cme-conf-target&quot;).</dd>
</dl>
<p>Alternatively, since cme/1.030-1 you can just build depend on <b>dh-sequence-cme-upgrade</b> and omit the &quot;--with cme_upgrade&quot; part.</p> <h2>Examples</h2>
<p>Here's a possible configuration for openssh server:</p>

<pre> $ cat debian/openssh-server.config-model
 cme-app-name: sshd
 cme-model-package: lib-config-model-openssh-perl
 cme-model-version: 1.206
</pre>
<p>For lcdproc:</p>

<pre> $ cat debian/lcdproc.config-model
 cme-app-name: lcdproc
 cme-package: libconfig-model-lcdproc-perl
 cme-model-version: 2.040
 # required to upgrade LCDd.conf from upstream configuration
 cme-options: -force
 cme-purge: /etc/LCDd.conf*
</pre>
<p>For Popcon:</p>

<pre> $ cat debian/popcon.config-model
 cme-app-name: popcon
 cme-model-package: libconfig-model-perl
</pre> <h2>debian files setup</h2>
<p>&quot;dh_cme_upgrade&quot; will work only if:</p>
<ul> <li>&quot;control&quot; file contains a &quot;${misc:Depends}&quot; variable in &quot;Depends&quot; line</li> <li>If present, &quot;postinst&quot; script contains a &quot;#DEBHELPER#&quot; line to insert generated postinst snippet</li>
</ul> <h2>ENVIRONMENT</h2>
<p>This program will <b>exit</b>(0) if &quot;DH_NO_ACT&quot; is set or if &quot;DEB_BUILD_OPTIONS&quot; contains &quot;noconfigmodel&quot;.</p> <h2>SEE ALSO</h2>
<p>debhelper</p>
<p>This program is an addendum to debhelper (part of libconfig-model-perl).</p> <h2>AUTHOR</h2>
<p>Dominique Dumont &lt;dod@debian.org&gt;</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014-2022 by Dominique Dumont &lt;ddumont@cpan.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
