---
title: "nbdkit-release-notes-1.12(1)"
name: "nbdkit-release-notes-1-12"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-release-notes-1-12/"
description: "nbdkit-release-notes-1.12 – release notes for nbdkit 1.12"
---

<p>nbdkit-release-notes-1.12 – release notes for nbdkit 1.12</p> <h2>DESCRIPTION</h2>
<p>These are the release notes for nbdkit stable release 1.12. This describes the major changes since 1.10.</p>
<p>nbdkit 1.12.0 was released on 10th April 2019.</p> <h3>New features</h3>
<p>New <b>nbdkit-ssh-plugin</b>(1) which lets you turn any disk image on a remote Unix server accessible by ssh into an NBD source.</p>
<p>New <b>nbdkit-rate-filter</b>(1) for bandwidth-limiting connections. Either single connections or the whole server can be bandwidth-limited, and the limit can be dynamically changed at runtime.</p>
<p>New <b>nbdkit-readahead-filter</b>(1) improves performance when reading sequentially from plugins with a high request overhead like curl.</p>
<p>New <b>nbdkit-linuxdisk-plugin</b>(1) lets you create complete ext2, ext3 or ext4 filesystems in a GPT partitioned disk image, from a local directory. This can be attached to existing Linux VMs or used to create new ones from scratch.</p>
<p>New <b>nbdkit-noextents-filter</b>(1) can make sparse disks appear fully allocated.</p>
<p>Plugins can now be written in the Rust programming language, see <b>nbdkit-rust-plugin</b>(3).</p>
<p>The old nbdkit-xz-plugin has been removed. Use</p>

<pre> nbdkit --filter=xz file file.xz
</pre>
<p>as a replacement. This filter can be placed on top of other plugins such as curl (for decompressing a remote web URL).</p>
<p>&quot;NBD_CMD_BLOCK_STATUS&quot; has been implemented allowing clients to query which parts of the disk are allocated, holes or zeroes. Plugins and filters have been extended to supply this information in many cases. This required adding minimal support for NBD protocol Structured Replies, &quot;NBD_CMD_FLAG_REQ_ONE&quot; and &quot;NBD_CMD_FLAG_DF&quot;. (Thanks to Eric Blake for extensive help with this one.)</p>
<p><b>nbdkit-vddk-plugin</b>(1) has been updated to VDDK 6.7, but now also works back as far as VDDK 5.1.1. It supports extents, flush and FUA. Also added: new flags &quot;single-link&quot; and &quot;unbuffered&quot;. (Thanks to Martin Kletzander).</p>
<p>The line &quot;All rights reserved.&quot; was removed from the license, with the agreement of all nbdkit contributors. Note this does not change the license.</p>
<p>&quot;nbdkit_error&quot; errors are printed in red when writing to the terminal, making them much easier to see.</p>
<p>&quot;nbdkit_parse_size&quot; rejects negative values, eg. &quot;nbdkit memory size=-100&quot; (Nikolay Ivanets).</p>
<p><b>nbdkit-curl-plugin</b>(1) now supports cookies, password auth and proxies. It can also limit URLs to whitelisted protocols. This makes it broadly feature equivalent to and a replacement for the qemu curl block driver.</p>
<p><b>nbdkit-partitioning-plugin</b>(1) can now create MBR logical partitions. Previously it only supported 4 MBR primary partitions and if you wanted more than that you had to use GPT.</p>
<p><b>nbdkit-partition-filter</b>(1) also supports MBR logical partitions.</p>
<p><b>nbdkit-python-plugin</b>(3) creates plugins which are compatible with Python &gt;= 3.7.</p>
<p>Tests are now run under &quot;MALLOC_CHECK_=1&quot; and &quot;MALLOC_PERTURB_=<i>random</i>&quot;. This causes some tests to crash (silently) because of a shutdown race which needs to be fixed.</p>
<p>Test shell scripts now have a generic &quot;requires&quot; function to skip tests if features are not present.</p>
<p>C99 type &quot;bool&quot; is now used in most places where appropriate.</p>
<p>The protocol and connections code in the server has been split up because the single file had grown very large. (Thanks to Eric Blake for helping with protocol issues).</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), https://www.redhat.com/archives/virt-tools-list/2019-April/msg00045.html.</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
