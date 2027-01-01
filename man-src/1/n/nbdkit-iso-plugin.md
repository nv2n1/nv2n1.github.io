---
title: "nbdkit-iso-plugin(1)"
name: "nbdkit-iso-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-iso-plugin/"
description: "nbdkit-iso-plugin – create virtual ISO (CD-ROM) from directory"
---

<p>nbdkit-iso-plugin – create virtual ISO (CD-ROM) from directory</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit iso [dir=]DIRECTORY [[dir=]DIRECTORY ...]
            [prog=mkisofs] [params='-JrT']
 nbdkit iso --dump-plugin</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-iso-plugin&quot; is a plugin for <b>nbdkit</b>(1) which creates a virtual ISO (CD-ROM) image from a directory on the fly. The files from <i>DIRECTORY</i> are added to a virtual ISO image which is served read-only over the NBD protocol.</p>
<p>This plugin uses <b>xorriso</b>(1), <b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1) or <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1) to create the ISO content. See also &quot;DUMP PLUGIN OUTPUT&quot; below.</p>
<p>To create a FAT-formatted virtual floppy disk instead of a CD, see <b>nbdkit-floppy-plugin</b>(1). To create a Linux compatible virtual disk, see <b>nbdkit-linuxdisk-plugin</b>(1).</p> <h2>EXAMPLE</h2>
<p>Create a virtual ISO which supports Joliet, Rock Ridge and TRANS.TBL extensions, from files in a directory:</p>

<pre> nbdkit iso /path/to/directory params='-JrT'
</pre>
<p>&quot;params&quot; adds <i>-JrT</i> to the <b>xorriso</b>(1), <b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1) or <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1) command line, specifying the required extensions. Note that unless you use at least one of these extensions, filenames inside the ISO will be truncated because of limitations of the basic ISO 9660 format.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>dir=</b>]DIRECTORY</dt> 
<dd>Specify the directory containing files and subdirectories which will be added to the virtual ISO. Files inside this directory will appear in the root directory of the ISO. <p>This parameter is required and may be specified one or more times. If multiple directories are specified, they are merged together.</p> <p>&quot;dir=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>params=</b>'parameters ...'</dt> 
<dd>Any other parameters may be passed through to <b>xorriso</b>(1), <b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1) or <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1) by specifying this option. <p>For example:</p>  <pre> params='-JrT -V &quot;My Disk Image&quot;'
    </pre> <p>would specify Joliet (<i>-J</i>), Rock Ridge (<i>-r</i>) and TRANS.TBL (<i>-T</i>) extensions, and specify the volume ID (<i>-V</i>) as &quot;My Disk Image&quot;.</p> <p>Take care when quoting this parameter; nbdkit passes the resulting string through another layer of shell interpretation without any sanity checks for unquoted shell metacharacters.</p> </dd> 
<dt><b>prog=</b>mkisofs</dt> 
<dd>Choose which program to use to create the ISO content. The default is <b>xorriso</b>(1), <b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1) or <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1) and is picked when nbdkit is compiled. You only need to use this parameter if you want to override it at run time.</dd>
</dl> <h2>DUMP PLUGIN OUTPUT</h2>
<p>Use:</p>

<pre> nbdkit iso --dump-plugin
</pre>
<p>to find out which mkisofs-like program was used when the plugin was compiled. For example:</p>

<pre> $ nbdkit iso --dump-plugin | grep ^iso_prog=
 iso_prog=xorriso
</pre> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;PATH&quot;</dt> 
<dd><b>xorriso</b>(1), <b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1), <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1) or whatever you supply to the optional &quot;prog&quot; parameter must be available on the $PATH.</dd> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>A temporary copy of the ISO is created in &quot;TMPDIR&quot;. If this environment variable is not set then <i>/var/tmp</i> is used instead. There must be enough free space here to store the ISO, which might be quite large.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-iso-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-iso-plugin&quot; first appeared in nbdkit 1.8.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-floppy-plugin</b>(1), <b>nbdkit-linuxdisk-plugin</b>(1), <b>nbdkit-torrent-plugin</b>(1), <b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1), <b><a href="/docs/linux/man/1-mkisofs/">mkisofs</a></b>(1), <b>xorriso</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
