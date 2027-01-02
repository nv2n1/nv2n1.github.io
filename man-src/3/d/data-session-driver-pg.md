---
title: "Data::Session::Driver::Pg(3)"
name: "data-session-driver-pg"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session-driver-pg/"
description: "Data::Session::Driver::Pg – A persistent session manager"
---

<p>Data::Session::Driver::Pg – A persistent session manager</p> <h2>Synopsis</h2>
<pre><code>See Data::Session for details.</code></pre><h2>Description</h2>
<p>Data::Session::Driver::Pg allows Data::Session to manipulate sessions via DBD::Pg.</p>
<p>To use this module do both of these:</p>
<dl> 
<dt>o Specify a driver of type Pg, as Data::Session -&gt; new(type =&gt; 'driver:Pg ...')</dt> 
 
<dt>o Specify a database handle as Data::Session -&gt; new(dbh =&gt; $dbh) or a data source as Data::Session -&gt; new(data_source =&gt; $string)</dt> 

</dl> <h2>Case-sensitive Options</h2>
<p>See &quot;Case-sensitive Options&quot; in Data::Session for important information.</p> <h2>Method: <b>new()</b></h2>
<p>Creates a new object of type Data::Session::Driver::Pg.</p>
<p>&quot;new()&quot; takes a hash of key/value pairs, some of which might mandatory. Further, some combinations might be mandatory.</p>
<p>The keys are listed here in alphabetical order.</p>
<p>They are lower-case because they are (also) method names, meaning they can be called to set or get the value at any time.</p>
<dl> 
<dt>o data_col_name =&gt; $string</dt> 
<dd>Specifes the name of the column in the sessions table which holds the session data. <p>This key is normally passed in as Data::Session -&gt; new(data_col_name =&gt; $string).</p> <p>Default: 'a_session'.</p> <p>This key is optional.</p> </dd> 
<dt>o data_source =&gt; $string</dt> 
<dd>Specifies the data source (as used by DBI -&gt; connect($data_source, $username, $password, $data_source_attr) ) to obtain a database handle. <p>This key is normally passed in as Data::Session -&gt; new(data_source =&gt; $string).</p> <p>Default: ''.</p> <p>This key is optional, as long as a value is supplied for 'dbh'.</p> </dd> 
<dt>o data_source_attr =&gt; $hashref</dt> 
<dd>Specifies the attributes (as used by DBI -&gt; connect($data_source, $username, $password, $data_source_attr) ) to obtain a database handle. <p>This key is normally passed in as Data::Session -&gt; new(data_source_attr =&gt; $hashref).</p> <p>Default: {AutoCommit =&gt; 1, PrintError =&gt; 0, RaiseError =&gt; 1}.</p> <p>This key is optional.</p> </dd> 
<dt>o dbh =&gt; $dbh</dt> 
<dd>Specifies the database handle to use to access the sessions table. <p>This key is normally passed in as Data::Session -&gt; new(dbh =&gt; $dbh).</p> <p>If not specified, this module will use the values of these keys to obtain a database handle:</p> </dd>
</dl> <dl> 
<dt>o data_source</dt> 
 
<dt>o data_source_attr</dt> 
 
<dt>o username</dt> 
 
<dt>o password</dt> 

</dl> <p>Default: ''.</p>
<p>This key is optional.</p> <dl> 
<dt>o host =&gt; $string</dt> 
<dd>Not used.</dd> 
<dt>o id_col_name =&gt; $string</dt> 
<dd>Specifes the name of the column in the sessions table which holds the session id. <p>This key is normally passed in as Data::Session -&gt; new(id_col_name =&gt; $string).</p> <p>Default: 'id'.</p> <p>This key is optional.</p> </dd> 
<dt>o password =&gt; $string</dt> 
<dd>Specifies the password (as used by DBI -&gt; connect($data_source, $username, $password, $data_source_attr) ) to obtain a database handle. <p>This key is normally passed in as Data::Session -&gt; new(password =&gt; $string).</p> <p>Default: ''.</p> <p>This key is optional.</p> </dd> 
<dt>o pg_bytea =&gt; $boolean</dt> 
<dd>Specifies (if pg_bytea =&gt; 1) that the a_session column in the sessions table is of type bytea. <p>This key is normally passed in as Data::Session -&gt; new(pg_bytea =&gt; $boolean).</p> <p>If both 'pg_bytea' and 'pg_text' are set to 1, 'pg_text' is forced to be 0.</p> <p>If both 'pg_bytea' and 'pg_text' are set to 0, 'pg_bytea' is forced to be 1.</p> </dd> 
<dt>o pg_text =&gt; $boolean</dt> 
<dd>Specifies (if pg_text =&gt; 1) that the a_session column in the sessions table is of type text. <p>This key is normally passed in as Data::Session -&gt; new(pg_text =&gt; $boolean).</p> </dd> 
<dt>o port =&gt; $string</dt> 
<dd>Not used.</dd> 
<dt>o socket =&gt; $string</dt> 
<dd>Not used.</dd> 
<dt>o table_name =&gt; $string</dt> 
<dd>Specifes the name of the sessions table. <p>This key is normally passed in as Data::Session -&gt; new(table_name =&gt; $string).</p> <p>Default: 'sessions'.</p> <p>This key is optional.</p> </dd> 
<dt>o username =&gt; $string</dt> 
<dd>Specifies the username (as used by DBI -&gt; connect($data_source, $username, $password, $data_source_attr) ) to obtain a database handle. <p>This key is normally passed in as Data::Session -&gt; new(username =&gt; $string).</p> <p>Default: ''.</p> <p>This key is optional.</p> </dd> 
<dt>o verbose =&gt; $integer</dt> 
<dd>Print to STDERR more or less information. <p>This key is normally passed in as Data::Session -&gt; new(verbose =&gt; $integer).</p> <p>Typical values are 0, 1 and 2.</p> <p>This key is optional.</p> </dd>
</dl> <h2>Method: remove($id)</h2>
<p>Deletes from storage the session identified by $id, or dies if it can't.</p>
<p>Returns 1.</p> <h2>Method: retrieve($id)</h2>
<p>Retrieve from storage the session identified by $id, or dies if it can't.</p>
<p>Returns the session.</p>
<p>This is a frozen session. This value must be thawed by calling the appropriate serialization driver's <b>thaw()</b> method.</p>
<p>Data::Session calls the right <b>thaw()</b> automatically.</p> <h2>Method: store($id =&gt; $data)</h2>
<p>Writes to storage the session identified by $id, together with its data $data, or dies if it can't.</p>
<p>$dbh -&gt; selectall_arrayref is used, and the table is not locked.</p>
<p>Returns 1.</p> <h2>Method: <b>traverse()</b></h2>
<p>Retrieves all ids from the sessions table, and for each id calls the supplied subroutine with the id as the only parameter.</p>
<p>Returns 1.</p> <h2>Support</h2>
<p>Log a bug on RT: &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Session&gt;.</p> <h2>Author</h2>
<p>Data::Session was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2010.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2010, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Artistic License, a copy of which is available at:
        http://www.opensource.org/licenses/index.html
</pre>
