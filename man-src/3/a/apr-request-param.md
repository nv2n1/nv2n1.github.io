---
title: "APR::Request::Param(3)"
name: "apr-request-param"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-request-param/"
description: "APR::Request::Param – wrapper for libapreq2's param API."
---

<p>APR::Request::Param – wrapper for libapreq2's param API.</p> <h2>SYNOPSIS</h2>
<pre><code>  use APR::Request::Param;
  $arg1 = $req-&gt;args('alpha');
  $body = $req-&gt;body;
  $body-&gt;param_class("APR::Request::Param");
  ok $_-&gt;isa("APR::Request::Param") for values %$body;
  @uploads = grep {$_-&gt;upload} values %$body;
  $param = $body-&gt;get('beta');
  $param-&gt;upload_slurp(my $content);</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;APR::Request::Param&quot; module provides base methods for interfacing with libapreq2's param API. It also provides a few utility functions and constants.</p>
<p>This manpage documents version 2.17 of the APR::Request::Param, APR::Request::Brigade, and APR::Request::Brigade::IO packages.</p> <h2>OVERLOADS</h2>
<p>APR::Request::Param</p> <h3>&quot;&quot;</h3>
<pre>    &quot;$param&quot;
</pre>
<p>The double-quote interpolation operator maps to APR::Request::Param::value().</p> <h2>METHODS</h2>
<p>APR::Request::Param</p> <h3>name</h3>
<pre>    $param-&gt;name()
</pre>
<p>Returns the param's name. This attribute cannot be modified.</p> <h3>value</h3>
<pre>    $param-&gt;value()
</pre>
<p>Returns the param's value. This attribute cannot be modified.</p> <h3>is_tainted</h3>
<pre>    $param-&gt;is_tainted()
    $param-&gt;is_tainted($set)
</pre>
<p>Get/set the param's internal tainted flag. Note: if the param's charset is APREQ_CHARSET_UTF8 (8), this also activates the SvUTF8_on flag during calls to <b>name()</b> and/or <b>value()</b>.</p>

<pre>    $tainted = $param-&gt;is_tainted;
    $param-&gt;is_tainted(0);
    ok $param-&gt;is_tainted == 0;
</pre> <h3>charset</h3>
<pre>    $param-&gt;charset()
    $param-&gt;charset($set)
</pre>
<p>Get/set the param's internal charset. The charset is a number between 0 and 255; the current recognized values are</p>
<dl> 
<dt>0 APREQ_CHARSET_ASCII (7-bit us-ascii)</dt> 
 
<dt>1 APREQ_CHARSET_LATIN1 (8-bit iso-8859-1)</dt> 
 
<dt>2 APREQ_CHARSET_CP1252 (8-bit Windows-1252)</dt> 
 
<dt>8 APREQ_CHARSET_UTF8 (utf8 encoded Unicode)</dt> 

</dl>
<p>See is_tainted above for info about how APREQ_CHARSET_UTF8 relates to perl's UTF-8 flag.</p>

<pre>    $charset = $param-&gt;charset;
    $param-&gt;charset(2);
    ok $param-&gt;charset == 2;
</pre> <h3>make</h3>
<pre>    APR::Request::Param-&gt;make($pool, $name, $value)
</pre>
<p>Fast XS param constructor.</p> <h3>info</h3>
<pre>    $param-&gt;info()
    $param-&gt;info($set)
</pre>
<p>Get/set the APR::Table headers for this param.</p> <h3>upload</h3>
<pre>    $param-&gt;upload()
    $param-&gt;upload($set)
</pre>
<p>Get/set the APR::Brigade file-upload content for this param.</p> <h3>upload_filename</h3>
<pre>    $param-&gt;upload_filename()
</pre>
<p>Returns the client-side filename associated with this param.</p> <h3>upload_link</h3>
<pre>    $param-&gt;upload_link($path)
</pre>
<p>Links the file-upload content with the local file named $path. Creates a hard-link if the spoolfile's (see upload_tempname) temporary directory is on the same device as $path; otherwise this writes a copy.</p> <h3>upload_slurp</h3>
<pre>    $param-&gt;upload_slurp($data)
</pre>
<p>Reads the entire file-upload content into $data.</p> <h3>upload_size</h3>
<pre>    $param-&gt;upload_size()
</pre>
<p>Returns the size of the param's file-upload content.</p> <h3>upload_type</h3>
<pre>    $param-&gt;upload_type()
</pre>
<p>Returns the MIME-type of the param's file-upload content.</p> <h3>upload_tempname</h3>
<pre>    $param-&gt;upload_tempname()
</pre>
<p>Returns the name of the local spoolfile for this param.</p> <h3>upload_io</h3>
<pre>    $param-&gt;upload_io()
</pre>
<p>Returns an APR::Request::Brigade::IO object, which can be treated as a non-seekable IO stream.</p> <h3>upload_fh</h3>
<pre>    $param-&gt;upload_fh()
</pre>
<p>Returns a seekable filehandle representing the file-upload content.</p> <h2>METHODS</h2>
<p>APR::Request::Brigade</p>
<p>This class is derived from APR::Brigade, providing additional methods for TIEHANDLE, READ and READLINE. To be memory efficient, these methods delete buckets from the brigade as soon as their data is actually read, so you cannot &quot;seek&quot; on handles tied to this class. Such handles have semantics similar to that of a read-only socket.</p> <h3>new, TIEHANDLE</h3>
<pre>    APR::Request::Brigade-&gt;TIEHANDLE($bb)
</pre>
<p>Creates a copy of the bucket brigade represented by $bb, and blesses that copy into the APR::Request::Brigade class. This provides syntactic sugar for using perl's builtin &quot;read&quot;, &quot;readline&quot;, and &quot;&lt;&gt;&quot; operations on handles tied to this package:</p>

<pre>    use Symbol;
    $fh = gensym;
    tie *$fh, &quot;APR::Request::Brigade&quot;, $bb;
    print while &lt;$fh&gt;;
</pre> <h3>READ</h3>
<pre>    $bb-&gt;READ($contents)
    $bb-&gt;READ($contents, $length)
    $bb-&gt;READ($contents, $length, $offset)
</pre>
<p>Reads data from the brigade $bb into $contents. When omitted $length defaults to -1, which reads the first bucket into $contents. A positive $length will read in $length bytes, or the remainder of the brigade, whichever is greater. $offset represents the index in $context to read the new data.</p> <h3>READLINE</h3>
<pre>    $bb-&gt;READLINE()
</pre>
<p>Returns the first line of data from the bride. Lines are terminated by linefeeds (the '\012' character), but we may eventually use $/ instead.</p> <h2>METHODS</h2>
<p>APR::Request::Brigade::IO</p> <h3>read</h3>
<p>OO interface to APR::Request::Brigade::READ.</p> <h3>readline</h3>
<p>OO interface to APR::Request::Brigade::READLINE.</p> <h2>SEE ALSO</h2>
<p>APR::Request, APR::Table, APR::Brigade.</p> <h2>COPYRIGHT</h2>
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
