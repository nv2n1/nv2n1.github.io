---
title: "mfstools(1)"
name: "mfstools"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfstools/"
description: "mfstools – perform MooseFS-specific operations"
---

<p>mfstools – perform <b>MooseFS</b>-specific operations</p> <h3>TRASH RETENTION MANAGEMENT TOOLS</h3>
<p><b>mfsgettrashretention</b>, <b>mfssettrashretention</b>, <b>mfscopytrashretention</b></p> <h3>EXTRA ATTRIBUTES MANAGEMENT TOOLS</h3>
<p><b>mfsgeteattr</b>, <b>mfsseteattr</b>, <b>mfsdeleattr</b>, <b>mfscopyeattr</b></p> <h3>ARCHIVE BIT MANIPULATION TOOLS</h3>
<p><b>mfschkarchive</b>, <b>mfssetarchive</b>, <b>mfsclrarchive</b></p> <h3>DIAGNOSTIC TOOLS</h3>
<p><b>mfscheckfile</b>, <b>mfsfileinfo</b>, <b>mfsdirinfo</b>, <b>mfsfilepaths</b>, <b>mfsfilerepair</b></p> <h3>QUOTA MANAGEMENT TOOLS</h3>
<p><b>mfsgetquota</b>, <b>mfssetquota</b>, <b>mfsdelquota</b>, <b>mfscopyquota</b></p> <h3>SNAPSHOT TOOLS</h3>
<p><b>mfsappendchunks</b>, <b>mfsmakesnapshot</b>, <b>mfsrmsnapshot</b></p> <h3>STORAGE CLASSES MANAGEMENT TOOLS</h3>
<p><b>mfsgetsclass</b>, <b>mfssetsclass</b>, <b>mfscopysclass</b>, <b>mfsxchgsclass</b></p> <h3>ACL MANAGEMENT TOOLS</h3>
<p><b>mfsgetfacl</b>, <b>mfssetfacl</b></p> <h3>STORAGE CLASSES ADMINISTRATION TOOLS</h3>
<p><b>mfscreatesclass</b>, <b>mfsmodifysclass</b>, <b>mfsdeletesclass</b>, <b>mfsclonesclass</b>, <b>mfsrenamesclass</b>, <b>mfslistsclass</b>, <b>mfsimportsclass</b></p> <h3>PATTERNS ADMINISTRATION TOOLS</h3>
<p><b>mfscreatepattern</b>, <b>mfsdeletepattern</b>, <b>mfslistpattern</b></p> <h2>NOTES</h2> <h3>GENERAL OPTIONS</h3>
<p>Most of <b>mfstools</b> use <b>-n</b>, <b>-h</b>, <b>-H</b>, <b>-k</b>, <b>-m</b> and <b>-g</b> options to select format of printed numbers. <b>-n</b> causes to print exact numbers, <b>-h</b> uses binary prefixes (Ki, Mi, Gi as 2^10, 2^20 etc.) while <b>-H</b> uses SI prefixes (k, M, G as 10^3, 10^6 etc.). <b>-k</b>, <b>-m</b> and <b>-g</b> show plain numbers respectivaly in kibis (binary kilo - 1024), mebis (binary mega - 1024^2) and gibis (binary giga - 1024^3). The same can be achieved by setting <b>MFSHRFORMAT</b> environment variable to: <b>0</b> (exact numbers), <b>1</b> or <b>h</b> (binary prefixes), <b>2</b> or <b>H</b> (SI prefixes), <b>3</b> or <b>h+</b> (exact numbers and binary prefixes), <b>4</b> or <b>H+</b> (exact numbers and SI prefixes). The default is to print just exact numbers.</p> <h3>INHERITANCE</h3>
<p>When new object is created in MooseFS, attributes such as storage class, trash retention and extra attributes are inherited from parent directory. So if you set i.e. &quot;noowner&quot; attribute and storage class to &quot;important&quot; in a directory then every new object created in this directory will have storage class set to &quot;important&quot; and &quot;noowner&quot; flag set. A newly created object inherits always the current set of its parent's attributes. Changing a directory attribute does not affect its already created children. To change an attribute for a directory and all of its children use <b>-r</b> option.</p> <h3>PATTERNS</h3>
<p>Since version 4.2.0 above attributes (storage class, trash retention and extra attributes) can be overridden by defining specific name patterns.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfstrashretention</b>(1), <b>mfseattr</b>(1), <b>mfsarchive</b>(1), <b>mfsdiagtools</b>(1), <b>mfsquota</b>(1), <b>mfssnapshots</b>(1), <b>mfssclass</b>(1), <b>mfsfacl</b>(1), <b>mfsscadmin</b>(1), <b>mfspatadmin</b>(1), <b>mfsmount</b>(8)</p>
