---
title: "Data::Session::CGISession(3)"
name: "data-session-cgisession"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-session-cgisession/"
description: "Data::Session – A persistent session manager"
---

<p>Data::Session – A persistent session manager</p> <h2>The Design of Data::Session, contrasted with CGI::Session</h2>
<p>For background, read the docs (including the Changes files) and bug reports for both Apache::Session and CGI::Session.</p>
<p>The interface to Data::Session is not quite compatible with that of CGI::Session, hence the new namespace.</p>
<p>The purpose of Data::Session is to be a brand-new alternative to both Apache::Session and CGI::Session.</p> <h2>Aliases for Method Names</h2>
<p>Aliases for method names are not supported.</p>
<p>In CGI::Session, methods <b>etime()</b> and <b>expires()</b> were aliased to <b>expire()</b>. This is not supported in Data::Session.</p>
<p>Data::Session does have an <b>etime()</b> method, &quot;Method: <b>etime()</b>&quot; in Data::Session, which is different.</p>
<p>In CGI::Session, method <b>header()</b> was aliased to <b>http_header()</b>. Only the latter method is supported in Data::Session. See &quot;Method: <b>cookie()</b>&quot; and &quot;Method: http_header([@arg])&quot;.</p>
<p>In CGI::Session, id generators had a method <b>generate_id()</b> aliased to <b>generate()</b>. This is not supported in Data::Session.</p>
<p>In CGI::Session, method <b>param_dataref()</b> was aliased to <b>dataref()</b>. Neither of these methods is supported in Data::Session. If you want to access the session data, use my($hashref) = $session -&gt; session.</p> <h2>Backwards-compatibility</h2>
<p>This topic is sometimes used as a form of coercion, which is unacceptable, and sometimes leads to a crippled design.</p>
<p>So, by design, Data::Session is not <i>exactly</i> backwards-compatible with CGI::Session, but does retain it's major features:</p>
<dl> 
<dt>o Specify the basic operating parameters with new(type =&gt; $string)</dt> 
<dd>This determines the type of session object you wish to create. <p>Default: 'driver:File;id:MD5;serialize:DataDumper'.</p> <p>And specifically, the format of that case-sensitive string is as expected. See &quot;Specifying Session Options&quot; in Data::Session for details.</p> </dd> 
<dt>o Retrieve the session id with the <b>id()</b> method</dt> 
 
<dt>o Set and get parameters with the <b>param()</b> method</dt> 
 
<dt>o Ensure session data is saved to disk with the <b>flush()</b> method</dt> 
<dd>Call this just before your program exits. <p>In particular, as with CGI::Session, persistent environments stop your program exiting in the way you are used to. This matter is discussed in &quot;Trouble with Exiting&quot; in Data::Session.</p> </dd>
</dl> <h2>CGI::Session::ExpireSessions is obsolete</h2>
<p>Instead, consider using scripts/expire.pl, which ships with Data::Session.</p> <h2>Code refs as database handles</h2>
<p>Being able to supply a code ref as the value of the 'dbh' parameter to <b>new()</b> is supported.</p>
<p>This mechanism is used to delay creation of a database handle until it is actually needed, which means if it is not needed it is not created.</p> <h2>Class 'v' Object</h2>
<p>Calling methods on the class is not supported. You must always create an object.</p>
<p>The reason for this is to ensure every method call, without exception, has access to the per-object data supplied by you, or by default, in the call to <b>new()</b>.</p> <h2>The type of the Data::Session object</h2>
<p>Controlling the capabilities of the Data::Session object is determined by the 'type' parameter passed in to new, as Data::Session -&gt; new(type =&gt; $string).</p>
<p>A sample string looks like 'driver:BerkeleyDB;id:SHA1;serialize:DataDumper'.</p>
<p>Abbreviation of component key names ('driver', 'id', 'serialize') is not supported.</p>
<p>Such abbreviations were previously handled by Text::Abbrev. Now, these must be named in full.</p>
<p>The decision to force corresponding class names to lower case is not supported.</p>
<p>Nevertheless, lower-cased input will be accepted. Such input is converted to the case you expect.</p>
<p>This affects the names of various sub-classes. See &quot;ID Generators&quot;, &quot;Serialization Drivers&quot; and &quot;Storage Drivers&quot;.</p>
<p>For example, driver:pg is now driver:Pg, which actually means Data::Session::Driver::Pg, based on the class name DBD::Pg.</p> <h2>Exceptions</h2>
<p>Exceptions are caught with Try::Tiny. Errors cause Data::Session to die.</p>
<p>The only exception to this is the call to <b>new()</b>, which can return undef. In that case, check $Data::Session::errstr.</p> <h2>Global Variables</h2>
<p>Global variables are not supported. This includes:</p>
<dl> 
<dt>o $CGI::Session::Driver::DBI::TABLE_NAME</dt> 
 
<dt>o $CGI::Session::Driver::DBI::*::TABLE_NAME</dt> 
 
<dt>o $CGI::Session::Driver::file::FileName</dt> 
 
