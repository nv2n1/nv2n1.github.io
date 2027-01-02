---
title: "APR::Request::Hook(3)"
name: "apr-request-hook"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-request-hook/"
description: "APR::Request::Hook – wrapper for libapreq2's hook API."
---

<p>APR::Request::Hook – wrapper for libapreq2's hook API.</p> <h2>SYNOPSIS</h2>
<pre><code>  use APR::Request::Hook;</code></pre><h2>DESCRIPTION</h2>
<p>This manpage documents version 2.17 of the APR::Request::Hook package.</p> <h2>METHODS</h2>
<p>APR::Request::Hook</p> <h3>disable_uploads</h3>
<pre>    APR::Request::Hook-&gt;disable_uploads($pool)
    APR::Request::Hook-&gt;disable_uploads($pool, $next)
</pre>
<p>Hook which returns APREQ_ERROR_GENERAL if a file upload field is detected. $pool is an APR::Pool object; $next (if present) is the next APR::Request::Hook in the chain.</p> <h3>apr_xml_parser</h3>
<pre>    APR::Request::Hook-&gt;apr_xml_parser($pool)
    APR::Request::Hook-&gt;apr_xml_parser($pool, $next)
</pre>
<p>Xml parser hook. $pool is an APR::Pool object; $next (if present) is the next APR::Request::Hook in the chain.</p> <h3>discard_brigade</h3>
<pre>    APR::Request::Hook-&gt;discard_brigade($pool)
    APR::Request::Hook-&gt;discard_brigade($pool, $next)
</pre>
<p>Hook which discards the brigade it receives from the parser. $pool is an APR::Pool object; $next (if present) is the next APR::Request::Hook in the chain.</p> <h2>SEE ALSO</h2>
<p>APR::Request, APR::Request::Parser</p> <h2>COPYRIGHT</h2>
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
