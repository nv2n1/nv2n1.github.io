---
title: "APR::Request(3)"
name: "apr-request"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-request/"
description: "APR::Request – wrapper for libapreq2's module/handle API."
---

<p>APR::Request – wrapper for libapreq2's module/handle API.</p> <h2>SYNOPSIS</h2>
<pre><code>  use APR::Request;
  $req = APR::Request::Custom-&gt;handle($pool,
                                      "foo=arg1&amp;bar=arg2",
                                      "apache=quux",
                                       $parser, 1e6, $bb);
  $param = $req-&gt;param("foo");
  $cookie = $req-&gt;jar("apache");</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;APR::Request&quot; module provides the base methods for interfacing with libapreq2's module API. It also provides a few utility functions and constants.</p>
<p>This manpage documents version 2.17 of the APR::Request, APR::Request::Custom, APR::Request::Cookie::Table, and APR::Request::Param::Table packages.</p> <h2>METHODS</h2>
<p>APR::Request::Custom - derived from APR::Request.</p> <h3>handle</h3>
<pre>    APR::Request::Custom-&gt;handle($pool,
                                 $query_string,
                                 $cookie_header,
                                 $parser,
                                 $read_limit,
                                 $brigade)
</pre>
<p>Creates a new APR::Request::Custom object. The $query_string and $cookie_headers are immediately parsed into the &quot;args&quot; and &quot;jar&quot; tables. The $parser is an APR::Request::Parser object which is invoked when fetching &quot;body&quot; entries from the $brigade. The $read_limit represents the maximum number of bytes this handle may feed into the parser.</p> <h2>METHODS</h2>
<p>APR::Request</p> <h3>pool</h3>
<pre>    $req-&gt;pool()
</pre>
<p>Returns the APR::Pool object associated to this handle.</p> <h3>bucket_alloc</h3>
<pre>    $req-&gt;bucket_alloc()
</pre>
<p>Returns the APR::BucketAlloc object associated to this handle.</p> <h3>jar_status</h3>
<pre>    $req-&gt;jar_status()
</pre>
<p>Returns the final status code of the handle's cookie header parser.</p> <h3>args_status</h3>
<pre>    $req-&gt;args_status()
</pre>
<p>Returns the final status code of the handle's query-string parser.</p> <h3>body_status</h3>
<pre>    $req-&gt;body_status()
</pre>
<p>Returns the final status code of the handle's body parser.</p> <h3>param_status</h3>
<pre>    $req-&gt;param_status()
</pre>
<p>Returns &quot;($req-&gt;args_status, $req-&gt;body_status)&quot; in list context; otherwise returns &quot;$req-&gt;args_status || $req-&gt;body_status&quot;.</p> <h3>parse</h3>
<pre>    $req-&gt;parse()
</pre>
<p>Parses the jar, args, and body tables. Returns &quot;$req-&gt;jar_status, $req-&gt;args_status, $req-&gt;body_status&quot;.</p>

<pre>    @status = $req-&gt;parse;
    ok @status == 3;
    ok $status[0] == $req-&gt;jar_status;
    ok $status[1] == $req-&gt;args_status;
    ok $status[2] == $req-&gt;body_status;
</pre> <h3>jar</h3>
<pre>    $req-&gt;jar()
    $req-&gt;jar($key)
</pre>
<p>With no arguments, this method returns a tied APR::Request::Cookie::Table object (or undef if the &quot;Cookie&quot; header is absent) in scalar context, or the names (in order, with repetitions) of all the parsed cookies.</p>
<p>With the $key argument, in scalar context this method fetches the first matching cookie. In list context it returns all matching cookies. The returned cookies are the values as they appeared in the incoming Cookie header.</p>
<p><b>jar()</b> will throw an APR::Request::Error object whenever <b>jar_status()</b> is non-zero and the return value is potentially invalid (eg &quot;scalar $req-&gt;jar($key)&quot; will not die if the desired cookie was successfully parsed).</p>

<pre>    $jar = $req-&gt;jar;
    @cookie_names = $req-&gt;jar;
    ok $jar-&gt;isa(&quot;APR::Request::Cookie::Table&quot;);
    ok shift @cookie_names eq $_ for keys %$jar;
    $cookie = $req-&gt;jar(&quot;apache&quot;);
    @cookies = $req-&gt;jar(&quot;apache&quot;);
</pre> <h3>args</h3>
<pre>    $req-&gt;args()
    $req-&gt;args($key)
</pre>
<p>With no arguments, this method returns a tied APR::Request::Param::Table object (or undef if the query string is absent) in scalar context, or the names (in order, with repetitions) of all the parsed query-string arguments.</p>
<p>With the $key argument, in scalar context this method fetches the first matching query-string arg. In list context it returns all matching args.</p>
<p><b>args()</b> will throw an APR::Request::Error object whenever <b>args_status()</b> is non-zero and the return value is potentially invalid (eg &quot;scalar $req-&gt;args($key)&quot; will not die if the desired query argument was successfully parsed).</p>

