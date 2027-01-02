---
title: "gb-backup-generator(1)"
name: "gb-backup-generator"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gb-backup-generator/"
description: "gb-backup-generator – Program to generate backups or archives using configured generator units according to given schedule."
---

<p>gb-backup-generator – Program to generate backups or archives using configured generator units according to given schedule.</p> <h2>SYNOPSIS</h2>
<pre><code>gb-backup-generator --ConfigDir dir</code></pre><h2>DESCRIPTION</h2>
<p>This is the manual page for the <b>gb-backup-generator</b> command. For more details see documentation at /usr/share/doc/guerillabackup. The generator is responsible to keep track over all scheduled backup tasks (units), to invoke them and write the created backup data stream to the data sink, usually the file system. The generator supports generation of encrypted backups, management of information about the backed-up element, adds hashes to support detection of missing and manipulated backups. With that functions, confidentiality and integrity can be protected, also providing non-repudiation features.</p> <h2>OPTIONS</h2>
<p><b>--ConfigDir </b><b></b><i>dir</i></p>
<p>This optional parameter specifies an alternative configuration loading directory instead of /etc/guerillabackup. The directory has to contain the main configuration file (config), the units subdirectory.</p> <h2>FILES</h2>
<p>/etc/guerillabackup/config</p>
<p>The main configuration file for all guerillabackup tools. Use /etc/guerillabackup/config.template to create it. The template also contains the documentation for each available parameter.</p>
<p>/etc/guerillabackup/units/[name]</p>
<p>The units directory contains the enabled backup data generation units. To enable a unit, a symbolic link to the unit definition file has to be created. The name of the symbolic link has to consist only of letters and numbers. For example, to enable LogfileBackupUnit for log-file archiving, one could use &quot;ln -s -- /usr/lib/guerillabackup/lib/guerillabackup/LogfileBackupUnit.py LogfileBackupUnit&quot;.</p><p>For units with an associated configuration file named &quot;[unitname].config&quot;, configuration parameters from the main configuration file can be overridden within the unit-specific configuration. For all standard units, /etc/guerillabackup/units contains templates for unit configuration files.</p>
<p>It is also possible to link a the same unit definition file more than once using different symbolic link names. Usually this only makes sense when each of those units has a different unit configuration file.</p> <p>/etc/systemd/system/guerillabackup-generator.service</p>
<p>On systemd installations, this is the systemd configuration for automatic startup of the gb-backup-generator service. Usually it is not enabled by default. To enable use &quot;systemctl enable guerillabackup-generator.service&quot;.</p> <h2>BUGS</h2>
<p>For guerillabackup setups installed from packages, e.g. .deb or .rpm files usually installed via package management software, e.g. apt-get, aptitude, rpm, yast, please report bugs to the package maintainer.</p>
<p>For setups from unpackaged software trunk, please report at <b>https://github.com/halfdog/guerillabackup/issues</b>.</p> <h2>SEE ALSO</h2>
<p><b>gb-transfer-service</b>(1)</p> <h2>AUTHOR</h2>
<p><b>halfdog </b> &lt;me@halfdog.net&gt;</p>
<p>Wrote this manual page.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016-2023 halfdog <br/>
</p>
<p>This manual page was written for guerillabackup system on Linux systems, e.g. Debian.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the Lesser GNU General Public License, Version 3.</p>
<p>On Debian systems, the complete text of the Lesser GNU General Public License can be found in /usr/share/common-licenses/LGPL-3.</p>
