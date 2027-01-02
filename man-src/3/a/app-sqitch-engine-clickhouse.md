---
title: "App::Sqitch::Engine::clickhouse(3)"
name: "app-sqitch-engine-clickhouse"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-engine-clickhouse/"
description: "App::Sqitch::Engine::clickhouse – Sqitch ClickHouse Engine"
---

<p>App::Sqitch::Engine::clickhouse - Sqitch ClickHouse Engine</p> <h2>Synopsis</h2>
<pre><code>  my $clickhouse = App::Sqitch::Engine-&gt;load( engine =&gt; 'clickhouse' );</code></pre><h2>Description</h2>
<p>App::Sqitch::Engine::clickhouse provides the ClickHouse storage engine for Sqitch. It supports ClickHouse v25.8 and higher.</p> <h2>Interface</h2> <h3>Instance Methods</h3>
<p><i>&quot;cli&quot;</i><i></i></p>
<p>Returns a list containing the &quot;clickhouse&quot; client and options to be passed to it. Used internally when executing scripts. Query parameters &lt;https://github.com/clickHouse/clickhouse-odbc&gt; in the URI that map to &quot;clickhouse&quot; client options will be passed to the client, as follows:</p>
<ul> <li>&quot;SSLMode&quot;: &quot;--secure&quot; <p>Assume that TLS is required in the client if SSLMode is set.</p> </li> <li>&quot;NativePort&quot;: &quot;--port&quot; <p>Sqitch-specific parameter for the client port. Required because the ODBC driver uses the HTTP ports (8123 or 8443 with &quot;SSLMode&quot;) while the ClickHouse CLI uses the Native Protocol port (9000 or 9440 with &quot;SSLMode&quot;). Use this option to specify an alternative port for the CLI. See Network Ports &lt;https://clickhouse.com/docs/guides/sre/network-ports&gt; for additional information.</p> </li>
</ul>
<p><i>&quot;username&quot;</i><i></i></p>
<p><i>&quot;password&quot;</i><i></i></p>
<p>Overrides the methods provided by the target so that, if the target has no username or password, Sqitch can look them up in a configuration file (although it does not yet do so).</p>
<p><i>&quot;uri&quot;</i><i></i></p>
<p>Returns the URI used to connect to the database. It modifies the URI as follows:</p>
<dl> 
<dt>hostname</dt> 
<dd>If the host name is not set, sets it from the $CLICKHOUSE_HOSTNAME environment variable or the hostname read from the ClickHouse configuration file.</dd> 
<dt>port</dt> 
<dd>If the port is not set but the configuration file specifies port 9440, assume the HTTP port should also be secure and set it to 8443.</dd> 
<dt>database</dt> 
<dd>If the database name is not set, sets it from the &quot;database&quot; parameter read from the ClickHouse configuration file.</dd> 
<dt>query</dt> 
<dd>Sets ODBC query parameters &lt;https://github.com/clickHouse/clickhouse-odbc&gt; based on the &quot;$.openSSL.client&quot; parameters from the ClickHouse configuration file as follows:</dd>
</dl> <dl> 
<dt>&quot;privateKeyFile&quot;: &quot;PrivateKeyFile&quot;</dt> 
<dd>Path to private key file. Raises an error if both are set and not the same value.</dd> 
<dt>&quot;certificateFile&quot;: &quot;CertificateFile&quot;</dt> 
<dd>Path to certificate file. Raises an error if both are set and not the same value.</dd> 
<dt>&quot;caConfig&quot;: &quot;CALocation&quot;</dt> 
<dd>Path to the file or directory containing the CA/root certificates. Raises an error if both are set and not the same value.</dd> 
<dt>&quot;secure&quot;, &quot;port&quot;, &quot;host&quot;, &quot;verificationMode&quot;: &quot;SSLMode&quot;</dt> 
<dd>Sets the ODBC &quot;SSLMode&quot; parameter to &quot;require&quot; when the &quot;secure&quot; parameter from the configuration file is true or the port is 9440, or the host name from the configuration file or the target ends in &quot;.clickhouse.cloud&quot;. If none of those are true but &quot;verificationMode&quot; is set, set the &quot;SSLMode&quot; query parameters as follows:  <pre>   verificationMode | SSLMode
  ------------------|-----------
   none             | [not set]
   relaxed          | allow
   strict           | require
   once             | require
    </pre> </dd>
</dl>  <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
