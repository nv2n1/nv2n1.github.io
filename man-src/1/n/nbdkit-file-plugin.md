---
title: "nbdkit-file-plugin(1)"
name: "nbdkit-file-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-file-plugin/"
description: "nbdkit-file-plugin – nbdkit file plugin"
---

<p>nbdkit-file-plugin – nbdkit file plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit file [file=]FILENAME
             [fadvise=normal|random|sequential]
             [reduce-memory-pressure=true]
 nbdkit file dir=DIRECTORY
 nbdkit file fd=FILE_DESCRIPTOR
 nbdkit file dirfd=FILE_DESCRIPTOR</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-file-plugin&quot; is a file serving plugin for <b>nbdkit</b>(1).</p>
<p>It serves the named &quot;FILENAME&quot; over NBD. Local block devices (eg. <i>/dev/sda</i>) may also be served.</p>
<p>If you use the &quot;dir&quot; parameter the plugin works in a different mode where it serves files from the given &quot;DIRECTORY&quot;. The filename is chosen by the client sending an NBD export name.</p>
<p>If you use the &quot;fd&quot; or &quot;dirfd&quot; parameter then you can pass the file descriptor of a single disk or a directory to the plugin, inherited from the parent process. This can be useful where special permissions or capabilities are needed to open the file descriptor, or you want to run nbdkit in a sandboxed environment.</p>
<p>The file is writable unless either the <i>-r</i> command line option, or <b>nbdkit-readonly-filter</b>(1) is used.</p> <h2>PARAMETERS</h2>
<p>Exactly one of <b>file</b>, <b>dir</b>, <b>fd</b> or <b>dirfd</b> must be given. This controls the mode of the plugin, either serving a single file, the files in a directory, a single file descriptor, or the files in the directory of the file descriptor.</p>
<dl> 
<dt><b>dir=</b>DIRECTORY</dt> 
<dd>(nbdkit ≥ 1.22, not Windows) <p>Serve all regular files and block devices located directly inside the directory named &quot;DIRECTORY&quot;, including those found by following symbolic links. Other special files in the directory (such as subdirectories, pipes, or Unix sockets) are ignored.</p> <p>See &quot;Serving multiple files and block devices&quot; below.</p> </dd> 
<dt><b>dirfd=</b>FILE_DESCRIPTOR</dt> 
<dd>(nbdkit ≥ 1.34, not Windows) <p>This is like the &quot;dir=&quot; option, but instead of specifying the directory by name, the parent process should open the directory and pass this file descriptor by inheritance to nbdkit.</p> <p>See &quot;Serving multiple files and block devices&quot; below.</p> </dd> 
<dt><b>fadvise=normal</b></dt> 
 
<dt><b>fadvise=random</b></dt> 
 
<dt><b>fadvise=sequential</b></dt> 
<dd>(nbdkit ≥ 1.22, not Windows) <p>This optional flag hints to the kernel that you will access the file normally, or in a random order, or sequentially. The exact behaviour depends on your operating system, but for Linux using &quot;normal&quot; causes the kernel to read-ahead, &quot;sequential&quot; causes the kernel to read-ahead twice as much as &quot;normal&quot;, and &quot;random&quot; turns off read-ahead. See also <b><a href="/docs/linux/man/2-posix_fadvise/">posix_fadvise</a></b>(2).</p> <p>The default is &quot;normal&quot;.</p> </dd> 
<dt><b>fd=</b>FILE_DESCRIPTOR</dt> 
<dd>(nbdkit ≥ 1.34, not Windows) <p>The parameter is the number of a file descriptor. Serve the file or device already open on this file descriptor. The file descriptor is usually inherited from the parent process.</p> </dd> 
<dt>[<b>file=</b>]FILENAME</dt> 
<dd>Serve the file named &quot;FILENAME&quot;. A local block device name can also be used here. When this mode is used, the export name requested by the client is ignored. <p>&quot;file=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt>[<b>file=</b>]<b>\\.\</b>C<b>:</b></dt> 
 
<dt>[<b>file=</b>]<b>\\.\</b>Volume</dt> 
 
