---
title: "nbdkit-cdi-plugin(1)"
name: "nbdkit-cdi-plugin"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-cdi-plugin/"
description: "nbdkit-cdi-plugin – export a layer from a container image"
---

<p>nbdkit-cdi-plugin – export a layer from a container image</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit cdi [name=]NAME[:TAG|@DIGEST] [layer=N]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;nbdkit-cdi-plugin&quot; (Containerized Data Importer plugin) is a plugin for <b>nbdkit</b>(1) which downloads a container image using <b><a href="/docs/linux/man/1-podman-pull/">podman-pull</a></b>(1) and makes a single layer available over NBD. The plugin is essentially a convenient wrapper around <b><a href="/docs/linux/man/1-podman/">podman</a></b>(1) and <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1) and requires both tools to be installed.</p> <h2>EXAMPLES</h2>
<p>Given a Containerized Data Importer (CDI) registry image containing a VM disk, you can export the whole layer using:</p>

<pre> $ nbdkit cdi quay.io/kubevirt/fedora-cloud-container-disk-demo
</pre>
<p>The layer exported over NBD is a tar file:</p>

<pre> $ nbdcopy nbd://localhost - | file -
 -: POSIX tar archive
</pre>
<p>To export only the VM disk image in this layer, combine this plugin with <b>nbdkit-tar-filter</b>(1). In the example below the file exposed inside the tar archive is a qcow2 image so you can turn it into a raw NBD export of the virtual machine using <b>nbdkit-qcow2dec-filter</b>(1):</p>

<pre> ┌──────────────────────────────────────────┐
 │ fedora-cloud-container-disk-demo layer=0 │
 │ (uncompressed tar file)                  │
 │ ┌──────────────────────────────────────┐ │
 │ │ ./disk/downloaded                    │ │
 │ │ (qcow2 image)                        │ │
 │ └──────────────────────────────────────┘ │
 └──────────────────────────────────────────┘
 $ nbdkit cdi \
         --filter=qcow2dec \
         --filter=tar tar-entry=./disk/downloaded \
         quay.io/kubevirt/fedora-cloud-container-disk-demo \
         --run 'nbdinfo &quot;$uri&quot;'
 export=&quot;&quot;:
     export-size: 4294967296 (4G)
     content: DOS/MBR boot sector
 [...]
</pre> <h2>PARAMETERS</h2>
<dl> 
<dt>[<b>name=</b>]NAME[:TAG|@DIGEST]</dt> 
<dd>The name or URI of the container image. This is passed to <b><a href="/docs/linux/man/1-podman-pull/">podman-pull</a></b>(1). <p>&quot;name=&quot; prefix may be omitted in most cases. See &quot;Magic parameters&quot; in <b>nbdkit</b>(1).</p> </dd> 
<dt><b>layer=</b>N</dt> 
<dd>Export the N'th layer (instead of layer 0).</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>&quot;TMPDIR&quot;</dt> 
<dd>A temporary copy of the layer is created in &quot;TMPDIR&quot;. If this environment variable is not set then <i>/var/tmp</i> is used instead.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>$plugindir</i><i>/nbdkit-cdi-plugin.so</i></dt> 
<dd>The plugin. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $plugindir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-cdi-plugin&quot; first appeared in nbdkit 1.22.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-plugin</b>(3), <b>nbdkit-qcow2dec-filter</b>(1), <b>nbdkit-tar-filter</b>(1), <b><a href="/docs/linux/man/1-podman/">podman</a></b>(1), <b><a href="/docs/linux/man/1-podman-pull/">podman-pull</a></b>(1), <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1), https://github.com/kubevirt/containerized-data-importer/blob/master/doc/image-from-registry.md.</p> <h2>AUTHORS</h2>
<p>Richard W.M. Jones</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
