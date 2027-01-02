---
title: "APR::Request::Magic(3)"
name: "apr-request-magic"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-request-magic/"
description: "APR::Request::Magic – Portable API for working with CGI and modperl scripting"
---

<p>APR::Request::Magic – Portable API for working with CGI and modperl scripting</p> <h2>SYNOPSIS</h2>
<pre><code>    # Be sure PerlOptions +GlobalRequest is set for mp2.
    use APR::Request::Magic;
    $apreq = APR::Request::Magic-&gt;handle;
    @foo   = $apreq-&gt;body("foo");
    $bar   = $apreq-&gt;args("bar");
    $c     = $apreq-&gt;jar("cookiename");</code></pre><h2>DESCRIPTION</h2>
<p>The APR::Request::Magic module provides a cgi/mod_perl portable interface to libapreq2. It is a subclass of APR::Request so all of its methods are available.</p> <h2>APR::Request::Magic</h2> <h3>handle</h3>
<pre>    APR::Request::Magic-&gt;handle()
</pre>
<p>Creates a new APR::Request::Magic object.</p> <h3>$MODE</h3>
<p>Global variable set to the operation mode of this module: either &quot;CGI&quot; or &quot;Apache2&quot;.</p> <h2>SEE ALSO</h2>
<p>APR::Request, APR::Request::CGI, APR::Request::Apache2.</p> <h2>COPYRIGHT</h2>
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
