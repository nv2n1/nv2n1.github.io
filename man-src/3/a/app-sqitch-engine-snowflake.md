---
title: "App::Sqitch::Engine::snowflake(3)"
name: "app-sqitch-engine-snowflake"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-engine-snowflake/"
description: "App::Sqitch::Engine::snowflake – Sqitch Snowflake Engine"
---

<p>App::Sqitch::Engine::snowflake - Sqitch Snowflake Engine</p> <h2>Synopsis</h2>
<pre><code>  my $snowflake = App::Sqitch::Engine-&gt;load( engine =&gt; 'snowflake' );</code></pre><h2>Description</h2>
<p>App::Sqitch::Engine::snowflake provides the Snowflake storage engine for Sqitch.</p> <h2>Interface</h2> <h3>Attributes</h3>
<p><i>&quot;uri&quot;</i><i></i></p>
<p>Returns the Snowflake database URI name. It starts with the URI for the target and builds out missing parts. Sqitch looks for the host name in this order:</p>
<dl> 
<dt>1.</dt> 
<dd>In the host name of the target URI. If that host name does not end in &quot;snowflakecomputing.com&quot;, Sqitch appends it. This lets Snowflake URLs just reference the Snowflake account name or the account name and region in URLs.</dd> 
<dt>2.</dt> 
<dd>In the $SNOWSQL_HOST environment variable (Deprecated by Snowflake).</dd> 
<dt>3.</dt> 
<dd>By concatenating the account name and region, if available, from the $SNOWSQL_ACCOUNT environment variable or &quot;connections.accountname&quot; setting in the SnowSQL configuration file &lt;https://docs.snowflake.com/en/user-guide/snowsql-start.html#configuring-default-connection-settings&gt;, the $SNOWSQL_REGION or &quot;connections.region&quot; setting in the SnowSQL configuration file &lt;https://docs.snowflake.com/en/user-guide/snowsql-start.html#configuring-default-connection-settings&gt;, and &quot;snowflakecomputing.com&quot;. Note that Snowflake has deprecated $SNOWSQL_REGION and &quot;connections.region&quot;, and will be removed in a future version. Append the region name and cloud platform name to the account name, instead.</dd>
</dl>
<p>The database name is determined by the following methods:</p>
<dl> 
<dt>1.</dt> 
<dd>The path par t of the database URI.</dd> 
<dt>2.</dt> 
<dd>The $SNOWSQL_DATABASE environment variable.</dd> 
<dt>3.</dt> 
<dd>In the &quot;connections.dbname&quot; setting in the SnowSQL configuration file &lt;https://docs.snowflake.com/en/user-guide/snowsql-start.html#configuring-default-connection-settings&gt;.</dd> 
<dt>4.</dt> 
<dd>If sqitch finds no value in the above places, it falls back on the system username.</dd>
</dl>
<p>Other attributes of the URI are set from the &quot;account&quot;, &quot;username&quot; and &quot;password&quot; attributes documented below.</p>
<p><i>&quot;account&quot;</i><i></i></p>
<p>Returns the Snowflake account name, or an exception if none can be determined. Sqitch looks for the account code in this order:</p>
<dl> 
<dt>1.</dt> 
<dd>In the host name of the target URI.</dd> 
<dt>2.</dt> 
<dd>In the $SNOWSQL_ACCOUNT environment variable.</dd> 
<dt>3.</dt> 
<dd>In the &quot;connections.accountname&quot; setting in the SnowSQL configuration file &lt;https://docs.snowflake.com/en/user-guide/snowsql-start.html#configuring-default-connection-settings&gt;.</dd>
</dl>
<p><i>username</i></p>
<p>Returns the snowflake user name. Sqitch looks for the user name in this order:</p>
<dl> 
<dt>1.</dt> 
<dd>In the $SQITCH_USERNAME environment variable.</dd> 
<dt>2.</dt> 
<dd>In the target URI.</dd> 
<dt>3.</dt> 
<dd>In the $SNOWSQL_USER environment variable.</dd> 
<dt>4.</dt> 
<dd>In the &quot;connections.username&quot; variable from the SnowSQL config file &lt;https://docs.snowflake.com/en/user-guide/snowsql-config.html#snowsql-config-file&gt;.</dd> 
<dt>5.</dt> 
<dd>The system username.</dd>
</dl>
<p><i>password</i></p>
<p>Returns the snowflake password. Sqitch looks for the password in this order:</p>
<dl> 
<dt>1.</dt> 
<dd>In the $SQITCH_PASSWORD environment variable.</dd> 
<dt>2.</dt> 
<dd>In the target URI.</dd> 
<dt>3.</dt> 
<dd>In the $SNOWSQL_PWD environment variable.</dd> 
<dt>4.</dt> 
<dd>In the &quot;connections.password&quot; variable from the SnowSQL config file &lt;https://docs.snowflake.com/en/user-guide/snowsql-config.html#snowsql-config-file&gt;.</dd>
</dl>
<p><i>&quot;warehouse&quot;</i><i></i></p>
<p>Returns the warehouse to use for all connections. This value will be available to all Snowflake change scripts as the &amp;warehouse variable. Sqitch looks for the warehouse in this order:</p>
<dl> 
<dt>1.</dt> 
<dd>In the &quot;warehouse&quot; query parameter of the target URI</dd> 
<dt>2.</dt> 
<dd>In the $SNOWSQL_WAREHOUSE environment variable.</dd> 
<dt>3.</dt> 
<dd>In the &quot;connections.warehousename&quot; variable from the SnowSQL config file &lt;https://docs.snowflake.com/en/user-guide/snowsql-config.html#snowsql-config-file&gt;.</dd> 
<dt>4.</dt> 
<dd>If none of the above are found, it falls back on the hard-coded value &quot;sqitch&quot;.</dd>
</dl>
<p><i>&quot;role&quot;</i><i></i></p>
<p>Returns the role to use for all connections. Sqitch looks for the role in this order:</p>
<dl> 
<dt>1.</dt> 
<dd>In the &quot;role&quot; query parameter of the target URI</dd> 
<dt>2.</dt> 
<dd>In the $SNOWSQL_ROLE environment variable.</dd> 
<dt>3.</dt> 
<dd>In the &quot;connections.rolename&quot; variable from the SnowSQL config file &lt;https://docs.snowflake.com/en/user-guide/snowsql-config.html#snowsql-config-file&gt;.</dd> 
<dt>4.</dt> 
<dd>If none of the above are found, no role will be set.</dd>
</dl> <h3>Instance Methods</h3>
<p><i>&quot;initialized&quot;</i><i></i></p>

<pre>  $snowflake-&gt;initialize unless $snowflake-&gt;initialized;
</pre>
<p>Returns true if the database has been initialized for Sqitch, and false if it has not.</p>
<p><i>&quot;initialize&quot;</i><i></i></p>

<pre>  $snowflake-&gt;initialize;
</pre>
<p>Initializes a database for Sqitch by installing the Sqitch registry schema.</p>
<p><i>&quot;snowsql&quot;</i><i></i></p>
<p>Returns a list containing the &quot;snowsql&quot; client and options to be passed to it. Used internally when executing scripts.</p> <h2>Author</h2>
<p>David E. Wheeler &lt;david@justatheory.com&gt;</p> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