<pre>   $args = $req-&gt;args;
   @arg_names = $req-&gt;args;
   ok $args-&gt;isa(&quot;APR::Request::Param::Table&quot;);
   ok shift @arg_names eq $_ for keys %$args;
   $foo = $req-&gt;args(&quot;foo&quot;);
   @bar = $req-&gt;args(&quot;bar&quot;);
</pre> <h3>body</h3>
<pre>    $req-&gt;body()
    $req-&gt;body($key)
</pre>
<p>With no arguments, this method returns a tied APR::Request::Param::Table object (or undef if the request body is absent) in scalar context, or the names (in order, with repetitions) of all the parsed cookies.</p>
<p>With the $key argument, in scalar context this method fetches the first matching body param. In list context it returns all matching body params.</p>
<p><b>body()</b> will throw an APR::Request::Error object whenever <b>body_status()</b> is non-zero and the return value is potentially invalid (eg &quot;scalar $req-&gt;body($key)&quot; will not die if the desired body param was successfully parsed).</p>

<pre>    $body = $req-&gt;body;
    @body_names = $req-&gt;body;
    ok $body-&gt;isa(&quot;APR::Request::Param::Table&quot;);
    ok shift @body_names eq $_ for keys %$body;
    $alpha = $req-&gt;body(&quot;alpha&quot;);
    @beta = $req-&gt;body(&quot;beta&quot;);
</pre> <h3>param</h3>
<pre>    $req-&gt;param()
    $req-&gt;param($key)
</pre>
<p>With no arguments, this method returns a tied APR::Request::Param::Table object (or undef, if the query string and request body are absent) in scalar context, or the names (in order, with repetitions) of all the incoming (args + body) params.</p>
<p>With the $key argument, in scalar context this method fetches the first matching param. In list context it returns all matching params.</p>
<p><b>param()</b> will throw an APR::Request::Error object whenever <b>param_status()</b> is non-zero and the return value is potentially invalid (eg &quot;scalar $req-&gt;param($key)&quot; will not die if the desired param was successfully parsed).</p>

<pre>    $param = $req-&gt;param;
    @param_names = $req-&gt;param;
    ok $param-&gt;isa(&quot;APR::Request::Param::Table&quot;);
    ok shift @param_names eq $_ for keys %$param;
    $foo = $req-&gt;param(&quot;foo&quot;);
    @foo = $req-&gt;param(&quot;foo&quot;);
</pre> <h3>upload</h3>
<pre>    $req-&gt;upload()
    $req-&gt;upload($key)
</pre>
<p>With no arguments, this method returns a tied APR::Request::Param::Table object (or undef if the request body is absent) in scalar context (whose entries are APR::Request::Param objects), or the names (in order, with repetitions) of all the incoming uploads.</p>
<p>With the $key argument, in scalar context this method fetches the first matching upload. In list context it returns all matching uploads. The return values are APR::Request::Param objects.</p>
<p><b>upload()</b> will throw an APR::Request::Error object whenever <b>body_status()</b> is non-zero.</p>

<pre>    $uploads = $req-&gt;upload;
    @upload_names = $req-&gt;upload;
    ok $uploads-&gt;isa(&quot;APR::Request::Param::Table&quot;);
    ok shift @upload_names eq $_ for keys %$uploads;
    ok $_-&gt;upload for values %$uploads;
    $up = $req-&gt;upload(&quot;beta&quot;);
    @ups = $req-&gt;upload(&quot;beta&quot;);
    ok $_-&gt;isa(&quot;APR::Request::Param&quot;) for $up, @ups;
    ok $_-&gt;upload for $up, @ups;
</pre> <h3>read_limit</h3>
<pre>    $req-&gt;read_limit()
    $req-&gt;read_limit($set)
</pre>
<p>Get/set the read limit, which controls the total amount of bytes that can be fed to the current parser.</p> <h3>brigade_limit</h3>
<pre>    $req-&gt;brigade_limit()
    $req-&gt;brigade_limit($set)
</pre>
<p>Get/set the brigade_limit for the current parser. This limit determines how many bytes of a file upload that the parser may spool into main memory. Uploads exceeding this limit are written directly to disk.</p> <h3>temp_dir</h3>
<pre>    $req-&gt;temp_dir()
    $req-&gt;temp_dir($set)
</pre>
<p>Get/set the spool directory for uploads which exceed the configured brigade_limit.</p> <h3>disable_uploads</h3>
<pre>    $req-&gt;disable_uploads()
</pre>
<p>Engage the disable_uploads hook for this request.</p> <h3>upload_hook</h3>
<pre>    $req-&gt;upload_hook($callback)
</pre>
<p>Add an upload hook callback for this request. The arguments to the $callback sub are ($upload, $new_data).</p> <h3>import</h3>
<p>Exports a list of subs into the caller's package.</p> <h2>SUBROUTINES</h2>
<p>APR::Request</p> <h3>encode</h3>
<pre>    encode($string)
</pre>
<p>Exportable sub which returns the url-encoded form of $string.</p> <h3>decode</h3>
<pre>    decode($string)
</pre>
<p>Exportable sub which returns the url-decoded form of $string.</p> <h2>SUBCLASSING</h2>
<p>APR::Request</p>
<p>If the instances of your subclass are hash references then you can actually inherit from APR::Request as long as the APR::Request object is stored in an attribute called &quot;r&quot; or &quot;_r&quot;. (The APR::Request class effectively does the delegation for you automagically, as long as it knows where to find the APR::Request object to delegate to.) For example:</p>

