---
title: "virt-v2v-open(1)"
name: "virt-v2v-open"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-open/"
description: "virt-v2v-open – Open the virt-v2v input and run a program on it"
---

<p>virt-v2v-open – Open the virt-v2v input and run a program on it</p> <h2>SYNOPSIS</h2>
<pre><code> virt-v2v-open [-i* options] guest --run 'program [--options] @@'
 virt-v2v-open -i disk guest.img --run 'virt-inspector --format=raw @@'
 virt-v2v-open -i disk guest.img --run 'guestfish --ro --format=raw @@ -i'</code></pre><h2>DESCRIPTION</h2>
<p>Virt-v2v-open is a companion tool for <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) and <b>virt-v2v-inspector</b>(1) which can be used before conversion to open the input side of virt-v2v and run a program.</p>
<p>Some uses for this include running <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1) directly on the source guest to find source operating systems (to use with the virt-v2v <i>--root</i> option). Or running guestfish to take a look inside the source guest before conversion. You can follow that by running <b>virt-v2v-inspector</b>(1) to estimate how much space would be needed to convert that guest, and if conversion of the guest is possible.</p>
<p>This manual page only documents the program options, not all of the <i>-i*</i> options which are the same as virt-v2v. You should read <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) first.</p>
<p>Notes:</p>
<ul> <li>The source guest is always opened read-only. You will not be able to make persistent changes.</li> <li><b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1) can be used directly on local disk images.</li>
</ul> <h3>Selecting the input guest</h3>
<p>You can run virt-v2v-open with the same <i>-i*</i> options as virt-v2v. (Don't use any <i>-o*</i> options). This will select the guest that you want to open.</p> <h3>Running the program</h3>
<p>On the command line, put the program that you want to run on the source guest and any other parameters that program needs into the <i>--run</i> parameter. &quot;@@&quot; in the parameter is substituted with <i>-a DISK ...</i> for each source disk, in a way which is compatible with <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1) and <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1).</p>

<pre> virt-v2v-open [-i ...] guest \
               --run 'virt-inspector --format=raw @@ &gt; output.xml'
 virt-v2v-open [-i ...] guest \
               --run 'guestfish --ro --format=raw @@ -i'
 virt-v2v-open [-i ...] guest \
               --run 'guestfish --ro --format=raw @@ run : list-filesystems'
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose messages for debugging.</dd> 
<dt><b>-V</b></dt> 
 
<dt><b>--version</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-x</b></dt> 
<dd>Enable tracing of libguestfs API calls.</dd> 
<dt><b>-i</b> ...</dt> 
 
<dt><b>-ic</b> ...</dt> 
 
<dt><b>-if</b> ...</dt> 
 
<dt><b>-io</b> ...</dt> 
 
<dt><b>-ip</b> ...</dt> 
 
<dt><b>-it</b> ...</dt> 
<dd>All of the <i>-i*</i> options supported by virt-v2v are also supported by virt-v2v-open.</dd> 
<dt><b>--colors</b></dt> 
 
<dt><b>--colours</b></dt> 
 
<dt><b>--machine-readable</b></dt> 
 
<dt><b>--machine-readable</b>=format</dt> 
 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
 
<dt><b>--wrap</b></dt> 
<dd>These options work in the same way as the equivalent virt-v2v options.</dd> 
<dt><b>--run</b> COMMAND</dt> 
<dd>The command that you want to run on the source guest. &quot;@@&quot; in the command is substituted with a list of <i>-a DISK</i> options that is compatible with virt-inspector and guestfish.</dd>
</dl> <h2>FILES</h2>
<p>Files used are the same as for virt-v2v. See &quot;FILES&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Environment variables used are the same as for virt-v2v. See &quot;ENVIRONMENT VARIABLES&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1), <b>virt-v2v-inspector</b>(1), <b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b>nbdkit</b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
<p>Matthew Booth</p>
<p>Cédric Bosdonnat</p>
<p>Laszlo Ersek</p>
<p>Tomáš Golembiovský</p>
<p>Shahar Havivi</p>
<p>Richard W.M. Jones</p>
<p>Roman Kagan</p>
<p>Mike Latimer</p>
<p>Nir Soffer</p>
<p>Pino Toscano</p>
<p>Xiaodai Wang</p>
<p>Ming Xie</p>
<p>Tingting Zheng</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2025 Red Hat Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA.</p> <h2>BUGS</h2>
<p>To get a list of bugs against libguestfs, use this link: https://bugzilla.redhat.com/buglist.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>To report a new bug against libguestfs, use this link: https://bugzilla.redhat.com/enter_bug.cgi?component=libguestfs&amp;product=Virtualization+Tools</p>
<p>When reporting a bug, please supply:</p>
<ul> <li>The version of libguestfs.</li> <li>Where you got libguestfs (eg. which Linux distro, compiled from source, etc)</li> <li>Describe the bug accurately and give a way to reproduce it.</li> <li>Run <b><a href="/docs/linux/man/1-libguestfs-test-tool/">libguestfs-test-tool</a></b>(1) and paste the <b>complete, unedited</b> output into the bug report.</li>
</ul>
