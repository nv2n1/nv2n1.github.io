---
title: "Test::Nginx::LWP(3)"
name: "test-nginx-lwp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-nginx-lwp/"
description: "Test::Nginx::LWP – LWP-backed test scaffold for the Nginx C modules"
---

<p>Test::Nginx::LWP – LWP-backed test scaffold for the Nginx C modules</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Nginx::LWP;
    plan tests =&gt; $Test::Nginx::LWP::RepeatEach * 2 * blocks();
    run_tests();
    __DATA__
    === TEST 1: sanity
    --- config
        location /echo {
            echo_before_body hello;
            echo world;
        }
    --- request
        GET /echo
    --- response_body
    hello
    world
    --- error_code: 200
    === TEST 2: set Server
    --- config
        location /foo {
            echo hi;
            more_set_headers 'Server: Foo';
        }
    --- request
        GET /foo
    --- response_headers
    Server: Foo
    --- response_body
    hi
    === TEST 3: clear Server
    --- config
        location /foo {
            echo hi;
            more_clear_headers 'Server: ';
        }
    --- request
        GET /foo
    --- response_headers_like
    Server: nginx.*
    --- response_body
    hi
    === TEST 4: set request header at client side and rewrite it
    --- config
        location /foo {
            more_set_input_headers 'X-Foo: howdy';
            echo $http_x_foo;
        }
    --- request
        GET /foo
    --- request_headers
    X-Foo: blah
    --- response_headers
    X-Foo:
    --- response_body
    howdy
    === TEST 3: rewrite content length
    --- config
        location /bar {
            more_set_input_headers 'Content-Length: 2048';
            echo_read_request_body;
            echo_request_body;
        }
    --- request eval
    "POST /bar\n" .
    "a" x 4096
    --- response_body eval
    "a" x 2048
    === TEST 4: timer without explicit reset
    --- config
        location /timer {
            echo_sleep 0.03;
            echo "elapsed $echo_timer_elapsed sec.";
        }
    --- request
        GET /timer
    --- response_body_like
    ^elapsed 0\.0(2[6-9]|3[0-6]) sec\.$
    === TEST 5: small buf (using 2-byte buf)
    --- config
        chunkin on;
        location /main {
            client_body_buffer_size    2;
            echo "body:";
            echo $echo_request_body;
            echo_request_body;
        }
    --- request
    POST /main
    --- start_chunk_delay: 0.01
    --- middle_chunk_delay: 0.01
    --- chunked_body eval
    ["hello", "world"]
    --- error_code: 200
    --- response_body eval
    "body:
    helloworld"</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a test scaffold based on LWP::UserAgent for automated testing in Nginx C module development.</p>
<p>This class inherits from Test::Base, thus bringing all its declarative power to the Nginx C module testing practices.</p>
<p>You need to terminate or kill any Nginx processes before running the test suite if you have changed the Nginx server binary. Normally it's as simple as</p>

<pre>  killall nginx
  PATH=/path/to/your/nginx-with-memc-module:$PATH prove -r t
</pre>
<p>This module will create a temporary server root under t/servroot/ of the current working directory and starts and uses the nginx executable in the PATH environment.</p>
<p>You will often want to look into <i>t/servroot/logs/error.log</i> when things go wrong ;)</p> <h2>Sections supported</h2>
<p>The following sections are supported:</p>
<dl> 
<dt>config</dt> 
 
<dt>http_config</dt> 
 
<dt>request</dt> 
 
<dt>request_headers</dt> 
 
<dt>more_headers</dt> 
 
<dt>response_body</dt> 
 
<dt>response_body_like</dt> 
 
<dt>response_headers</dt> 
 
<dt>response_headers_like</dt> 
 
<dt>error_code</dt> 
 
<dt>chunked_body</dt> 
 
<dt>middle_chunk_delay</dt> 
 
<dt>start_chunk_delay</dt> 

</dl> <h2>Samples</h2>
<p>You'll find live samples in the following Nginx 3rd-party modules:</p>
<dl> 
<dt>ngx_echo</dt> 
<dd>&lt;http://wiki.nginx.org/NginxHttpEchoModule&gt;</dd> 
<dt>ngx_headers_more</dt> 
<dd>&lt;http://wiki.nginx.org/NginxHttpHeadersMoreModule&gt;</dd> 
<dt>ngx_chunkin</dt> 
<dd>&lt;http://wiki.nginx.org/NginxHttpChunkinModule&gt;</dd> 
<dt>ngx_memc</dt> 
<dd>&lt;http://wiki.nginx.org/NginxHttpMemcModule&gt;</dd>
</dl> <h2>SOURCE REPOSITORY</h2>
<p>This module has a Git repository on Github, which has access for all.</p>

<pre>    http://github.com/agentzh/test-nginx
</pre>
<p>If you want a commit bit, feel free to drop me a line.</p> <h2>AUTHOR</h2>
<p>agentzh (章亦春) &quot;&lt;agentzh@gmail.com&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2009-2025, agentzh &quot;&lt;agentzh@gmail.com&gt;&quot;.</p>
<p>This module is licensed under the terms of the BSD license.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of the authors nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p> <h2>SEE ALSO</h2>
<p>Test::Nginx::Socket, Test::Base.</p>
