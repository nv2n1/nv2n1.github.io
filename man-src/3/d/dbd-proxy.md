---
title: "DBD::Proxy(3)"
name: "dbd-proxy"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbd-proxy/"
description: "DBD::Proxy – A proxy driver for the DBI"
---

<p>DBD::Proxy – A proxy driver for the DBI</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBI;
  $dbh = DBI-&gt;connect("dbi:Proxy:hostname=$host;port=$port;dsn=$db",
                      $user, $passwd);
  # See the DBI module documentation for full details</code></pre><h2>DESCRIPTION</h2>
<p>DBD::Proxy is a Perl module for connecting to a database via a remote DBI driver. See DBD::Gofer for an alternative with different trade-offs.</p>
<p>This is of course not needed for DBI drivers which already support connecting to a remote database, but there are engines which don't offer network connectivity.</p>
<p>Another application is offering database access through a firewall, as the driver offers query based restrictions. For example you can restrict queries to exactly those that are used in a given CGI application.</p>
<p>Speaking of CGI, another application is (or rather, will be) to reduce the database connect/disconnect overhead from CGI scripts by using proxying the connect_cached method. The proxy server will hold the database connections open in a cache. The CGI script then trades the database connect/disconnect overhead for the DBD::Proxy connect/disconnect overhead which is typically much less.</p> <h2>CONNECTING TO THE DATABASE</h2>
<p>Before connecting to a remote database, you must ensure, that a Proxy server is running on the remote machine. There's no default port, so you have to ask your system administrator for the port number. See DBI::ProxyServer for details.</p>
<p>Say, your Proxy server is running on machine &quot;alpha&quot;, port 3334, and you'd like to connect to an ODBC database called &quot;mydb&quot; as user &quot;joe&quot; with password &quot;hello&quot;. When using DBD::ODBC directly, you'd do a</p>

<pre>  $dbh = DBI-&gt;connect(&quot;DBI:ODBC:mydb&quot;, &quot;joe&quot;, &quot;hello&quot;);
</pre>
<p>With DBD::Proxy this becomes</p>

<pre>  $dsn = &quot;DBI:Proxy:hostname=alpha;port=3334;dsn=DBI:ODBC:mydb&quot;;
  $dbh = DBI-&gt;connect($dsn, &quot;joe&quot;, &quot;hello&quot;);
</pre>
<p>You see, this is mainly the same. The DBD::Proxy module will create a connection to the Proxy server on &quot;alpha&quot; which in turn will connect to the ODBC database.</p>
<p>Refer to the DBI documentation on the &quot;connect&quot; method for a way to automatically use DBD::Proxy without having to change your code.</p>
<p>DBD::Proxy's DSN string has the format</p>

<pre>  $dsn = &quot;DBI:Proxy:key1=val1; ... ;keyN=valN;dsn=valDSN&quot;;
</pre>
<p>In other words, it is a collection of key/value pairs. The following keys are recognized:</p>
<dl> 
<dt>hostname</dt> 
 
<dt>port</dt> 
<dd>Hostname and port of the Proxy server; these keys must be present, no defaults. Example:  <pre>    hostname=alpha;port=3334
    </pre> </dd> 
<dt>dsn</dt> 
<dd>The value of this attribute will be used as a dsn name by the Proxy server. Thus it must have the format &quot;DBI:driver:...&quot;, in particular it will contain colons. The <i>dsn</i> value may contain semicolons, hence this key *must* be the last and it's value will be the complete remaining part of the dsn. Example:  <pre>    dsn=DBI:ODBC:mydb
    </pre> </dd> 
<dt>cipher</dt> 
 
<dt>key</dt> 
 
<dt>usercipher</dt> 
 
<dt>userkey</dt> 
<dd>By using these fields you can enable encryption. If you set, for example,  <pre>    cipher=$class;key=$key
    </pre> <p>(note the semicolon) then DBD::Proxy will create a new cipher object by executing</p>  <pre>    $cipherRef = $class-&gt;new(pack(&quot;H*&quot;, $key));
    </pre> <p>and pass this object to the RPC::PlClient module when creating a client. See RPC::PlClient. Example:</p>  <pre>    cipher=IDEA;key=97cd2375efa329aceef2098babdc9721
    </pre> <p>The usercipher/userkey attributes allow you to use two phase encryption: The cipher/key encryption will be used in the login and authorisation phase. Once the client is authorised, he will change to usercipher/userkey encryption. Thus the cipher/key pair is a <b>host</b> based secret, typically less secure than the usercipher/userkey secret and readable by anyone. The usercipher/userkey secret is <b>your</b> private secret.</p> <p>Of course encryption requires an appropriately configured server. See &quot;CONFIGURATION FILE&quot; in DBD::ProxyServer.</p> </dd> 
<dt>debug</dt> 
<dd>Turn on debugging mode</dd> 
<dt>stderr</dt> 
<dd>This attribute will set the corresponding attribute of the RPC::PlClient object, thus logging will not use <b>syslog()</b>, but redirected to stderr. This is the default under Windows.  <pre>    stderr=1
    </pre> </dd> 
