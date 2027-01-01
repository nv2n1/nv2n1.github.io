---
title: "virt-v2v-hacking(1)"
name: "virt-v2v-hacking"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-hacking/"
description: "virt-v2v-hacking –"
---

<p>virt-v2v-hacking –</p> <h2>DESCRIPTION</h2>
<p>First a little history. Virt-v2v has been through at least two complete rewrites, so this is probably about the third version (but we don't intend to rewrite it again). The previous version was written in Perl and can be found here: https://git.fedorahosted.org/git/virt-v2v.git</p>
<p>The current version started out as almost a line-for-line rewrite of the Perl code in OCaml + C, and it still has a fairly similar structure. Therefore if there are details of this code that you don't understand (especially in the details of guest conversion), checking the Perl code may help.</p>
<p>The files to start with when reading this code are:</p>
<ul> <li><i>types.mli</i></li> <li><i>v2v.ml</i></li>
</ul>
<p><i>types.mli</i> defines all the structures used and passed around when communicating between different bits of the program. <i>v2v.ml</i> controls how the program runs in stages.</p>
<p>After studying those files, you may want to branch out into the input modules (<i>input_*</i>), the output modules (<i>output_*</i>) or the conversion modules (<i>convert_*</i>). The input and output modules define <i>-i</i> and <i>-o</i> options (see the manual). The conversion modules define what guest types we can handle and the detailed steps involved in converting them.</p>
<p>Every other file in this directory is a support module / library of some sort. Some code is written in C, especially where we want to use an external C library such as libxml2.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
