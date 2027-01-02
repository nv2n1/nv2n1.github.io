---
title: "mfsmount.cfg(5)"
name: "mfsmount-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mfsmount-cfg/"
description: "mfsmount.cfg – MooseFS mount daemon config file"
---

<p>mfsmount.cfg – <b>MooseFS</b> mount daemon config file</p> <h2>DESCRIPTION</h2>
<p>This is the config file that will be read by the <b>mfsmount</b> daemon when it starts. It can be used to specify defaults for mfsmount.</p> <h3>FORMAT</h3>
<p>Empty lines and lines that start hash (<b>#</b>) sign are ignored. Every other line should be one of the following:</p>
<p>one mount option</p>
<p>several mount options, separated by commas</p>
<p>default mountpoint, which must begin with a slash (&quot;/&quot;) sign and be a fully qualified path</p>
<p>For list of all available options, see <b>mfsmount</b>(8)</p> <h2>EXAMPLES</h2>
<p>Example config, which sets the nosuid and nodev parameters, specifies master host, master connection password and the mount point:</p>
<p>nosuid,nodev <br/> mfsmaster=mfsmaster <br/> mfspassword=secret <br/> /mnt/mfs</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8)</p>
