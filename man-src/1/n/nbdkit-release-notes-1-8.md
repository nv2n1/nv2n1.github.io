---
title: "nbdkit-release-notes-1.8(1)"
name: "nbdkit-release-notes-1-8"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-8/"
description: "nbdkit-release-notes-1.8 – release notes for nbdkit 1.8"
---

<p>nbdkit-release-notes-1.8 – release notes for nbdkit 1.8</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.8. This describes the major changes since 1.6.</p>
<p>nbdkit 1.8.0 was released on 12th November 2018.</p> <h3>New features</h3>
<ul> <li>New plugin: <b>nbdkit-sh-plugin</b>(3) for running shell scripts and other external programs. See: https://rwmj.wordpress.com/2018/09/09/write-nbdkit-plugins-in-shell-script/</li> <li>New plugin: <b>nbdkit-partitioning-plugin</b>(1) which creates a partitioned disk from a list of partitions in files.</li> <li>New plugin: <b>nbdkit-iso-plugin</b>(1) which creates an ISO (CD-ROM) image on the fly from a directory of files. See: https://rwmj.wordpress.com/2018/10/18/new-in-nbdkit-create-an-iso-image-on-the-fly/</li> <li>New plugin: <b>nbdkit-floppy-plugin</b>(1) which creates a virtual FAT-formatted floppy disk from a directory of files. https://rwmj.wordpress.com/2018/10/29/new-in-nbdkit-create-a-virtual-floppy-disk/</li> <li>Magic config key allows simpler invocation of many plugins, eg:  <pre> nbdkit file file=foo
    </pre> <p>becomes:</p>  <pre> nbdkit file foo
    </pre> </li> <li><b>nbdkit-data-plugin</b>(1): Add <i>disk2data.pl</i> script to generate data parameters.</li> <li><b>nbdkit-data-plugin</b>(1) Use &quot;&lt;file&quot; to inline a file.</li> <li><b>nbdkit-vddk-plugin</b>(1): Use <i>-D vddk.diskinfo=1</i> to enable extra debug information.</li> <li>tests: Use a helper function to refactor and simplify most tests.</li> <li><b>nbdkit-partition-filter</b>(1): Can handle &gt; 128 GPT partitions.</li> <li>nbdkit can be compiled on the Haiku operating system (François Revol).</li> <li>New &quot;nbdkit_parse_bool&quot; API for parsing boolean parameters (Eric Blake).</li> <li><b>nbdkit-log-filter</b>(1): Add &quot;logappend=[true|false]&quot; (Eric Blake).</li> <li><b>nbdkit-ocaml-plugin</b>(3): New &quot;set_error&quot; and &quot;debug&quot; calls.</li> <li>Analyze code under AddressSanitizer and ThreadSanitizer and fix bugs (Eric Blake).</li> <li>Analyze code under Coverity and fix bugs.</li> <li>Tests now run more quickly.</li>
</ul> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), https://www.redhat.com/archives/libguestfs/2018-November/msg00111.html.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