<pre>        package MySubClass;
        use APR::Request::Custom;
        our @ISA = qw(APR::Request);
        sub new {
            my($class, @args) = @_;
            return bless { r =&gt; APR::Request::Custom-&gt;handle(@args) }, $class;
        }
</pre> <h2>METHODS</h2>
<pre>  APR::Request::Cookie::Table - read-only version of APR::Table.
</pre>
<p>Tables in this class normally arise from calls to APR::Request::jar().</p> <h3>cookie_class</h3>
<pre>    $table-&gt;cookie_class()
    $table-&gt;cookie_class($set)
</pre>
<p>Get/set the class each table element is blessed into during a get or FETCH call. If defined, the class must be derived from APR::Request::Cookie. When called with $set, it returns the $table. Otherwise it returns the name of the current class, or undef if no cookie class is defined.</p> <h3>get</h3>
<pre>    $table-&gt;get($key)
</pre>
<p>Same as FETCH.</p> <h3>FETCH</h3>
<pre>    $table-&gt;FETCH($key)
</pre>
<p>In scalar context, this returns the first value matching $key (note: see NEXTKEY for additional notes). The match is always case-insensitive. In list context, this returns all matching values. Note: the type of the return values depends on the table's current cookie_class.</p> <h3>EXISTS</h3>
<p>Synonym for &quot;defined&quot;; these tables are not allowed to contain undefined values. Since these are constant tables, they don't autovivify either.</p> <h3>FIRSTKEY</h3>
<pre>    $table-&gt;FIRSTKEY()
</pre>
<p>Returns the first key in the table.</p> <h3>NEXTKEY</h3>
<pre>    $table-&gt;NEXTKEY()
</pre>
<p>Returns the next key in the table. For perl 5.8+, if the key is multivalued, a subsequent FETCH on this key will return the corresponding value, until either NEXTKEY or FIRSTKEY is invoked again. For perl 5.6, FETCH always returns the first value.</p> <h3>do</h3>
<pre>    $table-&gt;do($callback, @keys)
</pre>
<p>Same as APR::Table::do; iterates over the table calling $callback-&gt;($key, $value) for each matching @keys. If @keys is empty, this iterates over the entire table.</p>
<p>Note: The type of $value inserted into the callback depends on the table's current cookie_class.</p> <h2>METHODS</h2>
<p>APR::Request::Param::Table</p> <h3>param_class</h3>
<pre>    $table-&gt;param_class()
    $table-&gt;param_class($set)
</pre>
<p>Get/set the class each table element is blessed into during a &quot;get&quot; or &quot;FETCH&quot; call. If defined, the class must be derived from APR::Request::Param. When called with $set, it returns the $table. Otherwise it returns the name of the current class, or undef if no param class is defined.</p> <h3>get</h3>
<pre>    $table-&gt;get($key)
</pre>
<p>Same as FETCH.</p> <h3>FETCH</h3>
<pre>    $table-&gt;FETCH($key)
</pre>
<p>In scalar context, this returns the first value matching $key (see NEXTKEY for additional notes on this). The match is always case-insensitive. In list context, this returns all matching values. Note: the type of the return values depends on the table's current param_class.</p> <h3>EXISTS</h3>
<p>Synonym for &quot;defined&quot;; these tables are not allowed to contain undefined values. Since these are constant tables, they don't autovivify either.</p> <h3>NEXTKEY</h3>
<pre>    $table-&gt;NEXTKEY()
</pre>
<p>Returns the next key in the table. For perl 5.8+, if the key is multivalued, a subsequent FETCH on this key will return the corresponding value, until either NEXTKEY or FIRSTKEY is invoked again. For perl 5.6, FETCH always returns the first value.</p> <h3>FIRSTKEY</h3>
<pre>    $table-&gt;FIRSTKEY()
</pre>
<p>Returns the first key in the table.</p> <h3>do</h3>
<pre>    $table-&gt;do($callback, @keys)
</pre>
<p>Same as APR::Table::do; iterates over the table calling $callback-&gt;($key, $value) for each matching @keys. If @keys is empty, this iterates over the entire table.</p>
<p>Note: The type of $value inserted into the callback depends on the table's current value_class.</p> <h2>SEE ALSO</h2>
<p>APR::Request::Error, APR::Request::Param, APR::Request::Cookie, APR::Request::Parser</p> <h2>COPYRIGHT</h2>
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
