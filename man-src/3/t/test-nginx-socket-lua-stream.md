---
title: "Test::Nginx::Socket::Lua::Stream(3)"
name: "test-nginx-socket-lua-stream"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-nginx-socket-lua-stream/"
description: "Test::Nginx::Socket::Lua::Stream – Subclass of Test::Nginx::Socket::Lua to test NGINX stream modules"
---

<p>Test::Nginx::Socket::Lua::Stream – Subclass of Test::Nginx::Socket::Lua to test NGINX stream modules</p> <h2>SYNOPSIS</h2>
<pre><code>    === TEST 1: simple test for ngx_stream_echo_module
    --- stream_server_config
    echo "Hello, stream echo!";
    --- stream_response
    Hello, stream echo!
    --- no_error_log
    [error]
    [alert]</code></pre><h2>Description</h2>
<p>This module subclasses Test::Nginx::Socket::Lua to provide handy abstractions for testing NGINX stream-typed modules like ngx_stream_echo_module.</p>
<p>By default, the stream server listens on the port number N + 1 where N is the value of the environment &quot;TEST_NGINX_SERVER_PORT&quot; or &quot;TEST_NGINX_PORT&quot; (both default to 1984). One can explicitly specify the default stream server's listening port via the &quot;TEST_NGINX_STREAM_PORT&quot; environment.</p> <h2>Sections supported</h2>
<p>All the existing sections of Test::Nginx::Socket::Lua are automatically inherited.</p>
<p>The following new test sections are supported:</p> <h3>stream_config</h3>
<p>Specifies custom content in the default &quot;stream {}&quot; configuration block.</p> <h3>stream_server_config</h3>
<p>Specifies custom content in the default &quot;server {}&quot; configuration block (inside &quot;stream {}&quot;) in <i>nginx.conf</i>.</p>
<p>For example,</p>

<pre>    --- stream_server_config
    echo &quot;hello&quot;;
</pre>
<p>will generate something like below in <i>nginx.conf</i>:</p>

<pre>    stream {
        server {
            listen 1985;
            echo &quot;Hello, stream echo!&quot;;
        }
    }
</pre> <h3>stream_server_config2</h3>
<p>Specifies a second stream server which listens on the port used by the first default server plus one.</p> <h3>stream_server_config3</h3>
<p>Specifies a third stream server which listens on the port used by the first default server plus two.</p> <h3>stream_request</h3>
<p>Specifies the request data sent to the first default stream server (defined by &quot;stream_server_config&quot;.</p> <h3>stream_request2</h3>
<p>Specifies the request data sent to the second default stream server (defined by &quot;stream_server_config2&quot;.</p> <h3>stream_request3</h3>
<p>Specifies the request data sent to the third default stream server (defined by &quot;stream_server_config3&quot;.</p> <h3>stream_response</h3>
<p>Specifies expected response content sent from the default stream servers. For example,</p>

<pre>    === TEST 1: simple echo
    --- stream_server_config
    echo &quot;Hello, stream echo!&quot;;
    --- stream_response
    Hello, stream echo!
</pre>
<p>When multiple default stream servers are specified (i.e., via &quot;stream_server_config2&quot; and &quot;stream_server_config3&quot;, the responses from all these stream servers are concatenated together in the order of their specifications.</p> <h3>stream_response_like</h3>
<p>Specifies the regex pattern used to test the response data from the default stream servers.</p> <h3>log_stream_response</h3>
<p>Print out the stream response to the nginx error log with the &quot;info&quot; level instead of sending it out to the stream client directly.</p> <h2>AUTHOR</h2>
<p>Yichun &quot;agentzh&quot; Zhang (章亦春) &quot;&lt;agentzh@gmail.com&gt;&quot;, OpenResty Inc.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2009-2025, Yichun Zhang &quot;&lt;agentzh@gmail.com&gt;&quot;, OpenResty Inc.</p>
<p>This module is licensed under the terms of the BSD license.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of the authors nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p> <h2>SEE ALSO</h2>
<p>Test::Nginx::Socket::Lua, Test::Base.</p>
