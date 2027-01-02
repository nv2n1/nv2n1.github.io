---
title: "cdist-type__apt_unattended_upgrades(7)"
name: "cdist-type__apt_unattended_upgrades"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cdist-type__apt_unattended_upgrades/"
description: "cdist-type__apt_unattended_upgrades – automatic installation of updates"
---

<p>cdist-type__apt_unattended_upgrades – automatic installation of updates</p> <h2>DESCRIPTION</h2>
<p>Install and configure unattended-upgrades package.</p>
<p>For more information see &lt;https://wiki.debian.org/UnattendedUpgrades&gt;.</p> <h2>OPTIONAL MULTIPLE PARAMETERS</h2> <dl> 
<dt><b>option</b></dt> 
<dd>Set options for unattended-upgrades. See examples. <p>Supported options with default values (as of 2020-01-17) are:</p> </dd>
</dl> <ul> <li>AutoFixInterruptedDpkg, default is &quot;true&quot;</li> <li>MinimalSteps, default is &quot;true&quot;</li> <li>InstallOnShutdown, default is &quot;false&quot;</li> <li>Mail, default is &quot;&quot; (empty)</li> <li>MailOnlyOnError, default is &quot;false&quot;</li> <li>Remove-Unused-Kernel-Packages, default is &quot;true&quot;</li> <li>Remove-New-Unused-Dependencies, default is &quot;true&quot;</li> <li>Remove-Unused-Dependencies, default is &quot;false&quot;</li> <li>Automatic-Reboot, default is &quot;false&quot;</li> <li>Automatic-Reboot-WithUsers, default is &quot;true&quot;</li> <li>Automatic-Reboot-Time, default is &quot;02:00&quot;</li> <li>SyslogEnable, default is &quot;false&quot;</li> <li>SyslogFacility, default is &quot;daemon&quot;</li> <li>OnlyOnACPower, default is &quot;true&quot;</li> <li>Skip-Updates-On-Metered-Connections, default is &quot;true&quot;</li> <li>Verbose, default is &quot;false&quot;</li> <li>Debug, default is &quot;false&quot;</li>
</ul>
<dl> 
<dt><b>blacklist</b></dt> 
<dd>Python regular expressions, matching packages to exclude from upgrading.</dd>
</dl><h2>EXAMPLES</h2> 
<pre>__apt_unattended_upgrades \
    --option Mail=root \
    --option MailOnlyOnError=true \
    --blacklist multipath-tools \
    --blacklist open-iscsi
</pre>
<h2>AUTHORS</h2>
<p>Ander Punnar &lt;ander-at-kvlt-dot-ee&gt;</p> <h2>COPYING</h2>
<p>Copyright (C) 2020 Ander Punnar. You can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p> <h2>Copyright</h2>
<p>ungleich GmbH 2021</p>
