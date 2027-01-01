---
title: "virt-v2v-inspector(1)"
name: "virt-v2v-inspector"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-v2v-inspector/"
description: "virt-v2v-inspector – Estimate disk space needed before virt-v2v conversion"
---

<p>virt-v2v-inspector – Estimate disk space needed before virt-v2v conversion</p> <h2>SYNOPSIS</h2>
<pre><code> virt-v2v-inspector [-i* options]
                    [virt-customize options]
                    guest
                    [-O output.xml]</code></pre><h2>DESCRIPTION</h2>
<p>Virt-v2v-inspector is a companion tool for <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) which can be used before conversion to estimate the number of output disks and disk space that will be required to complete the virt-v2v conversion. The common use for this is to preallocate target disks on management systems that need this (like Kubevirt).</p>
<p>This manual page only documents the estimation feature, not all of the <i>-i*</i> options which are the same as virt-v2v. You should read <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1) first.</p> <h3>Selecting the input guest</h3>
<p>You can run virt-v2v-inspector with the same <i>-i*</i> options as virt-v2v. (Don't use any <i>-o*</i> options). This will select the guest that you want to estimate.</p>
<p>For example to estimate the space required for a guest in a stored local disk called <i>filename.img</i> you could do:</p>

<pre> virt-v2v-inspector -i disk filename.img
</pre> <h3>Output</h3>
<p>The output from this tool is an XML document.</p>
<ul> <li>Fields which are annotated with an &quot;estimated='true'&quot; attribute are estimated. Virt-v2v cannot always know exactly the final size of some things, such as the exact real size of the output disk, since there might be small perturbations between runs. Estimates are usually very close to the final values.</li> <li>Numbers representing sizes are always given in bytes.</li> <li>By default the output is written to stdout. This is useful when using the program interactively. However if you want to use this tool from another program it is better to send the output to a specific file using <i>-O output.xml</i></li>
</ul>

<pre> &lt;?xml version='1.0' encoding='utf-8'?&gt;
 &lt;v2v-inspection&gt;
   &lt;program&gt;virt-v2v-inspector&lt;/program&gt;
   &lt;package&gt;virt-v2v&lt;/package&gt;
   &lt;version&gt;2.1.9&lt;/version&gt;
</pre>
<p>The &lt;program&gt;, &lt;package&gt; and &lt;version&gt; elements refer to the current version of virt-v2v-inspector and are useful for debugging. Make sure you use the same version of virt-v2v-inspector and virt-v2v.</p>

<pre>   &lt;disks&gt;
     &lt;disk index='0'&gt;
       &lt;virtual-size&gt;6442450944&lt;/virtual-size&gt;
       &lt;allocated estimated='true'&gt;1400897536&lt;/allocated&gt;
     &lt;/disk&gt;
     &lt;disk index='1'&gt;
       &lt;virtual-size&gt;6442450944&lt;/virtual-size&gt;
       &lt;allocated estimated='true'&gt;45131520&lt;/allocated&gt;
     &lt;/disk&gt;
   &lt;/disks&gt;
</pre>
<p>The &lt;disks&gt; element lists information about each guest disk. The example virtual machine above has two disks. &lt;virtual-size&gt; describes the size of the disk as seen from inside the guest, while &lt;allocated&gt; is an estimate of how much storage will be needed on the host after conversion. This is assuming you use <i>-oa sparse</i> - see the notes below.</p>

<pre>   &lt;operatingsystem&gt;
     &lt;name&gt;linux&lt;/name&gt;
     &lt;distro&gt;fedora&lt;/distro&gt;
     &lt;osinfo&gt;fedora32&lt;/osinfo&gt;
     &lt;arch&gt;x86_64&lt;/arch&gt;
     [...]
   &lt;/operatingsystem&gt;
</pre>
<p>The &lt;operatingsystem&gt; element lists information about the guest operating system gleaned during conversion, in a manner similar to the <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1) tool from guestfs-tools.</p> <h3>Output allocation mode and output format</h3>
<p>Virt-v2v supports selecting the output allocation mode (<i>-oa</i> option) and output format (<i>-of</i> option, eg. <i>-of qcow2</i>). Since it is difficult to predict the effect of these options on the actual space occupied by the final image this tool does not account for them.</p>
<p>As a rule of thumb:</p>
<dl> 
<dt>virt-v2v -oa preallocated</dt> 
<dd>causes the disk images on the target to consume their full virtual size (excluding the effect of zero allocations will depends so much on the underlying storage that it is often hard even for experts to predict).</dd> 
<dt>virt-v2v -of qcow2</dt> 
<dd>uses the QCOW2 format where supported which means that the apparent size of the file will be equal to its sparse size, but otherwise should not affect estimates very much.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-O</b> <i>output.xml</i></dt> 
<dd>Write the output to a file called <i>output.xml</i>.</dd> 
<dt><b>-O -</b></dt> 
<dd>Write the output to stdout. This is also the default if the <i>-O</i> option is omitted.</dd> 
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
<dd>All of the <i>-i*</i> options supported by virt-v2v and also supported by virt-v2v-inspector.</dd> 
<dt><b>-b</b> ...</dt> 
 
<dt><b>--bridge</b> ...</dt> 
 
<dt><b>--colors</b></dt> 
 
<dt><b>--colours</b></dt> 
 
<dt><b>--echo-keys</b></dt> 
 
<dt><b>--key</b> ...</dt> 
 
<dt><b>--keys-from-stdin</b></dt> 
 
<dt><b>--mac</b> ...</dt> 
 
<dt><b>--machine-readable</b></dt> 
 
<dt><b>--machine-readable</b>=format</dt> 
 
<dt><b>-m</b> MB</dt> 
 
<dt><b>--memsize</b> MB</dt> 
 
<dt><b>-n</b> ...</dt> 
 
<dt><b>--network</b> ...</dt> 
 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
 
<dt><b>--root</b> ...</dt> 
 
<dt><b>--smp</b> N</dt> 
 
<dt><b>--wrap</b></dt> 
<dd>These options work in the same way as the equivalent virt-v2v options.</dd>
</dl> <h2>FILES</h2>
<p>Files used are the same as for virt-v2v. See &quot;FILES&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Environment variables used are the same as for virt-v2v. See &quot;ENVIRONMENT VARIABLES&quot; in <b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virt-v2v/">virt-v2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-p2v/">virt-p2v</a></b>(1), <b><a href="/docs/linux/man/1-virt-inspector/">virt-inspector</a></b>(1), <b>guestfs</b>(3), <b><a href="/docs/linux/man/1-guestfish/">guestfish</a></b>(1), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1), <b>nbdkit</b>(1), http://libguestfs.org/.</p> <h2>AUTHORS</h2>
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
