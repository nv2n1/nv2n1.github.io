---
title: "nbdkit-tar-filter(1)"
name: "nbdkit-tar-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-tar-filter/"
description: "nbdkit-tar-filter – read and write files inside tar files without unpacking"
---

<p>nbdkit-tar-filter – read and write files inside tar files without unpacking</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit file FILENAME.tar
        --filter=tar tar-entry=PATH_INSIDE_TAR
                     [tar=TAR_COMMAND] [tar-limit=SIZE]</code></pre><h2>EXAMPLES</h2> <h3>Serve a single file inside a tarball</h3>
<pre> nbdkit file file.tar --filter=tar tar-entry=some/disk.img
 guestfish --format=raw -a nbd://localhost
</pre> <h3>Opening a disk image inside an OVA file</h3>
<p>The popular &quot;Open Virtual Appliance&quot; (OVA) format is really an uncompressed tar file containing (usually) VMDK-format files, so you could access one file in an OVA like this:</p>

<pre> $ tar tf rhel.ova
 rhel.ovf
 rhel-disk1.vmdk
 rhel.mf
 $ nbdkit -r file rhel.ova --filter=tar tar-entry=rhel-disk1.vmdk
 $ guestfish --ro --format=vmdk -a nbd://localhost
</pre>
<p>In this case the tarball is opened readonly (<i>-r</i> option). The plugin supports write access, but writing to the VMDK file in the tarball does not change data checksums stored in other files (the &quot;rhel.mf&quot; file in this example), and as these will become incorrect you probably won't be able to open the file with another tool afterwards.</p> <h3>Open a disk image inside a remote tar file</h3>
<p>You can use other plugins apart from <b>nbdkit-file-plugin</b>(1) to provide the tar file. For example if the tar file is located on a web server use:</p>

<pre> nbdkit -r curl https://example.com/file.tar \
        --filter=tar tar-entry=disk.img
</pre> <h3>Open a compressed tar file (read-only)</h3>
<p>This filter cannot handle compressed tar files itself, but you can combine it with a decompression filter such as <b>nbdkit-gzip-filter</b>(1) or <b>nbdkit-xz-filter</b>(1):</p>

<pre> nbdkit file filename.tar.gz \
        --filter=tar tar-entry=disk.img --filter=gzip
 nbdkit file filename.tar.xz \
        --filter=tar tar-entry=disk.img --filter=xz
</pre> <h2>DESCRIPTION</h2>
<p>&quot;nbdkit-tar-filter&quot; is a filter which can read and writes files inside an uncompressed tar file without unpacking the tar file.</p>
<p>The tar file is provided by the underlying plugin. You must tell the filter which entry in the tar file you wish to read and write using the &quot;tar-entry&quot; parameter. &quot;tar-entry&quot; must exactly match the file name in the tar index. Use &quot;tar tf filename.tar&quot; to list the index of a tar file.</p>
<p>This filter will <b>not</b> work directly on compressed tar files. You have to combine it with another filter as shown in the example above.</p>
<p>Use the nbdkit <i>-r</i> flag to open the file readonly. This is the safest option because it guarantees that the tar file will not be modified. Without <i>-r</i> writes will modify the tar file.</p>
<p>The disk image cannot be resized.</p> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>tar-entry=</b>]PATH_INSIDE_TAR</dt> 
<dd>The path of the file inside the tarball to serve. This parameter is required. It must exactly match the name stored in the tarball, so use &quot;tar tf filename.tar&quot;</dd> 
<dt>[<b>tar-limit=</b>]SIZE</dt> 
<dd>When opening the tar file we have to locate the file (&quot;tar-entry&quot;) inside the tarball. Because tar files do not have a central index we must iterate over the tar file to find the entry, and that may be costly (especially with untrusted tar files). In the worst case where &quot;tar-entry&quot; starts near the end of the file we may have to iterate over the whole tar file. If this is a problem you may set &quot;tar-limit&quot; to some smaller value, eg:  <pre> nbdkit -r curl https://example.com/file.tar \
        --filter=tar tar-entry=disk.img \
                     tar-limit=10M
    </pre> <p>which ensures no more than 10 megabytes are read before we give up and reject the tar file (sending an error back to the NBD client).</p> <p>The default is 0 meaning no limit.</p> </dd> 
<dt><b>tar=gtar</b></dt> 
 
<dt><b>tar=</b>/PATH/TO/GTAR</dt> 
<dd>Specify the program name or full path of GNU tar, in case &quot;tar&quot; on $PATH is not GNU tar. This filter requires GNU tar and will not normally work with other tar programs (eg. on FreeBSD).</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-tar-filter.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-tar-filter&quot; first appeared in nbdkit 1.22. It is derived from &quot;nbdkit-tar-plugin&quot; which first appeared in nbdkit 1.2.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-curl-plugin</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-gzip-filter</b>(1), <b>nbdkit-lzip-filter</b>(1), <b>nbdkit-map-filter</b>(1), <b>nbdkit-offset-filter</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-ssh-plugin</b>(1), <b>nbdkit-xz-filter</b>(1), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones.</p>
<p>Based on the virt-v2v OVA importer written by Tomáš Golembiovský.</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
