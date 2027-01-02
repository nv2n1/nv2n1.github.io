---
title: "Alzabo::Driver(3)"
name: "alzabo-driver"
section: "3"
letter: "a"
url: "/docs/linux/man/3-alzabo-driver/"
description: "Alzabo::Driver – Alzabo base class for RDBMS drivers"
---

<p>Alzabo::Driver – Alzabo base class for RDBMS drivers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Alzabo::Driver;
  my $driver = Alzabo::Driver-&gt;new( rdbms =&gt; 'MySQL',
                                    schema =&gt; $schema );</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for all Alzabo::Driver modules. To instantiate a driver call this class's &quot;new()&quot; method. See SUBCLASSING Alzabo::Driver for information on how to make a driver for the RDBMS of your choice.</p>
<p>This class throws several, exceptions, one of which, &quot;Alzabo::Exception::Driver&quot;, has additional methods not present in other exception classes. See &quot;Alzabo::Exception::Driver METHODS&quot; for a description of these methods.</p> <h2>METHODS</h2> <h3>available</h3>
<p>Returns a list of names representing the available &quot;Alzabo::Driver&quot; subclasses. Any one of these names would be appropriate as the &quot;rdbms&quot; parameter for the &quot;Alzabo::Driver-&gt;new&quot; method.</p> <h3>new</h3>
<p>The constructor takes the following parameters:</p>
<ul> <li>rdbms =&gt; $rdbms_name <p>The name of the RDBMS being used.</p> </li> <li>schema =&gt; &quot;Alzabo::Schema&quot; object</li>
</ul>
<p>It returns a new &quot;Alzabo::Driver&quot; object of the appropriate subclass.</p>
<p>Throws: &quot;Alzabo::Exception::Eval&quot;</p> <h3>tables</h3>
<p>Returns a list of strings containing the names of the tables in the database. See the &quot;DBI&quot; documentation of the &quot;DBI-&gt;tables&quot; method for more details.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>handle ($optional_dbh)</h3>
<p>This method takes one optional parameter, a connected DBI handle. If this is given, then this handle is the new handle for the driver.</p>
<p>It returns the active database handle.</p>
<p>Throws: &quot;Alzabo::Exception::Params&quot;</p> <h3>Data Retrieval methods</h3>
<p>Some of these methods return lists of data (the &quot;rows&quot;, &quot;rows_hashref&quot;, and &quot;column&quot; methods). With large result sets, this can use a lot memory as these lists are created in memory before being returned to the caller. To avoid this, it may be desirable to use the functionality provided by the &quot;Alzabo::DriverStatement&quot; class, which allows you to fetch results one row at a time.</p>
<p>These methods all accept the following parameters:</p>
<ul> <li>sql =&gt; $sql_string</li> <li>bind =&gt; $bind_value or \@bind_values</li> <li>limit =&gt; [ $max, optional $offset ] (optional) <p>The $offset defaults to 0.</p> <p>This parameter has no effect for the methods that return only one row. For the others, it causes the drivers to skip $offset rows and then return only $max rows. This is useful if the RDBMS being used does not support &quot;LIMIT&quot; clauses.</p> </li>
</ul> <h3>rows</h3>
<p>Returns an array of array references containing the data requested.</p> <h3>rows_hashref</h3>
<p>Returns an array of hash references containing the data requested. The hash reference keys are the columns being selected. All the key names are in uppercase.</p> <h3>one_row</h3>
<p>Returns an array or scalar containing the data returned, depending on context.</p> <h3>one_row_hash</h3>
<p>Returns a hash containing the data requested. The hash keys are the columns being selected. All the key names are in uppercase.</p> <h3>column</h3>
<p>Returns an array containing the values for the first column of each row returned.</p> <h3>do</h3>
<p>Use this for non-SELECT SQL statements.</p>
<p>Returns the number of rows affected.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>statement</h3>
<p>This methods returns a new &quot;Alzabo::DriverStatement&quot; handle, ready to return data via the &quot;Alzabo::DriverStatement-&gt;next()&quot; or &quot;Alzabo::DriverStatement-&gt;next_as_hash()&quot; methods.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>rdbms_version</h3>
<p>Returns the version string of the database backend currently in use. The form of this string will vary depending on which driver subclass is being used.</p> <h3>quote (@strings)</h3>
<p>This methods calls the underlying DBI handles &quot;quote()&quot; method on the array of strings provided, and returns the quoted versions.</p> <h3>quote_identifier (@strings)</h3>
<p>This methods calls the underlying DBI handles &quot;quote_identifier()&quot; method on the array of strings provided, and returns the quoted versions.</p> <h2>Alzabo::DriverStatement</h2>
<p>This class is a wrapper around &quot;DBI&quot;'s statement handles. It finishes automatically as appropriate so the end user does need not worry about doing this.</p> <h3>next</h3>
<p>Use this method in a while loop to fetch all the data from a statement.</p>
<p>Returns an array containing the next row of data for statement or an empty list if no more data is available.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>next_as_hash</h3>
<p>For backwards compatibility, this is also available as &quot;next_hash()&quot;.</p>
<p>Returns a hash containing the next row of data for statement or an empty list if no more data is available. All the keys of the hash will be lowercased.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>all_rows</h3>
<p>If the select for which this statement is cursor was for a single column (or aggregate value), then this method returns an array containing each <b>remaining</b> value from the database.</p>
<p>Otherwise, it returns an array of array references, each one containing a returned row from the database.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>all_rows_hash</h3>
<p>Returns an array of hashes, each hash representing a single row returned from the database. The hash keys are all in lowercase.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>execute (@bind_values)</h3>
<p>Executes the associated statement handle with the given bound parameters. If the statement handle is still active (it was previously executed and has more data left) then its &quot;finish()&quot; method will be called first.</p>
<p>Throws: &quot;Alzabo::Exception::Driver&quot;</p> <h3>count</h3>
<p>Returns the number of rows returned so far.</p> <h2>Alzabo::Exception::Driver METHODS</h2>
<p>In addition to the methods inherited from &quot;Exception::Class::Base&quot;, objects in this class also contain several methods specific to this subclass.</p> <h3>sql</h3>
<p>Returns the SQL statement in use at the time the error occurred, if any.</p> <h3>bind</h3>
<p>Returns an array reference contaning the bound parameters for the SQL statement, if any.</p> <h2>SUBCLASSING Alzabo::Driver</h2>
<p>To create a subclass of &quot;Alzabo::Driver&quot; for your particular RDBMS is fairly simple. First of all, there must be a &quot;DBD::*&quot; driver for it, as &quot;Alzabo::Driver&quot; is built on top of &quot;DBI&quot;.</p>
<p>Here's a sample header to the module using a fictional RDBMS called FooDB:</p>

