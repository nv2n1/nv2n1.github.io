---
title: "APR::Request::Error(3)"
name: "apr-request-error"
section: "3"
letter: "a"
url: "/docs/linux/man/3-apr-request-error/"
description: "APR::Request::Error – wrapper for libapreq2's error API."
---

<p>APR::Request::Error – wrapper for libapreq2's error API.</p> <h2>SYNOPSIS</h2>
<pre><code>  use APR::Request::Error;</code></pre><h2>DESCRIPTION</h2>
<p>This manpage documents version 2.17 of the APR::Request::Error package.</p> <h2>SUBROUTINES</h2>
<p>APR::Request::Error - derived from &quot;APR::Request&quot; and &quot;APR::Error&quot;.</p> <h3>strerror</h3>
<pre>    strerror($status)
</pre>
<p>Returns the apreq error string associated with a numeric $status code.</p> <h2>ERROR CONSTANTS</h2> <h3>GENERAL</h3>
<p>Internal apreq error</p> <h3>TAINTED</h3>
<p>Attempt to perform unsafe action with tainted data</p> <h3>BADDATA</h3>
<p>Malformed input data</p> <h3>BADCHAR</h3>
<p>Invalid character</p> <h3>BADSEQ</h3>
<p>Invalid byte sequence</p> <h3>BADATTR</h3>
<p>Unrecognized attribute</p> <h3>BADHEADER</h3>
<p>Malformed header string</p> <h3>NODATA</h3>
<p>Missing input data</p> <h3>NOTOKEN</h3>
<p>Expected token not present</p> <h3>NOATTR</h3>
<p>Missing attribute</p> <h3>NOHEADER</h3>
<p>Missing header</p> <h3>NOPARSER</h3>
<p>Missing parser</p> <h3>MISMATCH</h3>
<p>Conflicting information</p> <h3>OVERLIMIT</h3>
<p>Exceeds configured maximum limit</p> <h3>NOTEMPTY</h3>
<p>Setting already configured</p> <h2>SEE ALSO</h2>
<p>APR::Request, APR::Error</p> <h2>COPYRIGHT</h2>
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
