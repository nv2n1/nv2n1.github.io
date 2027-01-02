---
title: "Apache2::Upload(3)"
name: "apache2-upload"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apache2-upload/"
description: "Apache2::Upload – Methods for dealing with file uploads."
---

<p>Apache2::Upload – Methods for dealing with file uploads.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Apache2::Upload;
    $req = Apache2::Request-&gt;new($r);
    $upload = $req-&gt;upload("foo");
    $size = $upload-&gt;size;
    # three methods to get at the upload's contents ... slurp, fh, io
    $upload-&gt;slurp($slurp_data);
    read $upload-&gt;fh, $fh_data, $size;
    ok $slurp_data eq $fh_data;
    my $io = $upload-&gt;io;
    print while &lt;$io&gt;;</code></pre><h2>DESCRIPTION</h2>
<p>Apache2::Upload is a new module based on the original package included in Apache2::Request 1.X. Users requiring the upload API must now &quot;use Apache2::Upload&quot;, which adds the &quot;upload&quot; method to Apache2::Request. Apache2::Upload is largely backwards-compatible with the original 1.X API. See the &quot;PORTING from 1.X&quot; section below for a list of known issues.</p>
<p>This manpage documents the Apache2::Upload package.</p> <h2>Apache2::Upload</h2> <h3>name</h3>
<pre>    $upload-&gt;name()
</pre>
<p>The name of the HTML form element which generated the upload.</p> <h3>filename</h3>
<pre>    $upload-&gt;filename()
</pre>
<p>The (client-side) filename as submitted in the HTML form. Note: some agents will submit the file's full pathname, while others may submit just the basename.</p> <h3>fh</h3>
<pre>    $upload-&gt;fh()
</pre>
<p>Creates filehandle reference to the upload's spooled tempfile, which contains the full contents of the upload.</p> <h3>io</h3>
<pre>    $upload-&gt;io()
</pre>
<p>Creates a tied IO handle. This method is a more efficient version of &quot;fh&quot;, but with &quot;io&quot; the handle ref returned is not seekable. It is tied to an APR::Request::Brigade object, so you may use the brigade API on the tied object if you want to manipulate the IO stream (beyond simply reading from it).</p>
<p>The returned reference is actually an object which has &quot;read&quot; and &quot;readline&quot; methods available. However these methods are just syntactic sugar for the underlying &quot;READ&quot; and &quot;READLINE&quot; methods from APR::Request::Brigade.</p>

<pre>    $io = $upload-&gt;io;
    print while $io-&gt;read($_); # equivalent to: tied(*$io)-&gt;READ($_)
</pre>
<p>See READ and READLINE below for additional notes on their usage.</p> <h3>bb</h3>
<pre>    $upload-&gt;bb()
    $upload-&gt;bb($set)
</pre>
<p>Get/set the APR::Brigade which represents the upload's contents.</p> <h3>size</h3>
<pre>    $upload-&gt;size()
</pre>
<p>Returns the size of the upload in bytes.</p> <h3>info</h3>
<pre>    $upload-&gt;info()
    $upload-&gt;info($set)
</pre>
<p>Get/set the additional header information table for the uploaded file. Returns a hash reference tied to the <i>APR::Table</i> class. An optional $table argument can be passed to reassign the upload's internal (apr_table_t) info table to the one $table represents.</p>

<pre>    my $info = $upload-&gt;info;
    while (my($hdr_name, $hdr_value) = each %$info) {
        # ...
    }
    # fetch upload's Content-Type header
    my $type = $upload-&gt;info-&gt;{&quot;Content-type&quot;};
</pre> <h3>type</h3>
<pre>    $upload-&gt;type()
</pre>
<p>Returns the MIME type of the given <i>Apache2::Upload</i> object.</p>

<pre>    my $type = $upload-&gt;type;
    #same as
    my $content_type = $upload-&gt;info-&gt;{&quot;Content-Type&quot;};
    $content_type =~ s/;.*$//ms;
