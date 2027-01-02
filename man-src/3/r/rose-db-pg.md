---
title: "Rose::DB::Pg(3)"
name: "rose-db-pg"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-pg/"
description: "Rose::DB::Pg – PostgreSQL driver class for Rose::DB."
---

<p>Rose::DB::Pg – PostgreSQL driver class for Rose::DB.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB;
  Rose::DB-&gt;register_db(
    domain   =&gt; 'development',
    type     =&gt; 'main',
    driver   =&gt; 'Pg',
    database =&gt; 'dev_db',
    host     =&gt; 'localhost',
    username =&gt; 'devuser',
    password =&gt; 'mysecret',
    server_time_zone =&gt; 'UTC',
    european_dates   =&gt; 1,
  );
  Rose::DB-&gt;default_domain('development');
  Rose::DB-&gt;default_type('main');
  ...
  $db = Rose::DB-&gt;new; # $db is really a Rose::DB::Pg-derived object
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB blesses objects into a class derived from Rose::DB::Pg when the driver is &quot;pg&quot;. This mapping of driver names to class names is configurable. See the documentation for Rose::DB's <b>new()</b> and <b>driver_class()</b> methods for more information.</p>
<p>This class cannot be used directly. You must use Rose::DB and let its <b>new()</b> method return an object blessed into the appropriate class for you, according to its <b>driver_class()</b> mappings.</p>
<p>Only the methods that are new or have different behaviors than those in Rose::DB are documented here. See the Rose::DB documentation for the full list of methods.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>timestamps_are_inlined [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not timestamp keywords should be inline. If &quot;timestamps_are_inlined&quot; is true, then keywords such as CURRENT_DATESTAMP and CURRENT_TIMESTAMP are inlined in the generated SQL queries. The default is false.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>european_dates [BOOL]</b></dt> 
<dd>Get or set the boolean value that determines whether or not dates are assumed to be in european dd/mm/yyyy format. The default is to assume US mm/dd/yyyy format (because this is the default for PostgreSQL). <p>This value will be passed to DateTime::Format::Pg as the value of the &quot;european&quot; parameter in the call to the constructor new(). This DateTime::Format::Pg object is used by Rose::DB::Pg to parse and format date-related column values in methods like parse_date, format_date, etc.</p> </dd> 
<dt><b>next_value_in_sequence SEQUENCE</b></dt> 
<dd>Advance the sequence named SEQUENCE and return the new value. Returns undef if there was an error.</dd> 
<dt><b>server_time_zone [TZ]</b></dt> 
<dd>Get or set the time zone used by the database server software. TZ should be a time zone name that is understood by DateTime::TimeZone. The default value is &quot;floating&quot;. <p>This value will be passed to DateTime::Format::Pg as the value of the &quot;server_tz&quot; parameter in the call to the constructor new(). This DateTime::Format::Pg object is used by Rose::DB::Pg to parse and format date-related column values in methods like parse_date, format_date, etc.</p> <p>See the DateTime::TimeZone documentation for acceptable values of TZ.</p> </dd> 
<dt><b>pg_enable_utf8 [BOOL]</b></dt> 
<dd>Get or set the pg_enable_utf8 database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::Pg chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::Pg documentation to learn more about this attribute.</p> </dd> 
<dt><b>sslmode [MODE]</b></dt> 
<dd>Get or set the SSL mode of the connection. Valid values for MODE are &quot;disable&quot;, &quot;allow&quot;, &quot;prefer&quot;, and &quot;require&quot;. This attribute is used to build the DBI dsn. Setting it has no effect until the next connection. See the DBD::Pg documentation to learn more about this attribute.</dd>
</dl> <h3>Value Parsing and Formatting</h3>
<dl> 
<dt><b>format_array ARRAYREF | LIST</b></dt> 
<dd>Given a reference to an array or a list of values, return a string formatted according to the rules of PostgreSQL's &quot;ARRAY&quot; column type. Undef is returned if ARRAYREF points to an empty array or if LIST is not passed.</dd> 
<dt><b>format_interval DURATION</b></dt> 
<dd>Given a DateTime::Duration object, return a string formatted according to the rules of PostgreSQL's &quot;INTERVAL&quot; column type. If DURATION is undefined, a DateTime::Duration object, a valid interval keyword (according to validate_interval_keyword), or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified.</dd> 
<dt><b>parse_array STRING</b></dt> 
<dd>Parse STRING and return a reference to an array. STRING should be formatted according to PostgreSQL's &quot;ARRAY&quot; data type. Undef is returned if STRING is undefined.</dd> 
<dt><b>parse_interval STRING</b></dt> 
<dd>Parse STRING and return a DateTime::Duration object. STRING should be formatted according to the PostgreSQL native &quot;interval&quot; (years, months, days, hours, minutes, seconds) data type. <p>If STRING is a DateTime::Duration object, a valid interval keyword (according to validate_interval_keyword), or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. Otherwise, undef is returned if STRING could not be parsed as a valid &quot;interval&quot; value.</p> </dd> 
<dt><b>validate_date_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the PostgreSQL &quot;date&quot; data type. Valid (case-insensitive) date keywords are:  <pre>    current_date
    epoch
    now
    now()
    today
    tomorrow
    yesterday
    </pre> <p>The keywords are case sensitive. Any string that looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) is also considered a valid date keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_datetime_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the PostgreSQL &quot;datetime&quot; data type, false otherwise. Valid (case-insensitive) datetime keywords are:  <pre>    -infinity
    allballs
    current_date
    current_time
    current_time()
    current_timestamp
    current_timestamp()
    epoch
    infinity
    localtime
    localtime()
    localtimestamp
    localtimestamp()
    now
    now()
    timeofday()
    today
    tomorrow
    yesterday
    </pre> <p>The keywords are case sensitive. Any string that looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) is also considered a valid datetime keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_time_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the PostgreSQL &quot;time&quot; data type, false otherwise. Valid (case-insensitive) timestamp keywords are:  <pre>    allballs
    current_time
    current_time()
    localtime
    localtime()
    now
    now()
    timeofday()
    </pre> <p>The keywords are case sensitive. Any string that looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) is also considered a valid timestamp keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_timestamp_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the PostgreSQL &quot;timestamp&quot; data type, false otherwise. Valid (case-insensitive) timestamp keywords are:  <pre>    -infinity
    allballs
    current_date
    current_time
    current_time()
    current_timestamp
    current_timestamp()
    epoch
    infinity
    localtime
    localtime()
    localtimestamp
    localtimestamp()
    now
    now()
    timeofday()
    today
    tomorrow
    yesterday
    </pre> <p>The keywords are case sensitive. Any string that looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) is also considered a valid timestamp keyword if keyword_function_calls is true.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
