---
title: "Rose::DB::Oracle(3)"
name: "rose-db-oracle"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-oracle/"
description: "Rose::DB::Oracle – Oracle driver class for Rose::DB."
---

<p>Rose::DB::Oracle – Oracle driver class for Rose::DB.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB;
  Rose::DB-&gt;register_db
  (
    domain   =&gt; 'development',
    type     =&gt; 'main',
    driver   =&gt; 'Oracle',
    database =&gt; 'dev_db',
    host     =&gt; 'localhost',
    username =&gt; 'devuser',
    password =&gt; 'mysecret',
  );
  Rose::DB-&gt;register_db
  (
    domain   =&gt; 'production',
    type     =&gt; 'main',
    driver   =&gt; 'Oracle',
    service  =&gt; 'my_pdb',
    host     =&gt; 'db.example.com',
    username =&gt; 'produser',
    password =&gt; 'prodsecret',
  );
  Rose::DB-&gt;default_domain('development');
  Rose::DB-&gt;default_type('main');
  ...
  $db = Rose::DB-&gt;new; # $db is really a Rose::DB::Oracle-derived object
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB blesses objects into a class derived from Rose::DB::Oracle when the driver is &quot;oracle&quot;. This mapping of driver names to class names is configurable. See the documentation for Rose::DB's <b>new()</b> and <b>driver_class()</b> methods for more information.</p>
<p>This class cannot be used directly. You must use Rose::DB and let its <b>new()</b> method return an object blessed into the appropriate class for you, according to its <b>driver_class()</b> mappings.</p>
<p>Only the methods that are new or have different behaviors than those in Rose::DB are documented here. See the Rose::DB documentation for the full list of methods.</p>
<p><b>Oracle 9 or later is required.</b></p>
<p>If you want to connect to a service rather than a database, use the &quot;service&quot; parameter instead of &quot;database&quot; when registering the data source, as shown in the SYNOPSIS above. This will allow you to connect to PDBs (Pluggable Databases).</p>
<p><b>Note:</b> This class is a work in progress. Support for Oracle databases is not yet complete. If you would like to help, please contact John Siracusa at siracusa@gmail.com or post to the mailing list.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_post_connect_sql [STATEMENTS]</b></dt> 
<dd>Get or set the default list of SQL statements that will be run immediately after connecting to the database. STATEMENTS should be a list or reference to an array of SQL statements. Returns a reference to the array of SQL statements in scalar context, or a list of SQL statements in list context. <p>The default_post_connect_sql statements will be run before any statements set using the post_connect_sql method. The default list contains the following:</p>  <pre>    ALTER SESSION SET NLS_DATE_FORMAT = 'YYYY-MM-DD HH24:MI:SS'
    ALTER SESSION SET NLS_TIMESTAMP_FORMAT = 'YYYY-MM-DD HH24:MI:SS.FF'
    ALTER SESSION SET NLS_TIMESTAMP_TZ_FORMAT = 'YYYY-MM-DD HH24:MI:SS.FF TZHTZM'
    </pre> <p>If one or more &quot;NLS_*_FORMAT&quot; environment variables are set, the format strings above are replaced by the values that these environment variables have <i>at the time this module is loaded</i>.</p> </dd> 
<dt><b>booleans_are_numeric [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not boolean columns are numeric. Oracle does not have a dedicated boolean column type. Two common stand-in column types are <b>CHAR</b>(1) and <b>NUMBER</b>(1). If &quot;booleans_are_numeric&quot; is true, then boolean columns are treated as <b>NUMBER</b>(1) columns containing either 1 or 0. If false, they are treated as <b>CHAR</b>(1) columns containing either 't' or 'f'. The default is false.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>post_connect_sql [STATEMENTS]</b></dt> 
<dd>Get or set the SQL statements that will be run immediately after connecting to the database. STATEMENTS should be a list or reference to an array of SQL statements. Returns a reference to an array (in scalar) or a list of the default_post_connect_sql statements and the post_connect_sql statements. Example:  <pre>    $db-&gt;post_connect_sql('UPDATE mytable SET num = num + 1');
    print join(&quot;\n&quot;, $db-&gt;post_connect_sql);
    ALTER SESSION SET NLS_DATE_FORMAT='YYYY-MM-DD HH24:MI:SS'
    ALTER SESSION SET NLS_TIMESTAMP_FORMAT='YYYY-MM-DD HH24:MI:SSxFF'
    UPDATE mytable SET num = num + 1
    </pre> </dd> 
<dt><b>schema [SCHEMA]</b></dt> 
<dd>Get or set the database schema name. In Oracle, every user has a corresponding schema. The schema is comprised of all objects that user owns, and has the same name as that user. Therefore, this attribute defaults to the username if it is not set explicitly.</dd>
</dl> <h3>Value Parsing and Formatting</h3>
<dl> 
<dt><b>validate_date_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the PostgreSQL &quot;date&quot; data type. Valid (case-insensitive) date keywords are:  <pre>    current_date
    current_timestamp
    localtimestamp
    months_between
    sysdate
    systimestamp
    </pre> <p>The keywords are case sensitive. Any string that looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) is also considered a valid date keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_timestamp_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the Oracle &quot;timestamp&quot; data type, false otherwise. Valid timestamp keywords are:  <pre>    current_date
    current_timestamp
    localtimestamp
    months_between
    sysdate
    systimestamp
    </pre> <p>The keywords are case sensitive. Any string that looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) is also considered a valid timestamp keyword if keyword_function_calls is true.</p> </dd>
</dl> <h2>AUTHORS</h2>
<p>John C. Siracusa (siracusa@gmail.com), Ron Savage (ron@savage.net.au)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2008 by John Siracusa and Ron Savage. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
