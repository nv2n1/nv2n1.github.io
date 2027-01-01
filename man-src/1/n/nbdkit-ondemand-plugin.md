---
title: "nbdkit-ondemand-plugin(1)"
name: "nbdkit-ondemand-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-ondemand-plugin/"
description: "nbdkit-ondemand-plugin – create filesystems on demand"
---

<p>nbdkit-ondemand-plugin – create filesystems on demand</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit ondemand dir=EXPORTSDIR [size=]SIZE [wait=true] [share=true]
                 { [type=ext4|xfs|vfat|...] [label=LABEL]
                   | command=COMMAND [VAR=VALUE ...] }</code></pre><h2>DESCRIPTION</h2>
<p>This is a plugin for <b>nbdkit</b>(1) which creates persistent filesystems on demand. Clients may simply connect to the server, requesting a particular export name, and a new filesystem is created if it does not exist already. Clients can also disconnect and reconnect with the same export name and the same filesystem will still be available. Filesystems are stored in a directory on the server, so they persist over server restarts.</p>
<p>By default each export is locked while it is in use by a client, preventing two clients from accessing the same filesystem (which would cause corruption).</p>
<p>Similar plugins include <b>nbdkit-file-plugin</b>(1) which can serve a predefined set of exports (clients cannot create more), <b>nbdkit-tmpdisk-plugin</b>(1) which creates a fresh temporary filesystem for each client, and <b>nbdkit-linuxdisk-plugin</b>(1) which exports a single filesystem from a local directory on the server.</p> <h3>Export names</h3>
<p>When a new export name is requested by a client, a sparse file of the same name is created in &quot;dir=EXPORTSDIR&quot; on the server. The file will be formatted with <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8). The size of the file is currently fixed by the &quot;size=SIZE&quot; parameter, but we intend to make this client-configurable in future. The filesystem type and label may also be specified, otherwise &quot;ext4&quot; and no label is used.</p>
<p>Export names must be ≤ &quot;NAME_MAX&quot; (usually 255) bytes in length and must not contain certain characters including &quot;.&quot; at the start, and &quot;/&quot;. There may be other limitations added in future. Client requests which do not obey these restrictions are rejected. As a special case, export name &quot;&quot; is mapped to the file name <i>default</i>.</p> <h3>Security considerations</h3>
<p>You should <b>only</b> use this in an environment where you trust all your clients, since clients can use this plugin to consume arbitrary amounts of disk space by creating unlimited exports. It is therefore best to take steps to limit where clients can connect from using <b>nbdkit-ip-filter</b>(1), firewalls, or TLS client certificates.</p> <h3>The command parameter</h3>
<p>Instead of running mkfs you can run an arbitrary command or shell script to create the disk.</p>
<p>The other parameters to the plugin are turned into shell variables passed to the command. For example &quot;type&quot; becomes the shell variable $type, etc. Any parameters you want can be passed to the plugin and will be turned into shell variables (not only &quot;type&quot; and &quot;label&quot;) making this a very flexible method to create filesystems and disks of all kinds.</p>
<p>Two special variables are also passed to the shell script fragment:</p>
<dl> 
<dt>$disk</dt> 
<dd>The absolute path of the disk file. This is partially controlled by the client so you should quote it carefully. This file is not pre-created, the command must create it for example using:  <pre> truncate -s $size &quot;$disk&quot;
    </pre> </dd> 
<dt>$size</dt> 
<dd>The virtual size in bytes. This is the &quot;size&quot; parameter, converted to bytes. Note the final size served to the client is whatever disk size &quot;command&quot; creates.</dd>
</dl> <h3>Dead client detection</h3>
<p>Clients which &quot;go away&quot; without disconnecting (such as clients which reboot) may cause exports to remain locked when they are no longer used. Practically this can cause problems such as the same client being unable to reconnect after a reboot. To avoid this you should enable keepalives to detect dead clients. Use the nbdkit <i>--keepalive</i> option, or for more fine-grained control see the discussion of keepalives in <b>nbdkit-service</b>(1).</p> <h2>EXAMPLE</h2>
<p>Run the server like this:</p>

<pre> mkdir /var/tmp/exports
 nbdkit ondemand dir=/var/tmp/exports 1G
</pre>
<p>Clients can connect and create 1G ext4 filesystems on demand using commands such as these (note the different export names):</p>

<pre> nbd-client server /dev/nbd0 -N export1
 mount /dev/nbd0 /mnt
</pre>

<pre> guestfish --format=raw -a nbd://localhost/export2 -m /dev/sda
</pre>

<pre> qemu-img info nbd:localhost:10809:exportname=export2
</pre>
<p>On the server you would see two filesystems created:</p>

<pre> $ ls -l /var/tmp/exports
 -rw-rw-r--. 1 rjones rjones 1073741824 Aug 13 21:40 export1
 -rw-rw-r--. 1 rjones rjones 1073741824 Aug 13 21:40 export2
</pre>
<p>The plugin does not clean these up. If they are no longer needed then the server admin should delete them (or use a tmp cleaner).</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>command='</b>COMMAND<b>'</b></dt> 
<dd>Instead of running <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8) to create the initial filesystem, run &quot;COMMAND&quot; (a shell script fragment which usually must be quoted to protect it from the shell). See &quot;The command parameter&quot; above.</dd> 
<dt><b>dir=</b>EXPORTSDIR</dt> 
<dd>The directory where filesystems are saved. When first using this plugin you should point this to an empty directory. When clients connect, filesystems are created here. <p>This parameter is required.</p> </dd> 
<dt><b>label=</b>LABEL</dt> 
<dd>Select the filesystem label. The default is not set.</dd> 
<dt><b>share=true</b></dt> 
<dd>If set, the export is not locked. Two or more clients may connect to the same export. This usually results in filesystem corruption (if using a regular filesystem like ext4), so you have to use some other means to guarantee exclusive access or to ensure sharing is safe.</dd> 
<dt>[<b>size=</b>]SIZE</dt> 
<dd>Specify the virtual size of all of the filesystems. <p>If using &quot;command&quot;, this is only a suggested size. The actual size of the resulting disk will be the size of the disk created by &quot;command&quot;.</p> <p>This parameter is required.</p> <p>&quot;size=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>type=</b>FS</dt> 
<dd>Select the filesystem type. The default is &quot;ext4&quot;. Most non-networked, non-cluster filesystem types supported by the <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8) command can be used here.</dd> 
<dt><b>wait=true</b></dt> 
<dd>If set, if two clients try to connect at the same time to the same export then the second client will wait for the first to disconnect. The default behaviour is to reject the second client with the error message:  <pre> filesystem is locked by another client
    </pre> <p>This setting is sometimes useful if you are making repeated connections and at the network level the first connection does not fully disconnect before the next connection starts. This can also happen as a side-effect of using &quot;guestfish --ro&quot; which opens two NBD connections in quick succession.</p> <p>If &quot;share=true&quot; then locking is not used and the &quot;wait&quot; parameter has no effect.</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-ondemand-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-ondemand-plugin&quot; first appeared in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-ip-filter</b>(1), <b>nbdkit-limit-filter</b>(1), <b>nbdkit-linuxdisk-plugin</b>(1), <b>nbdkit-memory-plugin</b>(1), <b>nbdkit-tmpdisk-plugin</b>(1), <b>nbdkit-service</b>(1), <b>nbdkit-tls</b>(1), <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8), <b><a href="/docs/linux/man/8-mke2fs/">mke2fs</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
