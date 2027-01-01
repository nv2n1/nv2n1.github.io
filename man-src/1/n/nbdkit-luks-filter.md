---
title: "nbdkit-luks-filter(1)"
name: "nbdkit-luks-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-luks-filter/"
description: "nbdkit-luks-filter – read and write LUKS-encrypted disks and partitions"
---

<p>nbdkit-luks-filter – read and write LUKS-encrypted disks and partitions</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit file encrypted-disk.img --filter=luks passphrase=+/tmp/secret</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-luks-filter&quot; is a filter for <b>nbdkit</b>(1) which transparently opens a LUKS-encrypted disk image. LUKS (&quot;Linux Unified Key Setup&quot;) is the Full Disk Encryption (FDE) system commonly used by Linux systems. This filter is compatible with LUKSv1 as implemented by the Linux kernel (dm_crypt), and by qemu.</p>
<p>You can place this filter on top of <b>nbdkit-file-plugin</b>(1) to decrypt a local file:</p>

<pre> nbdkit file encrypted-disk.img --filter=luks passphrase=+/tmp/secret
</pre>
<p>If LUKS is present inside a partition in the disk image then you will have to combine this filter with <b>nbdkit-partition-filter</b>(1). The order of the filters is important:</p>

<pre> nbdkit file encrypted-disk.img \
             --filter=luks passphrase=+/tmp/secret \
             --filter=partition partition=1
</pre>
<p>This filter also works on top of other plugins such as <b>nbdkit-curl-plugin</b>(1):</p>

<pre> nbdkit curl https://example.com/encrypted-disk.img \
             --filter=luks passphrase=+/tmp/secret
</pre>
<p>The web server sees only the encrypted data. Without knowing the passphrase, the web server cannot access the decrypted disk. Only encrypted data is sent over the HTTP connection. nbdkit itself will serve <i>unencrypted</i> disk data over the NBD connection (if this is a problem see <b>nbdkit-tls</b>(1), or use a Unix domain socket <i>-U</i>).</p>
<p>The passphrase can be stored in a file (as shown), passed directly on the command line (insecure), entered interactively, or passed to nbdkit over a file descriptor.</p>
<p>This filter can read and write LUKSv1. It cannot create disks, change passphrases, add keyslots, etc. To do that, you can use ordinary Linux tools like <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8). Note you must force LUKSv1 (eg. using cryptsetup <i>--type luks1</i>). <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1) can also create compatible disk images:</p>

<pre> qemu-img create -f luks \
                 --object secret,data=SECRET,id=sec0 \
                 -o key-secret=sec0 \
                 encrypted-disk.img 1G
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt><b>passphrase=</b>SECRET</dt> 
<dd>Use the secret passphrase when decrypting the disk. <p>Note that passing this on the command line is not secure on shared machines.</p> </dd> 
<dt><b>passphrase=-</b></dt> 
<dd>Ask for the passphrase (interactively) when nbdkit starts up.</dd> 
<dt><b>passphrase=+</b>FILENAME</dt> 
<dd>Read the passphrase from the named file. This is a secure method to supply a passphrase, as long as you set the permissions on the file appropriately.</dd> 
<dt><b>passphrase=-</b>FD</dt> 
<dd>Read the passphrase from file descriptor number &quot;FD&quot;, inherited from the parent process when nbdkit starts up. This is also a secure method to supply a passphrase.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-luks-filter.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-luks-filter&quot; first appeared in nbdkit 1.32.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit-curl-plugin</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-ip-filter</b>(1), <b>nbdkit-partition-filter</b>(1), <b>nbdkit-xor-filter</b>(1), <b>nbdkit</b>(1), <b>nbdkit-tls</b>(1), <b>nbdkit-plugin</b>(3), <b><a href="/docs/linux/man/8-cryptsetup/">cryptsetup</a></b>(8), <b><a href="/docs/linux/man/1-qemu-img/">qemu-img</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
