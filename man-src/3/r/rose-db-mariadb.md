---
title: "Rose::DB::MariaDB(3)"
name: "rose-db-mariadb"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-mariadb/"
description: "Rose::DB::MariaDB – MariaDB driver class for Rose::DB."
---

<p>Rose::DB::MariaDB – MariaDB driver class for Rose::DB.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB;
  Rose::DB-&gt;register_db(
    domain   =&gt; 'development',
    type     =&gt; 'main',
    driver   =&gt; 'mariadb',
    database =&gt; 'dev_db',
    host     =&gt; 'localhost',
    username =&gt; 'devuser',
    password =&gt; 'mysecret',
  );
  Rose::DB-&gt;default_domain('development');
  Rose::DB-&gt;default_type('main');
  ...
  # Set max length of varchar columns used to emulate the array data type
  Rose::DB::MariaDB-&gt;max_array_characters(128);
  $db = Rose::DB-&gt;new; # $db is really a Rose::DB::MariaDB-derived object
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB blesses objects into a class derived from Rose::DB::MariaDB when the driver is &quot;mariadb&quot;. This mapping of driver names to class names is configurable. See the documentation for Rose::DB's <b>new()</b> and <b>driver_class()</b> methods for more information.</p>
<p>This class cannot be used directly. You must use Rose::DB and let its <b>new()</b> method return an object blessed into the appropriate class for you, according to its <b>driver_class()</b> mappings.</p>
<p>Only the methods that are new or have different behaviors than those in Rose::DB are documented here. See the Rose::DB documentation for the full list of methods.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>coerce_autoincrement_to_serial [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not &quot;auto-increment&quot; columns will be considered to have the column type &quot;serial.&quot; If true, &quot;integer&quot; columns are coerced to the &quot;serial&quot; column type, and &quot;bigint&quot; columns use the &quot;bigserial&quot; column type. The default value is true. <p>This setting comes into play when Rose::DB::Object::Loader is used to auto-create column metadata based on an existing database schema.</p> </dd> 
<dt><b>max_array_characters [INT]</b></dt> 
<dd>Get or set the maximum length of varchar columns used to emulate the array data type. The default value is 255. <p>MariaDB does not have a native &quot;ARRAY&quot; data type, but this data type can be emulated using a &quot;VARCHAR&quot; column and a specially formatted string. The formatting and parsing of this string is handled by the format_array and parse_array object methods. The maximum length limit is honored by the format_array object method.</p> </dd> 
<dt><b>max_interval_characters [INT]</b></dt> 
<dd>Get or set the maximum length of varchar columns used to emulate the interval data type. The default value is 255. <p>MariaDB does not have a native &quot;interval&quot; data type, but this data type can be emulated using a &quot;VARCHAR&quot; column and a specially formatted string. The formatting and parsing of this string is handled by the format_interval and parse_interval object methods. The maximum length limit is honored by the format_interval object method.</p> </dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>mariadb_auto_reconnect [BOOL]</b></dt> 
<dd>Get or set the mariadb_auto_reconnect database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_bind_type_guessing [BOOL]</b></dt> 
<dd>Get or set the mariadb_bind_type_guessing database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_client_found_rows [BOOL]</b></dt> 
<dd>Get or set the mariadb_client_found_rows database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_compression [BOOL]</b></dt> 
<dd>Get or set the mariadb_compression database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_connect_timeout [BOOL]</b></dt> 
<dd>Get or set the mariadb_connect_timeout database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_embedded_groups [STRING]</b></dt> 
<dd>Get or set the mariadb_embedded_groups database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_embedded_options [STRING]</b></dt> 
<dd>Get or set the mariadb_embedded_options database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_enable_utf8 [BOOL]</b></dt> 
<dd>Get or set the mariadb_enable_utf8 database handle attribute. This is set directly on the dbh, if one exists, by executing the SQL &quot;SET NAMES utf8&quot;. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_enable_utf8mb4 [BOOL]</b></dt> 
<dd>Get or set the mariadb_enable_utf8mb4 database handle attribute. This is set directly on the dbh, if one exists, by executing the SQL &quot;SET NAMES utf8mb4&quot;. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_local_infile [STRING]</b></dt> 
<dd>Get or set the mariadb_local_infile database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_multi_statements [BOOL]</b></dt> 
<dd>Get or set the mariadb_multi_statements database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_read_default_file [STRING]</b></dt> 
<dd>Get or set the mariadb_read_default_file database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_read_default_group [STRING]</b></dt> 
<dd>Get or set the mariadb_read_default_group database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_socket [STRING]</b></dt> 
<dd>Get or set the mariadb_socket database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_ssl [BOOL]</b></dt> 
<dd>Get or set the mariadb_ssl database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_ssl_ca_file [STRING]</b></dt> 
<dd>Get or set the mariadb_ssl_ca_file database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_ssl_ca_path [STRING]</b></dt> 
<dd>Get or set the mariadb_ssl_ca_path database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_ssl_cipher [STRING]</b></dt> 
<dd>Get or set the mariadb_ssl_cipher database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_ssl_client_cert [STRING]</b></dt> 
<dd>Get or set the mariadb_ssl_client_cert database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_ssl_client_key [STRING]</b></dt> 
<dd>Get or set the mariadb_ssl_client_key database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd> 
<dt><b>mariadb_use_result [BOOL]</b></dt> 
<dd>Get or set the mariadb_use_result database handle attribute. This is set directly on the dbh, if one exists. Otherwise, it will be set when the dbh is created. If no value for this attribute is defined (the default) then it will not be set when the dbh is created, deferring instead to whatever default value DBD::MariaDB chooses. <p>Returns the value of this attribute in the dbh, if one exists, or the value that will be set when the dbh is next created.</p> <p>See the DBD::MariaDB documentation to learn more about this attribute.</p> </dd>
</dl> <h3>Value Parsing and Formatting</h3>
<dl> 
<dt><b>format_array ARRAYREF | LIST</b></dt> 
<dd>Given a reference to an array or a list of values, return a specially formatted string. Undef is returned if ARRAYREF points to an empty array or if LIST is not passed. The array or list must not contain undefined values. <p>If the resulting string is longer than max_array_characters, a fatal error will occur.</p> </dd> 
<dt><b>format_interval DURATION</b></dt> 
<dd>Given a DateTime::Duration object, return a string formatted according to the rules of PostgreSQL's &quot;INTERVAL&quot; column type. If DURATION is undefined, a DateTime::Duration object, a valid interval keyword (according to validate_interval_keyword), or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. <p>If the resulting string is longer than max_interval_characters, a fatal error will occur.</p> </dd> 
<dt><b>format_set ARRAYREF | LIST</b></dt> 
<dd>Given a reference to an array or a list of values, return a string formatted according to the rules of MariaDB's &quot;SET&quot; data type. Undef is returned if ARRAYREF points to an empty array or if LIST is not passed. If the array or list contains undefined values, a fatal error will occur.</dd> 
<dt><b>parse_array STRING | LIST | ARRAYREF</b></dt> 
<dd>Parse STRING and return a reference to an array. STRING should be formatted according to the MariaDB array data type emulation format returned by <b>format_array()</b>. Undef is returned if STRING is undefined. <p>If a LIST of more than one item is passed, a reference to an array containing the values in LIST is returned.</p> <p>If a an ARRAYREF is passed, it is returned as-is.</p> </dd> 
<dt><b>parse_interval STRING</b></dt> 
<dd>Parse STRING and return a DateTime::Duration object. STRING should be formatted according to the PostgreSQL native &quot;interval&quot; (years, months, days, hours, minutes, seconds) data type. <p>If STRING is a DateTime::Duration object, a valid interval keyword (according to validate_interval_keyword), or if it looks like a function call (matches &quot;/^\w+\(.*\)$/&quot;) and keyword_function_calls is true, then it is returned unmodified. Otherwise, undef is returned if STRING could not be parsed as a valid &quot;interval&quot; value.</p> </dd> 
<dt><b>parse_set STRING | LIST | ARRAYREF</b></dt> 
<dd>Parse STRING and return a reference to an array. STRING should be formatted according to MariaDB's &quot;SET&quot; data type. Undef is returned if STRING is undefined. <p>If a LIST of more than one item is passed, a reference to an array containing the values in LIST is returned.</p> <p>If a an ARRAYREF is passed, it is returned as-is.</p> </dd> 
<dt><b>validate_date_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the MariaDB &quot;date&quot; data type. Valid (case-insensitive) date keywords are:  <pre>    curdate()
    current_date
    current_date()
    now()
    sysdate()
    00000-00-00
    </pre> <p>Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid date keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_datetime_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the MariaDB &quot;datetime&quot; data type, false otherwise. Valid (case-insensitive) datetime keywords are:  <pre>    curdate()
    current_date
    current_date()
    current_time 
    current_time()
    current_timestamp
    current_timestamp()
    curtime()
    now()
    sysdate()
    0000-00-00 00:00:00
    </pre> <p>Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid datetime keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_timestamp_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the MariaDB &quot;timestamp&quot; data type, false otherwise. Valid (case-insensitive) timestamp keywords are:  <pre>    curdate()
    current_date
    current_date()
    current_time 
    current_time()
    current_timestamp
    current_timestamp()
    curtime()
    now()
    sysdate()
    0000-00-00 00:00:00
    00000000000000
    </pre> <p>Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid timestamp keyword if keyword_function_calls is true.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2020 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
