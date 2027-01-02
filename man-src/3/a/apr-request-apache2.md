---
title: "APR::Request::Apache2(3)"
name: "apr-request-apache2"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-request-apache2/"
description: "APR::Request::Apache2 – wrapper for a mod_apreq2 handle."
---

<p>APR::Request::Apache2 – wrapper for a mod_apreq2 handle.</p> <h2>SYNOPSIS</h2>
<pre><code>  use APR::Request::Apache2;
  my $req = APR::Request::Apache2-&gt;handle($r);</code></pre><h2>DESCRIPTION</h2>
<p>The APR::Request::Apache2 module provides a constructor for interfacing with the mod_apreq2 Apache module.</p>
<p>This manpage documents version 2.17 of the APR::Request::Apache2 package.</p> <h2>METHODS</h2>
<p>APR::Request::Apache2 - derived from &quot;APR::Request&quot;.</p> <h3>handle</h3>
<pre>    APR::Request::Apache2-&gt;handle($r)
</pre>
<p>Creates an APR::Request::Apache2 object. The argument $r is an Apache2::RequestRec object (from mod_perl2).</p> <h2>SEE ALSO</h2>
<p>APR::Request, Apache2::RequestRec.</p> <h2>COPYRIGHT</h2>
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