</pre> <h3>link</h3>
<pre>    $upload-&gt;link()
</pre>
<p>To avoid recopying the upload's internal tempfile brigade on a *nix-like system, <i>link</i> will create a hard link to it:</p>

<pre>  my $upload = $req-&gt;upload('foo');
  $upload-&gt;link(&quot;/path/to/newfile&quot;) or
      die sprintf &quot;link from '%s' failed: $!&quot;, $upload-&gt;tempname;
</pre>
<p>Typically the new name must lie on the same device and partition as the brigade's tempfile. If this or any other reason prevents the OS from linking the files, link() will instead copy the temporary file to the specified location.</p> <h3>slurp</h3>
<pre>    $upload-&gt;slurp($contents)
</pre>
<p>Reads the full contents of a file upload into the scalar argument. The return value is the length of the file.</p>

<pre>    my $size = $upload-&gt;slurp($contents);
</pre> <h3>tempname</h3>
<pre>    $upload-&gt;tempname()
</pre>
<p>Provides the name of the spool file.</p>

<pre>    my $tempname = $upload-&gt;tempname;
</pre> <h2>APR::Request::Brigade</h2>
<p>This class is derived from APR::Brigade, providing additional methods for TIEHANDLE, READ and READLINE. To be memory efficient, these methods delete buckets from the brigade as soon as their data is actually read, so you cannot &quot;seek&quot; on handles tied to this class. Such handles have semantics similar to that of a read-only socket.</p> <h3>TIEHANDLE</h3>
<pre>    APR::Request::Brigade-&gt;TIEHANDLE($bb)
</pre>
<p>Creates a copy of the bucket brigade represented by $bb, and blesses that copy into the APR::Request::Brigade class. This provides syntactic sugar for using perl's builtin &quot;read&quot;, &quot;readline&quot;, and &quot;&lt;&gt;&quot; operations on handles tied to this package:</p>

<pre>    use Symbol;
    $fh = gensym;
    tie *$fh, &quot;APR::Request:Brigade&quot;, $bb;
    print while &lt;$fh&gt;;
</pre> <h3>READ</h3>
<pre>    $bb-&gt;READ($contents)
    $bb-&gt;READ($contents, $length)
    $bb-&gt;READ($contents, $length, $offset)
</pre>
<p>Reads data from the brigade $bb into $contents. When omitted $length defaults to -1, which reads the first bucket into $contents. A positive $length will read in $length bytes, or the remainder of the brigade, whichever is greater. $offset represents the index in $context to read the new data.</p> <h3>READLINE</h3>
<pre>    $bb-&gt;READLINE()
</pre>
<p>Returns the first line of data from the bride. Lines are terminated by linefeeds (the '\012' character), but we may eventually use $/ instead.</p> <h2>PORTING from 1.X</h2>
<ul> <li>&quot;$upload-&gt;next()&quot; is no longer available; please use the &quot;APR::Request::Param::Table&quot; API when iterating over upload entries.</li> <li>info($header_name) is replaced by info($set).</li> <li>type() returns only the MIME-type portion of the Content-Type header.</li>
</ul> <h2>SEE ALSO</h2>
<p>APR::Request::Param::Table, APR::Request::Error, Apache2::Request, <b>APR::Table</b>(3)</p> <h2>COPYRIGHT</h2>
<pre>  Licensed to the Apache Software Foundation (ASF) under one or more
  contributor license agreements.  See the NOTICE file distributed with
  this work for additional information regarding copyright ownership.
  The ASF licenses this file to You under the Apache License, Version 2.0
  (the &quot;License&quot;); you may not use this file except in compliance with
  the License.  You may obtain a copy of the License at
      http://www.apache.org/licenses/LICENSE-2.0
  Unless required by applicable law or agreed to in writing, software
  distributed under the License is distributed on an &quot;AS IS&quot; BASIS,
  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
  See the License for the specific language governing permissions and
  limitations under the License.
</pre>