<dt>o $CGI::Session::IP_MATCH</dt> 
 
<dt>o $CGI::Session::NAME</dt> 

</dl> <h2>ID Generators</h2>
<p>Id generator classes have been renamed:</p>
<dl> 
<dt>o CGI::Session::ID::incr becomes Data::Session::ID::AutoIncrement</dt> 
 
<dt>o CGI::Session::ID::md5 becomes Data::Session::ID::MD5</dt> 
 
<dt>o CGI::Session::ID::sha becomes Data::Session::ID::SHA1</dt> 
 
<dt>o CGI::Session::ID::sha256 becomes Data::Session::ID::SHA256</dt> 
 
<dt>o CGI::Session::ID::sha512 becomes Data::Session::ID::SHA512</dt> 
 
<dt>o CGI::Session::ID::static becomes Data::Session::ID::Static</dt> 
 
<dt>o CGI::Session::ID::uuid becomes Data::Session::ID::UUID16 or UUID34 or UUID36 or UUD64</dt> 

</dl> <h2>JSON</h2>
<p>Data::Session::Serialize::JSON uses JSON, not JSON::Syck.</p> <h3>Managing Object Attributes</h3>
<p>The light-weight Hash::FieldHash is used to manage object attributes.</p>
<p>So, neither Mouse nor Moose, nor any other such class helper, is used.</p> <h2>Method: <b>cookie()</b></h2>
<p>Forcing the query object to have a cookie method is not supported. You may now use a query class which does not provide a cookie method.</p>
<p>The logic of checking the cookie (if any) first (i.e. before checking for a form field of the same name) is supported.</p>
<p>See &quot;Method: http_header([@arg])&quot;.</p> <h2>Method: http_header([@arg])</h2>
<p>The [] indicate an optional parameter.</p>
<p>Returns a HTTP header. This means it does not print the header. You have to do that, when appropriate.</p>
<p>Forcing the document type to be 'text/html' when calling <b>http_header()</b> is not supported. You must pass in a document type to <b>http_header()</b>, as $session -&gt; http_header('-type' =&gt; 'text/html'), or use the query object's default. Both CGI and CGI::Simple default to 'text/html'.</p>
<p>Data::Session handles the case where the query object does not have a <b>cookie()</b> method.</p>
<p>The @arg parameter, if any, is passed to the query object's <b>header()</b> method, after the cookie parameter, if any.</p> <h2>Method: <b>load()</b></h2>
<p>The new <b>load()</b> takes no parameters.</p> <h2>Method: <b>new()</b></h2>
<p>Excess versions of <b>new()</b> are not supported.</p>
<p>The new <b>new()</b> takes a hash of parameters.</p>
<p>This hash will include all options previously passed in in different parameters to <b>new()</b>, including $dsn, $query, $sid, \%dsn_args and \%session_params.</p> <h2>Name Changes</h2>
<p>Class name changes are discussed in &quot;ID Generators&quot;, &quot;Serialization Drivers&quot; and &quot;Storage Drivers&quot;.</p>
<p>As discussed in &quot;Method: <b>new()</b>&quot; in Data::Session, these name changes are both the result of cleaning up all the options to <b>new()</b>, and because the option names are now also method names.</p>
<dl> 
<dt>o DataColName becomes data_col_name</dt> 
<dd>This is used in the call to <b>new()</b>.</dd> 
<dt>o DataSource becomes data_source</dt> 
<dd>This is used in the call to <b>new()</b>.</dd> 
<dt>o generate_id becomes generate</dt> 
<dd>This is used in various id generator classes, some of which provided generate as an alias.</dd> 
<dt>o Handle becomes dbh</dt> 
<dd>This is used in the call to <b>new()</b>.</dd> 
<dt>o IdColName becomes id_col_name</dt> 
<dd>This is used in the call to <b>new()</b>.</dd> 
<dt>o IDFile becomes id_file</dt> 
<dd>This is used in the call to <b>new()</b>, and in the '... id:AutoIncrement ...' id generator.</dd> 
<dt>o IDIncr becomes id_step</dt> 
<dd>This is used in the call to <b>new()</b>, and in the '... id:AutoIncrement ...' id generator.</dd> 
<dt>o IDInit becomes id_base</dt> 
<dd>This is used in the call to <b>new()</b>, and in the '... id:AutoIncrement ...' id generator.</dd>
</dl> <h2><b>param()</b></h2>
<p>Excess versions of <b>param()</b> will not be supported.</p>
<p>Use param($key =&gt; $value) to set and param($key) to get.</p>
<p><b>param()</b> may be passed a hash, to set several key/value pairs in 1 call.</p> <h2>POD</h2>
<p>All POD has been re-written.</p> <h2>Race Conditions</h2>
<p>The race handling code in CGI::Session::Driver::postgresql has been incorporated into other Data::Session::Driver::* drivers.</p> <h2>Serialization Drivers</h2>
<p>Serializing classes have been renamed:</p>
<dl> 
<dt>o CGI::Session::Serialize::default becomes Data::Session::Serialize::DataDumper</dt> 
 
