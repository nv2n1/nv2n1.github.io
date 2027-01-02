---
title: "mfsxchgsclass(1)"
name: "mfsxchgsclass"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfsxchgsclass/"
description: "mfssclass – MooseFS storage classes management tools"
---

<p>mfssclass – <b>MooseFS</b> storage classes management tools</p> <h2>SYNOPSIS</h2>
<p>mfsgetsclass [-?] [-r] [-n|-h|-H|-k|-m|-g] OBJECT...</p><p>mfssetsclass [-?] [-r] [-n|-h|-H|-k|-m|-g] SCLASS_NAME OBJECT...</p><p>mfscopysclass [-?] [-r] [-n|-h|-H|-k|-m|-g] SOURCE_OBJECT OBJECT...</p><p>mfsxchgsclass [-?] [-r] [-n|-h|-H|-k|-m|-g] SRC_SCLASS_NAME DST_SCLASS_NAME OBJECT...</p><h2>DESCRIPTION</h2>
<p>These tools operate on a filesystem object's (file, special file, or directory) <i>storage class</i> name. This is an extended version of the older MooseFS's goal mechanism. There are several predefined storage classes in each fresh installation of MooseFS (see NOTES). Other classes can be created/modified/deleted etc., by an administrator using the <b>mfsscadmin</b> tool.</p>
<p><b>mfsgetsclass</b> prints current <i>storage class</i> of given object(s). <b>-r</b> option enables recursive mode: for directories, it shows the number of objects in each <i>storage class</i> containded in the whole subtree of this directory. for files there is no difference.</p>
<p><b>mfssetsclass</b> changes the current <i>storage class</i> of given object(s). <b>-r</b> option enables recursive mode.</p>
<p><b>mfscopysclass</b> copies <i>storage class</i> from one object to given object(s).</p>
<p><b>mfsxchgsclass</b> sets <i>storage class</i> of given objects(s) to <i>DST_SCLASS_NAME</i>, but only when current <i>storage class</i> is set to <i>SRC_SCLASS_NAME</i>.</p> <h2>OPTIONS</h2>
<p>Most <b>MooseFS</b> tools use <b>-n</b>, <b>-h</b>, <b>-H</b>, <b>-k</b>, <b>-m</b> and <b>-g</b> options to select format of printed numbers. <b>-n</b> causes to print exact numbers, <b>-h</b> uses binary prefixes (Ki, Mi, Gi as 2^10, 2^20 etc.) while <b>-H</b> uses SI prefixes (k, M, G as 10^3, 10^6 etc.). <b>-k</b>, <b>-m</b> and <b>-g</b> show plain numbers respectivaly in kibis (binary kilo - 1024), mebis (binary mega - 1024^2) and gibis (binary giga - 1024^3). The same can be achieved by setting <b>MFSHRFORMAT</b> environment variable to: <b>0</b> (exact numbers), <b>1</b> or <b>h</b> (binary prefixes), <b>2</b> or <b>H</b> (SI prefixes), <b>3</b> or <b>h+</b> (exact numbers and binary prefixes), <b>4</b> or <b>H+</b> (exact numbers and SI prefixes). The default is to print just exact numbers.</p>
<p>Option <b>-?</b> displays a short usage message.</p> <h2>NOTES</h2> <h3>INHERITANCE</h3>
<p>When a new object is created in MooseFS, the storage class is inherited from the parent directory. A newly created object inherits always the current value of its parent's storage class. Changing a directory's storage class does not affect its already created children. To change the storage class for a directory and all of its children, use the <b>-r</b> option.</p> <h3>PREDEFINED STORAGE CLASSES</h3>
<p>A new MooseFS instance will have the following classes predefined:</p>
<p>2CP - only KEEP state defined, keep 2 copies on any labels (default class for / directory)</p>
<p>3CP - only KEEP state defined, keep 3 copies on any labels</p>
<p>EC4+1 - in KEEP state, keep 2 copies on any labels, in ARCHIVE state, keep chunks in EC4+1 format on any labels, archive delay is 1 day and is calculated using file's ctime, files smaller than 512kiB will not be converted to EC format</p>
<p>EC4+2 - (pro only) in KEEP state, keep 3 copies on any labels, in ARCHIVE state, keep chunks in EC4+2 format on any labels, archive delay is 1 day and is calculated using file's ctime, files smaller than 512kiB will not be converted to EC format</p>
<p>EC8+1 - in KEEP state, keep 2 copies on any labels, in ARCHIVE state, keep chunks in EC8+1 format on any labels, archive delay is 1 day and is calculated using file's ctime, files smaller than 512kiB will not be converted to EC format</p>
<p>EC8+2 - (pro only) in KEEP state, keep 3 copies on any labels, in ARCHIVE state, keep chunks in EC8+2 format on any labels, archive delay is 1 day and is calculated using file's ctime, files smaller than 512kiB will not be converted to EC format</p>
<p>Up to version 4.56.0 of MooseFS the predefined classes were different. The following information pertains to old MooseFS behaviour. In newer versions of MooseFS the classes mentioned below might exist as a result of an upgrade, but will behave exactly like any user-defined classes. This information is left here purely for informative reasons and will be removed from this manual page at some point:</p>
<p>(Behaviour up to version 4.56.0) &quot;For compatibility reasons, every fresh or freshly upgraded instance of MooseFS has 9 predefined storage classes. Their names are single digits, from <b>1</b> to <b>9</b>, and their definitions are <b>*</b> to <b>9*</b>. They are equivalents of simple numeric goals from previous versions of the system. In case of an upgrade, all files that had goal <i>N</i> before upgrade, will now have <i>N</i> storage class. These classes can be modified only when option <b>-f</b> is specified. It is advised to create new storage classes in an upgraded system and migrate files with <b>mfsxchgsclass</b> tool, rather than modify the predefined classes. The predefined classes CANNOT be deleted.&quot;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstools</b>(1), <b>mfsscadmin</b>(1)</p>
