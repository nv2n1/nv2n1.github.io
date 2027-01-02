---
title: "mfscopyeattr(1)"
name: "mfscopyeattr"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfscopyeattr/"
description: "mfseattr – MooseFS extra attributes management tools"
---

<p>mfseattr – <b>MooseFS</b> extra attributes management tools</p> <h2>SYNOPSIS</h2>
<p>mfsgeteattr [-?] [-r] [-n|-h|-H|-k|-m|-g] OBJECT...</p><p>mfsseteattr [-?] [-r] [-n|-h|-H|-k|-m|-g] -f ATTRNAME [-f ATTRNAME ...] OBJECT...</p><p>mfsdeleattr [-?] [-r] [-n|-h|-H|-k|-m|-g] -a | -f ATTRNAME [-f ATTRNAME ...] OBJECT...</p><p>mfscopyeattr [-?] [-r] [-n|-h|-H|-k|-m|-g] SOURCE_OBJECT OBJECT...</p><h2>DESCRIPTION</h2>
<p>These tools are used to get, set or delete some extra attributes (flags).</p>
<p><b>mfsgeteattr</b> displays extra attributes of specified object. If <b>-r</b> option is used, the tool will display statistics for all attributes usage across the whole directory tree specified by <i>OBJECT</i>.</p>
<p><b>mfsseteattr</b> sets attribute specified by <b>-f</b>. Option <b>-f</b> can be used more than once, so that several attributes can be set with one command. If <b>-r</b> option is used, specified attributes will be set recursively.</p>
<p><b>mfsdeleattr</b> deletes (clears) attribute specified by <b>-f</b>. Option <b>-f</b> can be used more than once, so that several attributes can be deleted with one command. Alternatively, <b>-a</b> option can be used to delete all existing extra attributes. If <b>-r</b> option is used, specified attributes will be deleted recursively.</p>
<p><b>mfscopyeattr</b> copies the current set of attributes of <i>SOURCE_OBJECT</i> to <i>OBJECT</i>. This is an exact copy, so any attributes that <i>OBJECT</i> has, but <i>SOURCE_OBJECT</i> doesn't, will be cleared. If <b>-r</b> option is used, attributes will be copied recursively.</p> <h2>OPTIONS</h2> <h3>ATTRIBUTES</h3>
<p><b>noowner</b> This flag means, that particular object belongs to current user (<i>uid</i> and <i>gid</i> are equal to <i>uid</i> and <i>gid</i> values of accessing process). Only root (<i>uid</i>=0) sees the real <i>uid</i> and <i>gid</i>.</p>
<p><b>noattrcache</b> This flag means, that standard file attributes such as uid, gid, mode, length and so on won't be stored in kernel cache.</p>
<p><b>noentrycache</b> This flag is similar to above. It prevents directory entries from being cached in kernel.</p>
<p><b>nodatacache</b> This flag means, that data should never be kept in kernel cache (similar to O_DIRECT open flag).</p>
<p><b>snapshot</b> This flag means that the object was created via a <b>mfsmakesnapshot</b> command</p>
<p><b>undeletable</b> This flag prevents unlinking (admin only; not inherited)</p>
<p><b>appendonly</b> Object with this flag can only be appended to, unlinking and other modifications are not allowed (admin only; not inherited)</p>
<p><b>immutable</b> This flag prevents any change to given object (admin only; not inherited)</p> <h3>GENERAL OPTIONS</h3>
<p>Most <b>MooseFS</b> tools use <b>-n</b>, <b>-h</b>, <b>-H</b>, <b>-k</b>, <b>-m</b> and <b>-g</b> options to select format of printed numbers. <b>-n</b> causes to print exact numbers, <b>-h</b> uses binary prefixes (Ki, Mi, Gi as 2^10, 2^20 etc.) while <b>-H</b> uses SI prefixes (k, M, G as 10^3, 10^6 etc.). <b>-k</b>, <b>-m</b> and <b>-g</b> show plain numbers respectivaly in kibis (binary kilo - 1024), mebis (binary mega - 1024^2) and gibis (binary giga - 1024^3). The same can be achieved by setting <b>MFSHRFORMAT</b> environment variable to: <b>0</b> (exact numbers), <b>1</b> or <b>h</b> (binary prefixes), <b>2</b> or <b>H</b> (SI prefixes), <b>3</b> or <b>h+</b> (exact numbers and binary prefixes), <b>4</b> or <b>H+</b> (exact numbers and SI prefixes). The default is to print just exact numbers.</p>
<p>Option <b>-?</b> displays short usage message.</p> <h2>NOTES</h2> <h3>INHERITANCE</h3>
<p>When a new object is created in MooseFS, extra attributes are inherited from the parent directory. A newly created object inherits always the current set of its parent's attributes. Changing a directory attribute does not affect its already created children. To change an attribute for a directory and all of its children use <b>-r</b> option.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstools</b>(1), <b>mfssnapshots</b>(1)</p>
