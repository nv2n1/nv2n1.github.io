---
title: "Test::Nginx(3)"
name: "test-nginx"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-nginx/"
description: "Test::Nginx – Data-driven test scaffold for Nginx C module and Nginx/OpenResty-based libraries and applications"
---

<p>Test::Nginx – Data-driven test scaffold for Nginx C module and Nginx/OpenResty-based libraries and applications</p> <h2>DESCRIPTION</h2>
<p>This distribution provides two testing modules for Nginx C module development:</p>
<dl> 
<dt>•</dt> 
<dd>Test::Nginx::Socket (This is highly recommended.) <p>This library also has the following subclasses:</p> </dd>
</dl> <ul> <li>Test::Nginx::Socket::Lua</li> <li>Test::Nginx::Socket::Lua::Stream</li> <li>Test::Nginx::Socket::Lua::Dgram</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Test::Nginx::LWP (This is obsolete.)</dd>
</dl>
<p>All of them are based on Test::Base.</p>
<p>Usually, Test::Nginx::Socket is preferred because it works on a much lower level and not that fault tolerant like Test::Nginx::LWP.</p>
<p>Also, a lot of connection hang issues (like wrong &quot;r-&gt;main-&gt;count&quot; value in nginx 0.8.x) can only be captured by Test::Nginx::Socket because Perl's LWP::UserAgent client will close the connection itself which will conceal such issues from the testers.</p>
<p>Test::Nginx automatically starts an nginx instance (from the &quot;PATH&quot; env) rooted at t/servroot/ and the default config template makes this nginx instance listen on the port 1984 by default. One can specify a different port number by setting his port number to the &quot;TEST_NGINX_PORT&quot; environment, as in</p>

<pre>    export TEST_NGINX_PORT=1989
</pre> <h2>User Guide</h2>
<p>You can find a comprehensive user guide on this test framework in my upcoming book &quot;Programming OpenResty&quot;:</p>
<p>&lt;https://openresty.gitbooks.io/programming-openresty/content/testing/index.html&gt;</p> <h2>Nginx C modules that use Test::Nginx to drive their test suites</h2>
<dl> 
<dt>ngx_echo</dt> 
<dd>&lt;https://github.com/openresty/echo-nginx-module&gt;</dd> 
<dt>ngx_headers_more</dt> 
<dd>&lt;https://github.com/openresty/headers-more-nginx-module&gt;</dd> 
<dt>ngx_chunkin</dt> 
<dd>&lt;http://wiki.nginx.org/NginxHttpChunkinModule&gt;</dd> 
<dt>ngx_memc</dt> 
<dd>&lt;http://wiki.nginx.org/NginxHttpMemcModule&gt;</dd> 
<dt>ngx_drizzle</dt> 
<dd>&lt;https://github.com/openresty/drizzle-nginx-module&gt;</dd> 
<dt>ngx_rds_json</dt> 
<dd>&lt;https://github.com/openresty/rds-json-nginx-module&gt;</dd> 
<dt>ngx_rds_csv</dt> 
<dd>&lt;https://github.com/openresty/rds-csv-nginx-module&gt;</dd> 
<dt>ngx_xss</dt> 
<dd>&lt;https://github.com/openresty/xss-nginx-module&gt;</dd> 
<dt>ngx_srcache</dt> 
<dd>&lt;https://github.com/openresty/srcache-nginx-module&gt;</dd> 
<dt>ngx_lua</dt> 
<dd>&lt;https://github.com/openresty/lua-nginx-module&gt;</dd> 
<dt>ngx_set_misc</dt> 
<dd>&lt;https://github.com/openresty/set-misc-nginx-module&gt;</dd> 
<dt>ngx_array_var</dt> 
<dd>&lt;https://github.com/openresty/array-var-nginx-module&gt;</dd> 
<dt>ngx_form_input</dt> 
<dd>&lt;https://github.com/calio/form-input-nginx-module&gt;</dd> 
<dt>ngx_iconv</dt> 
<dd>&lt;https://github.com/calio/iconv-nginx-module&gt;</dd> 
<dt>ngx_set_cconv</dt> 
<dd>&lt;https://github.com/liseen/set-cconv-nginx-module&gt;</dd> 
<dt>ngx_postgres</dt> 
<dd>&lt;https://github.com/FRiCKLE/ngx_postgres&gt;</dd> 
<dt>ngx_coolkit</dt> 
<dd>&lt;https://github.com/FRiCKLE/ngx_coolkit&gt;</dd> 
<dt>Naxsi</dt> 
<dd>&lt;https://github.com/nbs-system/naxsi&gt;</dd> 
<dt>ngx_shibboleth</dt> 
<dd>&lt;https://github.com/nginx-shib/nginx-http-shibboleth&gt;</dd>
</dl> <h2>INSTALLATION</h2>
<p>If you have `cpan` installed, you can simply run the command to install this module:</p>

<pre>    sudo cpan Test::Nginx
</pre>
<p>If you want to install from the source code directory directly, you can run</p>

<pre>    sudo cpan .
</pre>
<p>If you prefer <i>cpanm</i> to <i>cpan</i> (like I do!), you can replace &quot;cpan&quot; in the commands above with &quot;cpanm&quot;.</p>
<p>Otherwise you can install this module in the good old way below:</p>

<pre>    perl Makefile.PL
    make
    sudo make install
</pre> <h2>SOURCE REPOSITORY</h2>
<p>This module has a Git repository on Github, which has access for all.</p>
<p>&lt;https://github.com/openresty/test-nginx&gt;</p>
<p>If you want a commit bit, feel free to drop me a line.</p> <h2>DEBIAN PACKAGES</h2>
<p>António P. P. Almeida is maintaining a Debian package for this module in his Debian repository: &lt;http://debian.perusio.net&gt;</p> <h2>Community</h2> <h3>English Mailing List</h3>
<p>The &quot;openresty-en&quot; mailing list is for English speakers: &lt;https://groups.google.com/group/openresty-en&gt;</p> <h3>Chinese Mailing List</h3>
<p>The &quot;openresty&quot; mailing list is for Chinese speakers: &lt;https://groups.google.com/group/openresty&gt;</p> <h2>AUTHORS</h2>
<p>Yichun Zhang (agentzh) &quot;&lt;agentzh@gmail.com&gt;&quot;, OpenResty Inc.</p>
<p>Antoine BONAVITA &quot;&lt;antoine.bonavita@gmail.com&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2009-2025, Yichun Zhang (agentzh) &quot;&lt;agentzh@gmail.com&gt;&quot;, OpenResty Inc.</p>
<p>Copyright (c) 2011-2012, Antoine Bonavita &quot;&lt;antoine.bonavita@gmail.com&gt;&quot;.</p>
<p>This module is licensed under the terms of the BSD license.</p>
<p>Redistribution and use in source and binary forms, with or without modification, are permitted provided that the following conditions are met:</p>
<ul> <li>Redistributions of source code must retain the above copyright notice, this list of conditions and the following disclaimer.</li> <li>Redistributions in binary form must reproduce the above copyright notice, this list of conditions and the following disclaimer in the documentation and/or other materials provided with the distribution.</li> <li>Neither the name of the authors nor the names of its contributors may be used to endorse or promote products derived from this software without specific prior written permission.</li>
</ul>
<p>THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.</p> <h2>SEE ALSO</h2>
<p>Test::Nginx::LWP, Test::Nginx::Socket, Test::Base.</p>