<dt>logfile</dt> 
<dd>Similar to the stderr attribute, but output will be redirected to the given file.  <pre>    logfile=/dev/null
    </pre> </dd> 
<dt>RowCacheSize</dt> 
<dd>The DBD::Proxy driver supports this attribute (which is DBI standard, as of DBI 1.02). It's used to reduce network round-trips by fetching multiple rows in one go. The current default value is 20, but this may change.</dd> 
<dt>proxy_no_finish</dt> 
<dd>This attribute can be used to reduce network traffic: If the application is calling $sth-&gt;<b>finish()</b> then the proxy tells the server to finish the remote statement handle. Of course this slows down things quite a lot, but is perfectly good for reducing memory usage with persistent connections. <p>However, if you set the <i>proxy_no_finish</i> attribute to a TRUE value, either in the database handle or in the statement handle, then <b>finish()</b> calls will be suppressed. This is what you want, for example, in small and fast CGI applications.</p> </dd> 
<dt>proxy_quote</dt> 
<dd>This attribute can be used to reduce network traffic: By default calls to $dbh-&gt;<b>quote()</b> are passed to the remote driver. Of course this slows down things quite a lot, but is the safest default behaviour. <p>However, if you set the <i>proxy_quote</i> attribute to the value '&quot;local&quot;' either in the database handle or in the statement handle, and the call to quote has only one parameter, then the local default DBI quote method will be used (which will be faster but may be wrong).</p> </dd>
</dl> <h2>KNOWN ISSUES</h2> <h3>Unproxied method calls</h3>
<p>If a method isn't being proxied, try declaring a stub sub in the appropriate package (DBD::Proxy::db for a dbh method, and DBD::Proxy::st for an sth method). For example:</p>

<pre>    sub DBD::Proxy::db::selectall_arrayref;
</pre>
<p>That will enable selectall_arrayref to be proxied.</p>
<p>Currently many methods aren't explicitly proxied and so you get the DBI's default methods executed on the client.</p>
<p>Some of those methods, like selectall_arrayref, may then call other methods that are proxied (selectall_arrayref calls fetchall_arrayref which calls fetch which is proxied). So things may appear to work but operate more slowly than the could.</p>
<p>This may all change in a later version.</p> <h3>Complex handle attributes</h3>
<p>Sometimes handles are having complex attributes like hash refs or array refs and not simple strings or integers. For example, with DBD::CSV, you would like to write something like</p>

<pre>  $dbh-&gt;{&quot;csv_tables&quot;}-&gt;{&quot;passwd&quot;} =
        { &quot;sep_char&quot; =&gt; &quot;:&quot;, &quot;eol&quot; =&gt; &quot;\n&quot;;
</pre>
<p>The above example would advice the CSV driver to assume the file &quot;passwd&quot; to be in the format of the /etc/passwd file: Colons as separators and a line feed without carriage return as line terminator.</p>
<p>Surprisingly this example doesn't work with the proxy driver. To understand the reasons, you should consider the following: The Perl compiler is executing the above example in two steps:</p>
<dl> 
<dt>1.</dt> 
<dd>The first step is fetching the value of the key &quot;csv_tables&quot; in the handle $dbh. The value returned is complex, a hash ref.</dd> 
<dt>2.</dt> 
<dd>The second step is storing some value (the right hand side of the assignment) as the key &quot;passwd&quot; in the hash ref from step 1.</dd>
</dl>
<p>This becomes a little bit clearer, if we rewrite the above code:</p>

<pre>  $tables = $dbh-&gt;{&quot;csv_tables&quot;};
  $tables-&gt;{&quot;passwd&quot;} = { &quot;sep_char&quot; =&gt; &quot;:&quot;, &quot;eol&quot; =&gt; &quot;\n&quot;;
</pre>
<p>While the examples work fine without the proxy, the fail due to a subtle difference in step 1: By DBI magic, the hash ref $dbh-&gt;{'csv_tables'} is returned from the server to the client. The client creates a local copy. This local copy is the result of step 1. In other words, step 2 modifies a local copy of the hash ref, but not the server's hash ref.</p>
<p>The workaround is storing the modified local copy back to the server:</p>

<pre>  $tables = $dbh-&gt;{&quot;csv_tables&quot;};
  $tables-&gt;{&quot;passwd&quot;} = { &quot;sep_char&quot; =&gt; &quot;:&quot;, &quot;eol&quot; =&gt; &quot;\n&quot;;
  $dbh-&gt;{&quot;csv_tables&quot;} = $tables;
</pre> <h2>SECURITY WARNING</h2>
<p>RPC::PlClient used underneath is not secure due to serializing and deserializing data with Storable module. Use the proxy driver only in trusted environment.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>This module is Copyright (c) 1997, 1998</p>

<pre>    Jochen Wiedmann
    Am Eisteich 9
    72555 Metzingen
    Germany
    Email: joe@ispsoft.de
    Phone: +49 7123 14887
</pre>
<p>The DBD::Proxy module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. In particular permission is granted to Tim Bunce for distributing this as a part of the DBI.</p> <h2>SEE ALSO</h2>
<p>DBI, RPC::PlClient, Storable</p>
