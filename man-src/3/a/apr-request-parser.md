---
title: "APR::Request::Parser(3)"
name: "apr-request-parser"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-request-parser/"
description: "APR::Request::Parser – wrapper for libapreq2's parser API."
---

<p>APR::Request::Parser – wrapper for libapreq2's parser API.</p> <h2>SYNOPSIS</h2>
<pre><code>  use APR::Request::Parser;</code></pre><h2>DESCRIPTION</h2>
<p>This manpage documents version 2.17 of the APR::Request::Parser package.</p> <h2>METHODS</h2>
<p>APR::Request::Parser</p> <h3>generic</h3>
<pre>    APR::Request::Parser-&gt;generic($pool, $ba, $ct)
    APR::Request::Parser-&gt;generic($pool, $ba, $ct, $blim)
    APR::Request::Parser-&gt;generic($pool, $ba, $ct, $blim, $tdir)
    APR::Request::Parser-&gt;generic($pool, $ba, $ct, $blim, $tdir, $hook)
</pre>
<p>Noop-parser that collects everything into a single, internal parameter. Here $pool is an APR::Pool object, $ba is an APR::BucketAlloc object, and $ct is the Content-Type header of the request. Optionally $blim is the brigade in-memory limit, $tdir is the path to the temporary directory, and $hook is an APR::Request::Hook object.</p> <h3>headers</h3>
<pre>    APR::Request::Parser-&gt;headers($pool, $ba, $ct)
    APR::Request::Parser-&gt;headers($pool, $ba, $ct, $blim)
    APR::Request::Parser-&gt;headers($pool, $ba, $ct, $blim, $tdir)
    APR::Request::Parser-&gt;headers($pool, $ba, $ct, $blim, $tdir, $hook)
</pre>
<p>RFC 822 header parser. Here $pool is an APR::Pool object, $ba is an APR::BucketAlloc object, and $ct is the Content-Type header of the request. Optionally $blim is the brigade in-memory limit, $tdir is the path to the temporary directory, and $hook is an APR::Request::Hook object.</p> <h3>urlencoded</h3>
<pre>    APR::Request::Parser-&gt;urlencoded($pool, $ba, $ct)
    APR::Request::Parser-&gt;urlencoded($pool, $ba, $ct, $blim)
    APR::Request::Parser-&gt;urlencoded($pool, $ba, $ct, $blim, $tdir)
    APR::Request::Parser-&gt;urlencoded($pool, $ba, $ct, $blim, $tdir, $hook)
</pre>
<p>x-www-form-urlencoded parser. Here $pool is an APR::Pool object, $ba is an APR::BucketAlloc object, and $ct is the Content-Type header of the request. Optionally $blim is the brigade in-memory limit, $tdir is the path to the temporary directory, and $hook is an APR::Request::Hook object.</p> <h3>multipart</h3>
<pre>    APR::Request::Parser-&gt;multipart($pool, $ba, $ct)
    APR::Request::Parser-&gt;multipart($pool, $ba, $ct, $blim)
    APR::Request::Parser-&gt;multipart($pool, $ba, $ct, $blim, $tdir)
    APR::Request::Parser-&gt;multipart($pool, $ba, $ct, $blim, $tdir, $hook)
</pre>
<p>Multipart parser. Here $pool is an APR::Pool object, $ba is an APR::BucketAlloc object, and $ct is the Content-Type header of the request. Optionally $blim is the brigade in-memory limit, $tdir is the path to the temporary directory, and $hook is an APR::Request::Hook object.</p> <h3>default</h3>
<pre>    APR::Request::Parser-&gt;default($pool, $ba, $ct)
    APR::Request::Parser-&gt;default($pool, $ba, $ct, $blim)
    APR::Request::Parser-&gt;default($pool, $ba, $ct, $blim, $tdir)
    APR::Request::Parser-&gt;default($pool, $ba, $ct, $blim, $tdir, $hook)
</pre>
<p>Default parser. Here $pool is an APR::Pool object, $ba is an APR::BucketAlloc object, and $ct is the Content-Type header of the request. Optionally $blim is the brigade in-memory limit, $tdir is the path to the temporary directory, and $hook is an APR::Request::Hook object.</p> <h2>SEE ALSO</h2>
<p>APR::Request, APR::Request::Hook</p> <h2>COPYRIGHT</h2>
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
