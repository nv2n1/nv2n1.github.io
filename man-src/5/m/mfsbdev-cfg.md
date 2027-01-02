---
title: "mfsbdev.cfg(5)"
name: "mfsbdev-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mfsbdev-cfg/"
description: "mfsbdev.cfg – MooseFS block device daemon config file"
---

<p>mfsbdev.cfg – <b>MooseFS</b> block device daemon config file</p> <h2>DESCRIPTION</h2>
<p>This is the config file that can be read by the <b>mfbsdev</b> tool if the <b>-i</b> option was supplied along with the <b>start</b> command. The file contains definitions of block devices (one per line) that should be initialized when <b>mfsbdev</b> tool is started.</p>
<p>It is strongly recommended to not create this file from scratch. Instead, it's best to create all the necessary devices using <b>mfsbdev</b> command and its parameters, as described in <b>mfsbdev</b>(8) and then list them with the <b>mfsbdev list -i</b> command and use the output to create a config file. The following description is provided so it explains the content of the config file and allows to adjust it if necessary.</p> <h3>FORMAT</h3>
<p>Empty lines and lines that start with a semicolon (<b>;</b>) or hash (<b>#</b>) sign are ignored. Every other line should match the format:</p>
<p><i>path</i> [ <i>device</i>|<b>*</b> [ <i>linkname</i>|<b>*</b> [ <i>size</i>|<b>*</b> [ <i>bsize</i>|<b>*</b> [ <i>flags</i> ]]]]]</p>
<p><i>path</i> information is obligatory and should be a path to a file on MooseFS that will be used as the block device; the path should be relative to MooseFS root or path defined with <b>-S</b> option when starting <b>mfsbdev</b>, not your local file system root</p>
<p><i>device</i> information is optional, if supplied should point to a network block device path (eg. /dev/nbd1); if not present or <b>*</b> is supplied, first available block device will be used</p>
<p><i>linkname</i> information is optional, if supplied should indicate the name of symbolic link created in '/dev/mfs', pointing at the network block device created by the map command; if not present or <b>*</b> is supplied, default link name will be used</p>
<p><i>size</i> information is optional, if supplied indicates block device size; if not present or <b>*</b> is supplied, the size of the file indicated by the first parameter is used</p>
<p><i>bsize</i> information is optional, if supplied indicates block size; if not present or <b>*</b> is supplied, 4096 bytes block is used</p>
<p><i>flags</i> information is optional, can contain the following flags (separated by comma if more than one is listed) <b>ro</b> - read only device, <b>rw</b> read/write device, <b>lock</b> - device requires an appropriate type of lock (shared for <b>ro</b>, exclusive for <b>rw</b>), <b>nolock</b> - device does not require a lock (will try to obtain it, but will ignore failure); if nothing is supplied, the default of <b>rw</b>, <b>lock</b> is assumed; if two conflicting flags are supplied (i.e. <b>ro</b> and <b>rw</b> or <b>lock</b> and <b>nolock</b>) the last one wins</p> <h2>EXAMPLES</h2>
<p>Create read/write devices with default block device path, default linkname, using file size as device size, with default block size:</p>
<p><b>my_devices/device1</b></p>
<p><b>my_devices/device2 * * * * rw</b></p>
<p>Create read only devices with specific parameters:</p>
<p><b>my_devices/device1 /dev/nbd3 mfsdevice1 67108864 1024 ro</b></p>
<p><b>my_devices/device2 /dev/nbd7 mfsdevice2 64MiB 1024 ro,nolock</b></p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfsbdev</b>(8)</p>
