---
title: "nbdkit-split-plugin(1)"
name: "nbdkit-split-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-split-plugin/"
description: "nbdkit-split-plugin – nbdkit plugin to concatenate split files into one disk"
---

<p>nbdkit-split-plugin – nbdkit plugin to concatenate split files into one disk</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit split [file=]file1 [[file=]file2 [file=]file3 ...]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-split-plugin&quot; is a file plugin for <b>nbdkit</b>(1). One or more filenames may be given using the &quot;FILENAME&quot; parameter. These files are logically concatenated into a single disk image.</p>
<p>If you want to add a virtual partition table, see <b>nbdkit-partitioning-plugin</b>(1).</p> <h3>Differences from nbdkit-file-plugin</h3>
<p>Normally to serve a single file you should use <b>nbdkit-file-plugin</b>(1). This plugin differs from nbdkit-file-plugin as follows:</p>
<ul> <li>nbdkit-file-plugin is faster and more efficient. It has a fully parallel implementation, and does not have to deal with the complexity of locating the correct file to serve or splitting requests across files.</li> <li>nbdkit-file-plugin allows you to resize the underlying file dynamically. The underlying files must <b>not</b> be resized when using the split plugin.</li> <li>nbdkit-file-plugin can handle block devices, but the split plugin can only handle plain files.</li> <li>nbdkit-file-plugin handles writes of blocks of zeroes efficiently, but the split plugin cannot.</li> <li>nbdkit-file-plugin can &quot;punch holes&quot; in the backing file in response to a trim request from the client, but the split plugin does not support this.</li>
</ul> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>file=</b>]FILENAME</dt> 
<dd>One or more files to open. They are logically concatenated in the order they appear on the command line. <p>This parameter must appear at least once.</p> <p>&quot;file=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-split-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-split-plugin&quot; first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-partitioning-plugin</b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
