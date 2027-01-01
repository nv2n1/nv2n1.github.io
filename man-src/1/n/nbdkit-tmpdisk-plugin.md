---
title: "nbdkit-tmpdisk-plugin(1)"
name: "nbdkit-tmpdisk-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-tmpdisk-plugin/"
description: "nbdkit-tmpdisk-plugin – create a fresh temporary filesystem for each client"
---

<p>nbdkit-tmpdisk-plugin – create a fresh temporary filesystem for each client</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit tmpdisk [size=]SIZE [type=ext4|xfs|vfat|...] [label=LABEL]
 nbdkit tmpdisk [size=]SIZE command=COMMAND [VAR=VALUE ...]</code></pre><h2>DESCRIPTION</h2>
<p>This <b>nbdkit</b>(1) plugin is used for creating temporary filesystems for thin clients. Each time a client connects it will see a fresh, empty filesystem for its exclusive use. <b>The filesystem is deleted</b> when the client disconnects. If you want a persistent filesystem, use <b>nbdkit-ondemand-plugin</b>(1) instead.</p>
<p>When a new client connects, a blank, sparse file of the required size is created in $TMPDIR (or <i>/var/tmp</i>). <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8) is then run on the file to create the empty filesystem, and this filesystem is served to the client. Unlike <b>nbdkit-linuxdisk-plugin</b>(1) each client of this plugin sees a different disk.</p>
<p>The size of the disk is chosen using the &quot;size&quot; parameter. The filesystem type is &quot;ext4&quot; but this can be changed using the &quot;type&quot; parameter (controlling the <i>-t</i> option of mkfs). The filesystem label may be set using &quot;label&quot;.</p> <h3>The command parameter</h3>
<p>Instead of running mkfs you can run an arbitrary command or shell script to create the disk.</p>
<p>The other parameters to the plugin are turned into shell variables passed to the command. For example &quot;type&quot; becomes the shell variable $type, etc. Any parameters you want can be passed to the plugin and will be turned into shell variables (not only &quot;type&quot; and &quot;label&quot;) making this a very flexible method to create temporary disks of all kinds.</p>
<p>Two special variables are also passed to the shell script fragment:</p>
<dl> 
<dt>$disk</dt> 
<dd>The absolute path of the disk file. Note that this is not pre-created, you must create it yourself, for example using:  <pre> truncate -s $size &quot;$disk&quot;
    </pre> <p>$disk is deleted automatically when the client disconnects.</p> </dd> 
<dt>$size</dt> 
<dd>The virtual size in bytes. This is the &quot;size&quot; parameter, converted to bytes. Note the final size served to the client is whatever disk size &quot;command&quot; creates.</dd>
</dl> <h3>Security considerations</h3>
<p>Because each client gets a new disk, the amount of disk space required on the server can be as much as <i>number of clients</i> × <i>size</i>. It is therefore best to limit the number of clients using <b>nbdkit-limit-filter</b>(1) or take steps to limit where clients can connect from using <b>nbdkit-ip-filter</b>(1), firewalls, or TLS client certificates.</p> <h2>EXAMPLES</h2> <h3>Remote tmpfs</h3>
<p>One use for this is to create a kind of &quot;remote <b><a href="/docs/linux/man/5-tmpfs/">tmpfs</a></b>(5)&quot; for thin clients. On the server you would run (see <b>nbdkit-service</b>(1)):</p>

<pre> nbdkit tmpdisk 16G
</pre>
<p>To set up each thin client follow the instructions in <b>nbdkit-client</b>(1). Clients will see a fresh, empty, mounted directory after boot.</p> <h3>Overriding mkfs options</h3>
<p>Using &quot;command&quot; allows you to easily override any mkfs option, for example:</p>

<pre> nbdkit tmpdisk 16G command='
     truncate -s $size &quot;$disk&quot;
     mke2fs -F -N 10000 -t ext4 &quot;$disk&quot;
 '
</pre> <h3>Serve a fresh blank disk to each client</h3>
<p>Again using &quot;command&quot;, this demonstrates serving any file that you can create locally to the client. This is different from <b>nbdkit-memory-plugin</b>(1) because the clients all see their own private disk (instead of all seeing the same shared disk):</p>

<pre> nbdkit tmpdisk 16G command=' truncate -s $size &quot;$disk&quot; '
</pre> <h3>Serve a fresh operating system to each client</h3>
<pre> nbdkit tmpdisk 16G os=fedora-31 \
     command=' virt-builder -o &quot;$disk&quot; --size ${size}b &quot;$os&quot; '
</pre> <h3>Serve a throwaway snapshot of a base image to each client</h3>
<p>You could create a base image using <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8) <i>-d</i> option, <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1), or similar tools. Then in the command you could copy and serve different throwaway snapshots to each client:</p>

<pre> truncate -s 1G base.img
 mke2fs -d initial-content/ -F -t ext4 base.img
 nbdkit tmpdisk size=0 base=$PWD/base.img \
     command=' cp --sparse=always &quot;$base&quot; &quot;$disk&quot; '
</pre>
<p>The unusual &quot;size=0&quot; parameter is because when using &quot;command&quot;, &quot;size&quot; is only a request (but the parameter is required). In this case the command ignores the requested size. The final size is the size of $disk created by the <b><a href="/docs/linux/man/1-cp/">cp</a></b>(1) command.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>command='</b>COMMAND<b>'</b></dt> 
<dd>Instead of running <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8) to create the initial filesystem, run &quot;COMMAND&quot; (a shell script fragment which usually must be quoted to protect it from the shell). See &quot;The command parameter&quot; and &quot;EXAMPLES&quot; sections above.</dd> 
<dt><b>label=</b>LABEL</dt> 
<dd>Select the filesystem label. The default is not set.</dd> 
<dt>[<b>size=</b>]SIZE</dt> 
<dd>Specify the virtual size of the disk image. <p>If using &quot;command&quot;, this is only a suggested size. The actual size of the resulting disk will be the size of the disk created by &quot;command&quot;.</p> <p>This parameter is required.</p> <p>&quot;size=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>type=</b>FS</dt> 
<dd>Select the filesystem type. The default is &quot;ext4&quot;. Most non-networked, non-cluster filesystem types supported by the <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8) command can be used here.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>The temporary disks for this plugin are created in this directory, one per connected client. If not set this defaults to <i>/var/tmp</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-tmpdisk-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-tmpdisk-plugin&quot; first appeared in nbdkit 1.20.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-data-plugin</b>(1), <b>nbdkit-eval-plugin</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-ip-filter</b>(1), <b>nbdkit-limit-filter</b>(1), <b>nbdkit-linuxdisk-plugin</b>(1), <b>nbdkit-memory-plugin</b>(1), <b>nbdkit-ondemand-plugin</b>(1), <b>nbdkit-sh-plugin</b>(3), <b>nbdkit-loop</b>(1), <b>nbdkit-service</b>(1), <b>nbdkit-tls</b>(1), <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8), <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8), <b><a href="/docs/linux/man/1-virt-builder/">virt-builder</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