<dt>[<b>file=</b>]<b>\\.\PhysicalDisk</b><i>N</i></dt> 
 
<dt>[<b>file=</b>]<b>\\.\CdRom</b><i>N</i></dt> 
<dd>(Windows only) <p>Serve the Windows volume specified by the device name. See: https://docs.microsoft.com/en-us/windows/win32/fileio/naming-a-file#win32-device-namespaces.</p> </dd> 
<dt><b>reduce-memory-pressure=true</b></dt> 
<dd>(nbdkit ≥ 1.22, not Windows) <p>If the file is very large and the plugin will read or write the whole file, this can cause the file to be cached in memory (in the page cache on Linux), causing other files and processes to be evicted, leading to overall slow system performance and I/O storms.</p> <p>If you know that the file will only be read/written once and will not be needed afterwards (so keeping it in memory afterwards is pointless) use &quot;reduce-memory-pressure=true&quot;. This causes reads and writes to minimize use of the page cache.</p> <p>The default is false, which uses the kernel's normal page cache strategy.</p> <p>See also &quot;fadvise&quot; above which can be used to hint the access pattern.</p> <p>In nbdkit 1.22 - 1.44 this option was called &quot;cache=none&quot;, but that caused a lot of confusion for people used to qemu and kernel caching modes, which are not related to this setting.</p> </dd>
</dl> <h2>NOTES</h2> <h3>Serving multiple files and block devices</h3>
<p>Using &quot;dir=DIRECTORY&quot; (or &quot;dirfd=DIRFD&quot;) you can serve all regular files and block devices located directly inside the directory named &quot;DIRECTORY&quot;, including those found by following symbolic links. Other special files in the directory (such as subdirectories, pipes, or Unix sockets) are ignored.</p>
<p>When this mode is used, the file to be served is chosen by the export name passed by the client. For security, when using directory mode, this plugin will not accept export names containing slash (&quot;/&quot;).</p>
<p>For example:</p>

<pre> $ ls -l /var/tmp/exports
 total 0
 -rw-r--r--. 1 rjones rjones 1048576 Dec 14 15:34 disk1
 -rw-r--r--. 1 rjones rjones 2097152 Dec 14 15:34 disk2
 lrwxrwxrwx. 1 rjones rjones       9 Dec 14 15:35 sda1 -&gt; /dev/sda1
 $ nbdkit file dir=/var/tmp/exports
</pre>
<p>will serve three exports called &quot;disk1&quot;, &quot;disk2&quot; and &quot;sda1&quot;. The first two are regular files and the last is a block device.</p>
<p>The NBD URIs of the three exports are:</p>
<ul> <li>&quot;nbd://localhost/disk1&quot;</li> <li>&quot;nbd://localhost/disk2&quot;</li> <li>&quot;nbd://localhost/sda1&quot;</li>
</ul>
<p>You can add or remove files or symbolic links from the directory while nbdkit is running.</p>
<p>To list exports, use <b>nbdinfo</b>(1) <i>--list</i> option, for example:</p>

<pre> $ nbdinfo --list nbd://localhost
 protocol: newstyle-fixed without TLS, using structured packets
 export=&quot;disk1&quot;:
     export-size: 1048576 (1M)
     uri: nbd://localhost:10809/disk1
 [etc]
</pre>
<p>An NBD client can request a list of available exports using &quot;NBD_OPT_LIST&quot;. For libnbd clients see <b>nbd_opt_list</b>(3).</p>
<p>A client that requests the default export (&quot;&quot;) will be rejected. However, you can use <b>nbdkit-exportname-filter</b>(1) to adjust the default export as well as other transformations of export names. For example to make <i>/var/tmp/exports/disk1</i> be the default export:</p>

<pre> nbdkit file dir=/var/tmp/exports \
        --filter=exportname default-export=disk1
</pre> <h3>Optimizing for random or sequential access</h3>
<p>If you know in advance that the NBD client will access the file randomly or only sequentially then you can hint that to the kernel using:</p>

<pre> nbdkit file disk.img fadvise=random
 nbdkit file disk.img fadvise=sequential