<dt>o CGI::Session::Serialize::freezethaw becomes Data::Session::Serialize::FreezeThaw</dt> 
 
<dt>o CGI::Session::Serialize::json becomes Data::Session::Serialize::JSON</dt> 
<dd>The latter will use JSON. In the past JSON::Syck was used.</dd> 
<dt>o CGI::Session::Serialize::storable becomes Data::Session::Serialize::Storable</dt> 
 
<dt>o CGI::Session::Serialize::yaml becomes Data::Session::Serialize::YAML</dt> 
<dd>The latter uses YAML::Tiny. In the past either YAML::Syck or YAML was used.</dd>
</dl> <h2>Session ids will be mandatory</h2>
<p>The ability to create a Perl object without a session id is not supported.</p>
<p>Every time a object of type Data::Session is created, it must have an id.</p>
<p>This id is either supplied by the caller, taken from the query object, or one is generated.</p>
<p>See &quot;Specifying an Id&quot; in Data::Session for details.</p> <h2>Session modification</h2>
<p>CGI::Session tracks calls to <b>param()</b> to set a flag if the object is modified, so as to avoid writing the session to disk if nothing has been modified.</p>
<p>This includes checking if setting a param's value to the value it already has.</p>
<p>The behaviour is supported.</p> <h2>Session Parameters</h2>
<p>CGI::Session had these internal object attributes (parameters) not available to the user:</p>
<dl> 
<dt>o _DATA</dt> 
<dd>Hashref: Keys: _SESSION_ATIME, _SESSION_CTIME, _SESSION_ID and _SESSION_REMOTE_ADDR.</dd> 
<dt>o _DSN</dt> 
<dd>Hashref.</dd> 
<dt>o _OBJECTS</dt> 
<dd>Hashref.</dd> 
<dt>o _DRIVER_ARGS</dt> 
<dd>Hashref.</dd> 
<dt>o _CLAIMED_ID</dt> 
<dd>Scalar.</dd> 
<dt>o _STATUS</dt> 
<dd>Scalar (bitmap).</dd> 
<dt>o _QUERY</dt> 
<dd>Scalar.</dd>
</dl>
<p>Data::Session has these internal object attributes (parameters):</p>
<dl> 
<dt>o _SESSION_ATIME</dt> 
<dd>Scalar: Last access time.</dd> 
<dt>o _SESSION_CTIME</dt> 
<dd>Scalar: Creation time.</dd> 
<dt>o _SESSION_ETIME</dt> 
<dd>Scalar: Expiry time.</dd> 
<dt>o _SESSION_ID</dt> 
<dd>Scalar: The id.</dd> 
<dt>o _SESSION_PTIME</dt> 
<dd>Hashref: Expiry times of parameters.</dd>
</dl>
<p>Data::Session stores user data internally in a hashref, and the module reserves keys starting with '_'.</p>
<p>Of course, it has a whole set of methods to manage state.</p> <h2>Session States</h2>
<p>CGI::Session objects can be one of 6 states. Every attempt has been made to simplify this design.</p> <h2>Storage Drivers</h2>
<p>Classes related to DBI/DBD will use DBD::* style names, to help beginners.</p>
<p>Hence (with special cases):</p>
<dl> 
<dt>o CGI::Session::Driver::db_file becomes Data::Session::Driver::BerkeleyDB</dt> 
<dd>The latter no longer uses DB_File.</dd> 
<dt>o CGI::Session::Driver::file becomes Data::Session::Driver::File</dt> 
 
<dt>o CGI::Session::Driver::memcached becomes Data::Session::Driver::Memcached</dt> 
 
<dt>o CGI::Session::Driver::mysql becomes Data::Session::Driver::mysql</dt> 
 
<dt>o CGI::Session::Driver::odbc becomes Data::Session::Driver::ODBC</dt> 
 
<dt>o CGI::Session::Driver::oracle becomes Data::Session::Driver::Oracle</dt> 
 
<dt>o CGI::Session::Driver::postgresql becomes Data::Session::Driver::Pg</dt> 
 
<dt>o CGI::Session::Driver::sqlite becomes Data::Session::Driver::SQLite</dt> 

</dl> <h2>Tests</h2>
<p>All tests have been re-written.</p> <h2>The Version of Perl</h2>
<p>Perl 5 code will be used.</p> <h2>YAML</h2>
<p>Data::Session::Serialize::YAML uses YAML::Tiny, not YAML::Syck or YAML.</p> <h2>Author</h2>
<p>Data::Session was written by Ron Savage <i>&lt;ron@savage.net.au&gt;</i> in 2010.</p>
<p>Home page: &lt;http://savage.net.au/index.html&gt;.</p> <h2>Copyright</h2>
<p>Australian copyright (c) 2010, Ron Savage.</p>

<pre>        All Programs of mine are 'OSI Certified Open Source Software';
        you can redistribute them and/or modify them under the terms of
        The Artistic License, a copy of which is available at:
        http://www.opensource.org/licenses/index.html
</pre>