<pre> package Alzabo::Driver::FooDB;
 use strict;
 use vars qw($VERSION);
 use Alzabo::Driver;
 use DBI;
 use DBD::FooDB;
 use base qw(Alzabo::Driver);
</pre>
<p>The next step is to implement a &quot;new&quot; method and the methods listed under &quot;Virtual Methods&quot;. The &quot;new&quot; method should look a bit like this:</p>

<pre> 1:  sub new
 2:  {
 3:      my $proto = shift;
 4:      my $class = ref $proto || $proto;
 5:      my %p = @_;
 6:
 7:      my $self = bless {}, $class;
 8:
 9:      return $self;
 10:  }
</pre>
<p>The hash %p contains any values passed to the &quot;Alzabo::Driver-&gt;new&quot; method by its caller.</p>
<p>Lines 1-7 should probably be copied verbatim into your own &quot;new&quot; method. Line 5 can be deleted if you don't need to look at the parameters.</p>
<p>Look at the included &quot;Alzabo::Driver&quot; subclasses for examples. Feel free to contact me for further help if you get stuck. Please tell me what database you're attempting to implement, what its DBD::* driver is, and include the code you've written so far.</p> <h3>Virtual Methods</h3>
<p>The following methods are not implemented in &quot;Alzabo::Driver&quot; itself and must be implemented in a subclass.</p>
<p><i>Parameters for </i><b><i>connect()</i></b><i>, </i><b><i>create_database()</i></b><i>, and </i><b><i>drop_database()</i></b><i></i></p>
<ul> <li>user =&gt; $db_username</li> <li>password =&gt; $db_pw</li> <li>host =&gt; $hostname</li> <li>port =&gt; $port</li>
</ul>
<p>All of these default to undef. See the appropriate DBD driver documentation for more details.</p>
<p>After the driver is created, it will have access to its associated schema object in &quot;$self-&gt;{schema}&quot;.</p> <h3>connect</h3>
<p>Some drivers may accept or require more arguments than specified above.</p>
<p>Note that &quot;Alzabo::Driver&quot; subclasses are not expected to cache connections. If you want to do this please use &quot;Apache::DBI&quot; under mod_perl or don't call &quot;connect()&quot; more than once per process.</p> <h3>create_database</h3>
<p>Attempts to create a new database for the schema attached to the driver. Some drivers may accept or require more arguments than specified above.</p> <h3>drop_database</h3>
<p>Attempts to drop the database for the schema attached to the driver.</p> <h3>schemas</h3>
<p>Returns a list of schemas in the specified RDBMS. This method may accept some or all of the parameters which can be given to &quot;connect()&quot;.</p> <h3>supports_referential_integrity</h3>
<p>Should return a boolean value indicating whether or not the RDBMS supports referential integrity constraints.</p> <h3>next_sequence_number (&quot;Alzabo::Column&quot; object)</h3>
<p>This method is expected to return the value of the next sequence number based on a column object. For some databases (MySQL, for example), the appropriate value is &quot;undef&quot;. This is accounted for in the Alzabo code that calls this method.</p> <h3>begin_work</h3>
<p>Notify Alzabo that you wish to start a transaction.</p> <h3>rollback</h3>
<p>Rolls back the current transaction.</p> <h3>commit</h3>
<p>Notify Alzabo that you wish to finish a transaction. This is basically the equivalent of calling commit.</p> <h3>get_last_id</h3>
<p>Returns the last primary key id created via a sequenced column.</p> <h3>rdbms_version</h3>
<p>Returns the version of the server to which the driver is connected.</p> <h3>driver_id</h3>
<p>Returns the driver's name. This should be something that can be passed to &quot;Alzabo::Driver-&gt;new()&quot; as a &quot;name&quot; parameter.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;dave@urth.org&gt;</p>
