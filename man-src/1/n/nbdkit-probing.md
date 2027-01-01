---
title: "nbdkit-probing(1)"
name: "nbdkit-probing"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-probing/"
description: "nbdkit-probing – how to probe for nbdkit configuration and plugins"
---

<p>nbdkit-probing – how to probe for nbdkit configuration and plugins</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --version
 nbdkit --dump-config
 nbdkit --short-options
 nbdkit --long-options
 nbdkit PLUGIN --dump-plugin
 nbdkit PLUGIN --version
 nbdkit --filter=FILTER null --version
 nbdkit --filter=FILTER null --dump-plugin</code></pre><h2>DESCRIPTION</h2>
<p>You can query information about nbdkit and available plugins and filters using the nbdkit binary. This can include whether nbdkit is installed, and whether plugins or filters are installed.</p>
<p><i>Note:</i> If you are looking for information about USDT probes, see <b>nbdkit-tracing</b>(3).</p> <h3>Query if nbdkit is installed</h3>
<p>Use this command to see if the nbdkit program is installed:</p>

<pre> nbdkit --version
</pre>
<p>This will fail with an error and non-zero exit code if nbdkit is not installed or not working.</p> <h3>Query basic configuration</h3>
<pre> nbdkit --dump-config
</pre>
<p>lists information about how nbdkit was configured. The most important fields in the output are the name of the directory where nbdkit looks for plugins and the version of nbdkit, eg:</p>

<pre> plugindir=/usr/lib64/nbdkit/plugins
 version=1.20.1
 version_major=1
 version_minor=20
</pre> <h3>Test nbdkit ≥ version</h3>
<p>To test if nbdkit ≥ a particular version is installed, use the <i>--dump-config</i> option and look for the &quot;version_major&quot; and &quot;version_minor&quot; fields:</p>

<pre> $ nbdkit --dump-config | grep ^version_minor
 version_minor=20
 $ major=$( nbdkit --dump-config | grep ^version_major | cut -d= -f2 )
 $ minor=$( nbdkit --dump-config | grep ^version_minor | cut -d= -f2 )
 $ if [ $major -eq 1 ] &amp;&amp; [ $minor -lt 12 ]
   then echo 'nbdkit &gt;= 1.12 is required'; exit 1; fi
</pre>
<p>These fields were first added in nbdkit 1.16.5 and were not present in earlier versions.</p>
<p>You can also probe the minimum version using <b><a href="/docs/linux/man/1-pkg-config/">pkg-config</a></b>(1). See &quot;PKG-CONFIG/PKGCONF&quot; in <b>nbdkit-plugin</b>(3).</p> <h3>Find out if nbdkit implements a command line option</h3>
<p>To test if a specific single letter option (like <i>-D</i>) or long option (like <i>--name</i>) is supported by nbdkit, use:</p>

<pre> nbdkit --short-options | grep -sq '^-D$'
 nbdkit --long-options | grep -sq '^--name$'
</pre> <h3>Query information about a particular plugin</h3>
<pre> nbdkit pluginname --dump-plugin
</pre>
<p>(where <i>pluginname</i> is the name or full path of a plugin) will dump information about that plugin, eg:</p>

<pre> $ nbdkit file --dump-plugin
 path=/usr/lib64/nbdkit/plugins/nbdkit-file-plugin.so
 name=file
 version=1.20.1
 api_version=1
 struct_size=176
 thread_model=serialize_requests
 [etc]
</pre>
<p>Plugins which ship with nbdkit usually have the same version as the corresponding nbdkit binary. The nbdkit binary will always be able to utilize plugins compiled against an older version of the header; however, newer plugins may not be fully supported by an older nbdkit binary (for example, a plugin compiled with &quot;NBDKIT_API_VERSION&quot; of 2 fails to load with an older nbdkit that only knows &quot;NBDKIT_API_VERSION&quot; 1).</p> <h3>Query information about a particular filter</h3>
<p>You can use the <i>--dump-plugin</i> option to dump information about a filter, by using the null plugin with the <i>--filter</i> parameter:</p>

<pre> $ nbdkit null --filter=qcow2dec --dump-plugin
 [...]
 qcow2dec_path=/usr/lib64/nbdkit/filters/nbdkit-qcow2dec-filter.so
 qcow2dec_name=qcow2dec
 qcow2dec_deflate=yes
 qcow2dec_zstd=yes
</pre> <h3>Detect if a plugin is installed</h3>
<p>To find out if a plugin is installed (and working) in the plugin directory, use:</p>

<pre> $ nbdkit foo --version
 nbdkit: error: cannot open plugin 'foo': /usr/lib64/nbdkit/plugins/nbdkit-foo-plugin.so: cannot open shared object file: No such file or directory
 Use 'nbdkit --help' or read the nbdkit(1) manual page for documentation.
</pre>
<p>This will fail with an error and non-zero exit code if the &quot;foo&quot; plugin cannot be loaded.</p>
<p>Note it is better to test for the existence of plugins this way rather than just seeing if the <i>.so</i> file exists, because nbdkit will load the plugin and check that all its dependencies can be satisfied, and also that plugin registration works.</p> <h3>List all plugins in the plugin directory</h3>
<p>You could simply get the plugin directory (from <i>--dump-config</i>) and list all files in this directory called <i>nbdkit-*-plugin.so</i>.</p>
<p>However a better test is to run <i>--dump-plugin</i> (see above) on each one to check that it is working and all of its dependencies are installed. A complete shell script which does this is:</p>

<pre> #!/bin/sh -
 plugindir=`nbdkit --dump-config | grep ^plugindir= | sed 's/[^=]*=//'`
 for f in $plugindir/nbdkit-*-plugin.so; do
     if nbdkit &quot;$f&quot; --version &gt;/dev/null 2&gt;&amp;1; then
         b=`echo &quot;$f&quot; | sed 's,.*/nbdkit-\(.*\)-plugin.so$,\1,'`
         echo &quot;$b ($f)&quot;
     fi
 done
</pre> <h3>Detect if a filter is installed</h3>
<p>To find out if a filter is installed (and working) use <i>--version</i> with the &quot;null&quot; plugin and the name of the filter to test:</p>

<pre> nbdkit --version --filter=foo null
</pre>
<p>This will fail with an error and non-zero exit code if the &quot;foo&quot; filter cannot be loaded.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p>
<p>Richard W.M. Jones</p>
<p>Pino Toscano</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
