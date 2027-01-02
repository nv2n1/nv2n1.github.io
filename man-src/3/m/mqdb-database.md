---
title: "MQdb::Database(3)"
name: "mqdb-database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mqdb-database/"
description: "MQdb::Database – Generalized handle on an DBI database handle"
---

<p>MQdb::Database – Generalized handle on an DBI database handle</p> <h2>DESCRIPTION</h2>
<p>Generalized handle on an DBI database handle. Used to provide an instance which holds connection information and allows a higher level get_connection/ disconnect logic that persists above the specific DBI connections. Also provides a real object for use with the rest of the toolkit.</p> <h2>SUMMARY</h2>
<p>MQdb::Database provides the foundation of the MappedQuery system. Databases are primarily specified with a URL format. The URL format includes specification of a driver so this single method can select among the supported DBD drivers. Currently the system supports MYSQL, Oracle, and SQLite. The URL also allows the system to provide the foundation for doing federation of persisted objects. Each DBObject contains a pointer to the Database instance where it is stored. With the database URL and internal database ID, each object is defined in a global space.</p>
<p>Attributes of MQdb::Database <br/> driver : mysql, oracle, sqlite (default mysql) <br/> user : username if the database requires <br/> password : password if the database requires <br/> host : hostname of the database server machine <br/> port : IP port of the database if required <br/> (mysql default is 3306) <br/> dbname : database/schema name on the database server <br/> for sqlite, this is the database file</p>
<p>Example URLS <br/> mysql://&lt;user&gt;:&lt;pass&gt;@&lt;host&gt;:&lt;port&gt;/&lt;database_name&gt; <br/> mysql://&lt;host&gt;:&lt;port&gt;/&lt;database_name&gt; <br/> mysql://&lt;user&gt;@&lt;host&gt;:&lt;port&gt;/&lt;database_name&gt; <br/> mysql://&lt;host&gt;/&lt;database_name&gt; <br/> oracle://&lt;user&gt;:&lt;pass&gt;@/&lt;database_name&gt; <br/> oracle://&lt;user&gt;:&lt;pass&gt;@&lt;host&gt;:&lt;port&gt;/&lt;database_name&gt; <br/> sqlite:///&lt;database_file&gt;</p> <h2>CONTACT</h2>
<p>Jessica Severin &lt;jessica.severin@gmail.com&gt;</p> <h2>LICENSE</h2>
<pre> * Software License Agreement (BSD License)
 * MappedQueryDB [MQdb] toolkit
 * copyright (c) 2006-2009 Jessica Severin
 * All rights reserved.
 * Redistribution and use in source and binary forms, with or without
 * modification, are permitted provided that the following conditions are met:
 *     * Redistributions of source code must retain the above copyright
 *       notice, this list of conditions and the following disclaimer.
 *     * Redistributions in binary form must reproduce the above copyright
 *       notice, this list of conditions and the following disclaimer in the
 *       documentation and/or other materials provided with the distribution.
 *     * Neither the name of Jessica Severin nor the
 *       names of its contributors may be used to endorse or promote products
 *       derived from this software without specific prior written permission.
 *
 * THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS ''AS IS'' AND ANY
 * EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
 * WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
 * DISCLAIMED. IN NO EVENT SHALL COPYRIGHT HOLDERS BE LIABLE FOR ANY
 * DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
 * (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
 * LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
 * ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
 * (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
 * SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
</pre> <h2>APPENDIX</h2>
<p>The rest of the documentation details each of the object methods. Internal methods are usually preceded with a _</p> <h3>new</h3>
<pre>  Description: instance creation method
  Parameter  : a hash reference of options same as attribute methods
  Returntype : instance of this Class (subclass)
  Exceptions : none
</pre> <h3>new</h3>
<pre>  Description: instance creation method
  Returntype : instance of this Class (subclass)
  Exceptions : none
</pre> <h3>init</h3>
<pre>  Description: initialization method which subclasses can extend
  Returntype : $self
  Exceptions : subclass dependent
</pre> <h3>new_from_url</h3>
<pre>  Description: primary instance creation method
  Parameter  : a string in URL format
  Returntype : instance of MQdb::Database
  Examples   : my $db = MQdb::Database-&gt;new_from_url(&quot;mysql://&lt;user&gt;:&lt;pass&gt;@&lt;host&gt;:&lt;port&gt;/&lt;database_name&gt;&quot;);
               e.g. mysql://&lt;host&gt;:&lt;port&gt;/&lt;database_name&gt;
               e.g. mysql://&lt;user&gt;@&lt;host&gt;:&lt;port&gt;/&lt;database_name&gt;
               e.g. mysql://&lt;host&gt;/&lt;database_name&gt;
               e.g. sqlite:///&lt;database_file&gt; 
  my $class = shift;
  Exceptions : none
</pre> <h3>copy</h3>
<pre>  Description: makes a copy of the database configuration.
               New instance will have its own database connection 
  Returntype : instance of MQdb::Database
</pre> <h3>dbc</h3>
<pre>  Description: connects to database and returns a DBI connection
  Returntype : DBI database handle
  Exceptions : none
</pre> <h3>disconnect</h3>
<pre>  Description: disconnects handle from database, but retains object and 
               all information so that it can be reconnected again 
               at a later time.
  Returntype : none
  Exceptions : none
</pre> <h3>full_url</h3>
<pre>  Description: returns the URL of this database with user and password
  Returntype : string
  Exceptions : none
</pre> <h3>url</h3>
<pre>  Description: returns URL of this database but without user:password
               used for global referencing and federation systems
  Returntype : string
  Exceptions : none
</pre> <h3>xml</h3>
<pre>  Description: returns XML of this database but without user:password
               used for global referencing and federation systems
  Returntype : string
  Exceptions : none
</pre> <h3>execute_sql</h3>
<pre>  Description    : executes SQL statement with external parameters and placeholders
  Example        : $db-&gt;execute_sql(&quot;insert into table1(id, value) values(?,?)&quot;, $id, $value);
  Parameter[1]   : sql statement string
  Parameter[2..] : optional parameters for the SQL statement
  Returntype     : none
  Exceptions     : none
</pre> <h3>do_sql</h3>
<pre>  Description    : executes SQL statement with &quot;do&quot; and no external parameters
  Example        : $db-&gt;do_sql(&quot;insert into table1(id, value) values(null,'hello world');&quot;);
  Parameter      : sql statement string with no external parameters
  Returntype     : none
  Exceptions     : none
</pre> <h3>fetch_col_value</h3>
<pre>  Arg (1)    : $sql (string of SQL statement with place holders)
  Arg (2...) : optional parameters to map to the placehodlers within the SQL
  Example    : $value = $self-&gt;fetch_col_value($db, &quot;select some_column from my_table where id=?&quot;, $id);
  Description: General purpose function to allow fetching of a single column from a single row.
  Returntype : scalar value
  Exceptions : none
  Caller     : within subclasses to easy development
</pre>
