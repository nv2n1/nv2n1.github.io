---
title: "App::Sqitch::Engine::mysql(3)"
name: "app-sqitch-engine-mysql"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-engine-mysql/"
description: "App::Sqitch::Engine::mysql – Sqitch MySQL Engine"
---

<p>App::Sqitch::Engine::mysql - Sqitch MySQL Engine</p> <h2>Synopsis</h2>
<pre><code>  my $mysql = App::Sqitch::Engine-&gt;load( engine =&gt; 'mysql' );</code></pre><h2>Description</h2>
<p>App::Sqitch::Engine::mysql provides the MySQL storage engine for Sqitch. It supports MySQL 5.1.0 and higher (best on 5.6.4 and higher), as well as MariaDB 5.3.0 and higher.</p> <h2>Interface</h2> <h3>Instance Methods</h3>
<p><i>&quot;mysql&quot;</i><i></i></p>
<p>Returns a list containing the &quot;mysql&quot; client and options to be passed to it. Used internally when executing scripts. Query parameters in the URI that map to &quot;mysql&quot; client options will be passed to the client, as follows:</p>
<ul> <li>&quot;mysql_compression=1&quot;: &quot;--compress&quot;</li> <li>&quot;mysql_ssl=1&quot;: &quot;--ssl&quot;</li> <li>&quot;mysql_connect_timeout&quot;: &quot;--connect_timeout&quot;</li> <li>&quot;mysql_init_command&quot;: &quot;--init-command&quot;</li> <li>&quot;mysql_socket&quot;: &quot;--socket&quot;</li> <li>&quot;mysql_ssl_client_key&quot;: &quot;--ssl-key&quot;</li> <li>&quot;mysql_ssl_client_cert&quot;: &quot;--ssl-cert&quot;</li> <li>&quot;mysql_ssl_ca_file&quot;: &quot;--ssl-ca&quot;</li> <li>&quot;mysql_ssl_ca_path&quot;: &quot;--ssl-capath&quot;</li> <li>&quot;mysql_ssl_cipher&quot;: &quot;--ssl-cipher&quot;</li>
</ul>
<p><i>&quot;username&quot;</i><i></i></p>
<p><i>&quot;password&quot;</i><i></i></p>
<p>Overrides the methods provided by the target so that, if the target has no username or password, Sqitch looks them up in the <i>/etc/my.cnf</i> and <i>~/.my.cnf</i> files &lt;https://dev.mysql.com/doc/refman/5.7/en/password-security-user.html&gt;. These files must limit access only to the current user (0600). Sqitch will look for a username and password under the &quot;[client]&quot; and &quot;[mysql]&quot; sections, in that order.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
