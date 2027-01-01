---
title: "nbdkit-exportname-filter(1)"
name: "nbdkit-exportname-filter"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbdkit-exportname-filter/"
description: "nbdkit-exportname-filter – adjust export names between client and plugin"
---

<p>nbdkit-exportname-filter – adjust export names between client and plugin</p> <h2>SYNOPSIS</h2>
<pre><code> nbdkit --filter=exportname plugin [default-export=NAME]
  [exportname-list=MODE] [exportname-strict=true] [exportname=NAME]...
  [exportdesc=DESC]</code></pre><h2>DESCRIPTION</h2>
<p>Some plugins (such as <b>nbdkit-file-plugin</b>(1) and filters (such as <b>nbdkit-ext2-filter</b>(1) are able to serve different content based on the export name requested by the client. The NBD protocol allows a server to advertise the set of export names it is serving. However, the list advertised (or absent) from the plugin may not always match what you want an actual client to see. This filter can be used to alter the advertised list, as well as configuring which export should be treated as the default when the client requests the empty string (&quot;&quot;) as an export name.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>default-export=</b>NAME</dt> 
<dd>When the client requests the default export name (&quot;&quot;), request the export &quot;NAME&quot; from the underlying plugin instead of relying on the plugin's choice of default export. Setting NAME to the empty string has the same effect as omitting this parameter.</dd> 
<dt><b>exportname-list=keep</b></dt> 
 
<dt><b>exportname-list=error</b></dt> 
 
<dt><b>exportname-list=empty</b></dt> 
 
<dt><b>exportname-list=defaultonly</b></dt> 
 
<dt><b>exportname-list=explicit</b></dt> 
<dd>This parameter determines which exports are advertised to a guest that requests a listing via &quot;NBD_OPT_LIST&quot;. The default mode is &quot;keep&quot; to advertise whatever the underlying plugin reports. Mode &quot;error&quot; causes clients to see an error rather than an export list. Mode &quot;empty&quot; returns an empty list. Mode &quot;defaultonly&quot; returns a list that contains only the canonical name of the default export. Mode &quot;explicit&quot; returns only the exports set by &quot;exportname=&quot;. Note that the list of advertised exports need not reflect reality: an advertised name may be rejected, or a client may connect to an export name that was not advertised, but learned through other means.</dd> 
<dt><b>exportname-strict=false</b></dt> 
 
<dt><b>exportname-strict=true</b></dt> 
<dd>Normally, a client can pass whatever export name it wants, regardless of whether that name is advertised. But setting this parameter to true will cause the connection to fail if a client requests an export name that was not included via an <b>exportname=</b> parameter. At this time, it is not possible to restrict a client to exports advertised by the plugin without repeating that list via <b>exportname</b>; this technical limitation may be lifted in the future.</dd> 
<dt><b>exportname=</b>NAME</dt> 
<dd>This parameter adds &quot;NAME&quot; to the list of advertised exports; it may be set multiple times.</dd> 
<dt><b>exportdesc=keep</b></dt> 
 
<dt><b>exportdesc=none</b></dt> 
 
<dt><b>exportdesc=fixed:</b>STRING</dt> 
 
<dt><b>exportdesc=script:</b>SCRIPT</dt> 
<dd>The &quot;exportdesc&quot; parameter controls what optional descriptions are sent alongside an export name. If set to &quot;keep&quot; (the default), descriptions are determined by the plugin. If set to &quot;none&quot;, descriptions from the plugin are ignored (useful if you are worried about a potential information leak). If set to &quot;fixed:STRING&quot;, the same fixed string description is offered for every export. If set to &quot;script:SCRIPT&quot;, this filter executes script with $name set to the export to be described, and uses the output of that command as the description.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Suppose that the directory /path/to/dir contains permanent files named file1, file2, and file3. The following commands show various ways to alter the use of export names while serving that directory:</p>
<p>Allow a client requesting &quot;&quot; to get the contents of file2, rather than an error:</p>

<pre> nbdkit --filter=exportname file dir=/path/to/dir default-export=file2
</pre>
<p>Do not advertise any exports; a client must know in advance what export names to try:</p>

<pre> nbdkit --filter=exportname file dir=/path/to/dir exportname-list=empty
</pre>
<p>Allow clients to connect to file1 and file3, but not file2:</p>

<pre> nbdkit --filter=exportname file dir=/path/to/dir \
   exportname-list=explicit exportname-strict=true \
   exportname=file1 exportname=file3
</pre>
<p>Offer ls(3) long descriptions alongside each export name:</p>

<pre> nbdkit --filter=exportname file dir=/path/to/dir \
   exportdesc=script:'ls -l /path/to/dir/&quot;$name&quot;'
</pre> <h2>FILES</h2>
<dl> 
<dt><i>$filterdir</i><i>/nbdkit-exportname-filter.so</i></dt> 
<dd>The filter. <p>Use &quot;nbdkit --dump-config&quot; to find the location of $filterdir.</p> </dd>
</dl> <h2>VERSION</h2>
<p>&quot;nbdkit-exportname-filter&quot; first appeared in nbdkit 1.24.</p> <h2>SEE ALSO</h2>
<p><b>nbdkit</b>(1), <b>nbdkit-filter</b>(3), <b>nbdkit-ext2-filter</b>(1), <b>nbdkit-extentlist-filter</b>(1), <b>nbdkit-fua-filter</b>(1), <b>nbdkit-nocache-filter</b>(1), <b>nbdkit-noparallel-filter</b>(1), <b>nbdkit-nozero-filter</b>(1), <b>nbdkit-file-plugin</b>(1), <b>nbdkit-info-plugin</b>(1).</p> <h2>AUTHORS</h2>
<p>Eric Blake</p> <h2>COPYRIGHT</h2>
<p>Copyright Red Hat</p> <h2>LICENSE</h2>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of Red Hat nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY RED HAT AND CONTRIBUTORS ''AS IS'' AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL RED HAT OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p>