</pre>
<p>As described in the &quot;PARAMETERS&quot; section above, on Linux this disables or increases the amount of read-ahead that the kernel does.</p> <h3>Files on tmpfs</h3>
<p>If you want to expose a file that resides on a file system known to have poor <a href="/docs/linux/man/2-lseek/">lseek</a>(2) performance when searching for holes (&quot;tmpfs&quot; is known to be one such file system), you can use <b>nbdkit-noextents-filter</b>(1) to avoid the penalty of probing for holes.</p> <h3>Plugin <i>--dump-plugin</i> output</h3>
<p>You can obtain extra information about how the file plugin was compiled by doing:</p>

<pre> nbdkit file --dump-plugin
</pre>
<p>Some of the fields which may appear are listed below. Note these are for information only and may be changed or removed at any time in the future.</p>
<dl> 
<dt>&quot;file_block_size=yes&quot;</dt> 
<dd>If set, the plugin has support for getting the minimum and preferred I/O size of block devices.</dd> 
<dt>&quot;file_blkrotational=yes&quot;</dt> 
<dd>If set, the plugin has support for getting the rotational property of block devices.</dd> 
<dt>&quot;file_blksszget=yes&quot;</dt> 
 
<dt>&quot;file_blkzeroout=yes&quot;</dt> 
<dd>If both set, the plugin may be able to efficiently zero ranges of block devices, where the driver and block device itself supports this.</dd> 
<dt>&quot;file_blkdiscard=yes&quot;</dt> 
<dd>If set, the plugin may be able to efficiently trim ranges of block devices, where the driver and block device itself supports this.</dd> 
<dt>&quot;file_extents=yes&quot;</dt> 
<dd>If set, the plugin can read file extents.</dd> 
<dt>&quot;file_falloc_fl_punch_hole=yes&quot;</dt> 
<dd>If set, the plugin may be able to punch holes (make sparse) files and block devices.</dd> 
<dt>&quot;file_falloc_fl_zero_range=yes&quot;</dt> 
<dd>If set, the plugin may be able to efficiently zero ranges of files and block devices.</dd> 
<dt>&quot;winfile=yes&quot;</dt> 
<dd>If present, this is the Windows version of the file plugin with reduced functionality and some special Windows-only features, as noted in this manual.</dd>
</dl> <h3>Windows sparse files</h3>
<p>This plugin supports sparse files on Windows (with hole punching). However for this to work the files must already have the sparse property, the plugin will not make existing files sparse. Use the &quot;fsutil sparse&quot; command to control the sparseness property of files.</p> <h3>Old &quot;rdelay&quot; and &quot;wdelay&quot; parameters.</h3>
<p>Before nbdkit supported filters (&lt; 1.2) this plugin had extra parameters &quot;rdelay&quot; and &quot;wdelay&quot; to insert delays. These parameters have been moved to <b>nbdkit-delay-filter</b>(1). Modify the command line to add <i>--filter=delay</i> in order to use these parameters.</p> <h3>Concatenating files</h3>
<p>To concatenate and export multiple files, use <b>nbdkit-split-plugin</b>(1).</p> <h2>DEBUG FLAG</h2>
<dl> 
<dt><b>-D file.zero=1</b></dt> 
<dd>This enables very verbose debugging of the NBD zero request. This can be used to tell if the file plugin is able to zero ranges in the file or block device efficiently or not.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-file-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-file-plugin&quot; first appeared in nbdkit 1.0.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-nfs-plugin</b>(1), <b>nbdkit-partitioning-plugin</b>(1), <b>nbdkit-split-plugin</b>(1), <b>nbdkit-tmpdisk-plugin</b>(1), <b>nbdkit-count-filter</b>(1), <b>nbdkit-delay-filter</b>(1), <b>nbdkit-exportname-filter</b>(1), <b>nbdkit-fua-filter</b>(1), <b>nbdkit-luks-filter</b>(1), <b>nbdkit-noextents-filter</b>(1), <b>nbdkit-readonly-filter</b>(1), <b>nbdinfo</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Nir Soffer</p>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
