---
title: "Test::Nginx::Socket::Lua(3)"
name: "test-nginx-socket-lua"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-nginx-socket-lua/"
description: "Test::Nginx::Socket::Lua – Socket-backed test scaffold for tests related to ngx_lua"
---

<p>Test::Nginx::Socket::Lua – Socket-backed test scaffold for tests related to ngx_lua</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Nginx::Socket::Lua;
    repeat_each(2);
    plan tests =&gt; repeat_each() * 3 * blocks();
    no_shuffle();
    run_tests();
    __DATA__
    === TEST 1: sanity
    --- config
        location = /t {
            content_by_lua '
                ngx.say("hello world")
            ';
        }
    --- request
        GET /t
    --- response_body
    hello world
    --- error_code: 200
    --- no_error_log
    [error]</code></pre><h2>Description</h2>
<p>This module subclasses Test::Nginx::Socket but adds support specific to tests related to the ngx_lua module.</p>
<p>Right now, it supports system environment variable &quot;TEST_NGINX_INIT_BY_LUA&quot; by which the test runner can inject custom initialization Lua code for &quot;init_by_lua&quot;. For example,</p>

<pre>    export TEST_NGINX_INIT_BY_LUA=&quot;package.path = '$PWD/../lua-resty-core/lib/?.lua;' .. (package.path or '') require 'resty.core'&quot;
</pre> <h2>AUTHOR</h2>
<p>Yichun &quot;agentzh&quot; Zhang (章亦春) &quot;&lt;agentzh@gmail.com&gt;&quot;, OpenResty Inc.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2009-2025, Yichun Zhang &quot;&lt;agentzh@gmail.com&gt;&quot;, OpenResty Inc.</p>
<p>This module is licensed under the terms of the BSD license.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of the authors nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p> <h2>SEE ALSO</h2>
<p>Test::Nginx::Socket, Test::Base.</p>
