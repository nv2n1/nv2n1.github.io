---
title: "APR::Request::CGI(3)"
name: "apr-request-cgi"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-request-cgi/"
description: "APR::Request::CGI – wrapper for libapreq2's CGI handle."
---

<p>APR::Request::CGI – wrapper for libapreq2's CGI handle.</p> <h2>SYNOPSIS</h2>
<pre><code>  use APR::Request::CGI;
  my $req = APR::Request::CGI-&gt;handle($pool);</code></pre><h2>DESCRIPTION</h2>
<p>The APR::Request::CGI module provides a constructor for accessing CGI request data associated to a pool via libapreq2.</p>
<p>This manpage documents version 2.17 of the APR::Request::CGI package.</p> <h2>METHODS</h2>
<p>APR::Request::CGI - derived from &quot;APR::Request&quot;.</p> <h3>handle</h3>
<pre>    APR::Request::CGI-&gt;handle($pool)
</pre>
<p>Creates an APR::Request::CGI object. The argument $pool is an APR::Pool object.</p> <h2>SEE ALSO</h2>
<p>APR::Request, APR::Pool.</p> <h2>COPYRIGHT</h2>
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
