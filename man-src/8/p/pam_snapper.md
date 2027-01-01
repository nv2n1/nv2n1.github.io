---
title: "pam_snapper(8)"
name: "pam_snapper"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pam_snapper/"
description: "pam_snapper – PAM module which creates filesystem snapshots via \"snapper\""
---

<p>pam_snapper – PAM module which creates filesystem snapshots via &quot;snapper&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>pam_snapper.so [debug] [homeprefix=prefix] [ignoreservices=services] [ignoreusers=users] [rootasroot] [ignoreroot] [openonly] [closeonly] [cleanup=algorithm]</code></pre><h2>DESCRIPTION</h2>
<p>Create a snapshot at every login of a user, thus they always have a save starting point.</p>
<p>As many users do not logout for some time, it is a good idea to enable snapper's time based snapshots in addition.</p> <h2>OPTIONS</h2>
<p><b>debug</b></p>
<p>Switch on debugging in the module.</p>
<p><b>homeprefix=</b><b></b><i>prefix</i></p>
<p>Prefix for the name of the snapper configuration. The username will be appended to this prefix.</p><p>Default: &quot;home_&quot;</p> <p><b>ignoreservices=</b><b></b><i>comma separated list of services</i></p>
<p>Default: &quot;crond&quot;</p>
<p><b>ignoreusers=</b><b></b><i>comma separated list of users</i></p>
<p>Default: (none)</p>
<p><b>rootasroot</b></p>
<p>Perform a snapshot using the snapper configuration &quot;root&quot; if the user &quot;root&quot; logs in. In other words: the homeprefix is not used in this case. As the snapper configuration &quot;root&quot; is used for the system (the root filesystem), this means that with every login of the user &quot;root&quot; the complete &quot;/&quot; filesystem will be snapshotted. This can be useful to help administrators rolling back in case their activity / configuration changes have been accidentally wrong.</p><p>&quot;rootasroot&quot; and &quot;ignoreroot&quot; are mutually exclusive.</p> <p><b>ignoreroot</b></p>
<p>No snapshot is taken, if the user &quot;root&quot; opens/closes a session.</p><p>&quot;rootasroot&quot; and &quot;ignoreroot&quot; are mutually exclusive.</p> <p><b>openonly</b></p>
<p>Only create a single snapshot when opening the PAM session.</p><p>Default: create pre- and post-snapshots</p> <p><b>closeonly</b></p>
<p>Only create a single snapshot when closing the PAM session.</p><p>Default: create pre- and post-snapshots</p> <p><b>cleanup=</b><b></b><i>cleanup-algorithm</i></p>
<p>Set snapper cleanup algorithm.</p><p>Default: (none)</p> <h2>MODULE TYPES PROVIDED</h2>
<p>Only the module type &quot;session&quot; is provided.</p> <h2>RETURN VALUES</h2>
<p>PAM_SUCCESS</p>
<p>pam_snapper will always return PAM_SUCCESS, to not prevent users from login, in case a snapshot fails. This may change in the future.</p> <h2>EXAMPLES</h2> <h3>Basic usage</h3>
<p>1.Create a btrfs subvolume for the new user and a snapper configuration, e.g. using the tool /usr/lib/pam_snapper/pam_snapper_useradd.sh.</p>

<p>2.Add the following line to /etc/pam.d/common-session:</p> <pre>session    optional    pam_snapper.so
	  </pre>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-snapper/">snapper</a></b>(8), <b><a href="/docs/linux/man/5-pam-conf/">pam.conf</a></b>(5), <b><a href="/docs/linux/man/8-pam/">pam</a></b>(8), pam_snapper_homeconvert, pam_snapper_pamconfig, pam_snapper_useradd, pam_snapper_userdel</p> <h2>HOMEPAGE</h2>
<p><b>http://snapper.io/</b></p> <h2>AUTHORS</h2>
<p>pam-snapper was written by Matthias G. Eckermann &lt;mge@suse.com&gt; as part of SUSE Hackweek#9 in April 2013.</p>
<p>This module would not have been possible without the work of Arvin Schnell on the snapper project. pam-snapper inherits DBUS handling from &quot;snapper_dbus_cli.c&quot; by David Disseldorp.</p>
<p>The module builds on the Linux PAM stack and its documentation, written by Thorsten Kukuk.</p> <h2>LICENSE</h2>
<p>Copyright (c) 2013 SUSE</p>
<p>All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, contact SUSE.</p>
<p>To contact SUSE about this file by physical or electronic mail, you may find current contact information at www.suse.com.</p>
