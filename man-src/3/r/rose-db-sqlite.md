---
title: "Rose::DB::SQLite(3)"
name: "rose-db-sqlite"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-sqlite/"
description: "Rose::DB::SQLite – SQLite driver class for Rose::DB."
---

<p>Rose::DB::SQLite – SQLite driver class for Rose::DB.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB;
  Rose::DB-&gt;register_db(
    domain   =&gt; 'development',
    type     =&gt; 'main',
    driver   =&gt; 'sqlite',
    database =&gt; '/path/to/some/file.db',
  );
  Rose::DB-&gt;default_domain('development');
  Rose::DB-&gt;default_type('main');
  ...
  # Set max length of varchar columns used to emulate the array data type
  Rose::DB::SQLite-&gt;max_array_characters(128);
  $db = Rose::DB-&gt;new; # $db is really a Rose::DB::SQLite-derived object
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB blesses objects into a class derived from Rose::DB::SQLite when the driver is &quot;sqlite&quot;. This mapping of driver names to class names is configurable. See the documentation for Rose::DB's <b>new()</b> and <b>driver_class()</b> methods for more information.</p>
<p>This class cannot be used directly. You must use Rose::DB and let its <b>new()</b> method return an object blessed into the appropriate class for you, according to its <b>driver_class()</b> mappings.</p>
<p>This class supports SQLite version 3 only. See the SQLite web site for more information on the major versions of SQLite:</p>
<p>&lt;http://www.sqlite.org/&gt;</p>
<p>Only the methods that are new or have different behaviors than those in Rose::DB are documented here. See the Rose::DB documentation for the full list of methods.</p> <h2>DATA TYPES</h2>
<p>SQLite doesn't care what value you pass for a given column, regardless of that column's nominal data type. Rose::DB does care, however. The following data type formats are enforced by Rose::DB::SQLite's parse_* and format_* functions.</p>

<pre>    Type        Format
    ---------   ------------------------------
    DATE        YYYY-MM-DD
    DATETIME    YYYY-MM-DD HH:MM::SS
    TIMESTAMP   YYYY-MM-DD HH:MM::SS.NNNNNNNNN
</pre> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>coerce_autoincrement_to_serial [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not &quot;auto-increment&quot; columns will be considered to have the column type &quot;serial.&quot; The default value is true. <p>This setting comes into play when Rose::DB::Object::Loader is used to auto-create column metadata based on an existing database schema.</p> </dd> 
<dt><b>max_array_characters [INT]</b></dt> 
<dd>Get or set the maximum length of varchar columns used to emulate the array data type. The default value is 255. <p>SQLite does not have a native &quot;ARRAY&quot; data type, but it can be emulated using a &quot;VARCHAR&quot; column and a specially formatted string. The formatting and parsing of this string is handled by the format_array() and parse_array() object methods. The maximum length limit is honored by the format_array() object method.</p> </dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>auto_create [BOOL]</b></dt> 
<dd>Get or set a boolean value indicating whether or not a new SQLite database should be created if it does not already exist. Defaults to true. <p>If false, and if the specified database does not exist, then a fatal error will occur when an attempt is made to connect to the database.</p> </dd> 
<dt><b>sqlite_unicode [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not Perl's UTF-8 flag will be set for all text strings coming out of the database. See the DBD::SQLite documentation for more information.</dd>
</dl> <h3>Value Parsing and Formatting</h3>
<dl> 
<dt><b>format_array ARRAYREF | LIST</b></dt> 
<dd>Given a reference to an array or a list of values, return a specially formatted string. Undef is returned if ARRAYREF points to an empty array or if LIST is not passed. The array or list must not contain undefined values. <p>If the resulting string is longer than max_array_characters(), a fatal error will occur.</p> </dd> 
<dt><b>parse_array STRING | LIST | ARRAYREF</b></dt> 
<dd>Parse STRING and return a reference to an array. STRING should be formatted according to the SQLite array data type emulation format returned by format_array(). Undef is returned if STRING is undefined. <p>If a LIST of more than one item is passed, a reference to an array containing the values in LIST is returned.</p> <p>If a an ARRAYREF is passed, it is returned as-is.</p> </dd> 
<dt><b>parse_date STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATE&quot; data type. <p>If STRING is a valid date keyword (according to validate_date_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATE&quot; value.</p> </dd> 
<dt><b>parse_datetime STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATETIME&quot; data type. <p>If STRING is a valid datetime keyword (according to validate_datetime_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATETIME&quot; value.</p> </dd> 
<dt><b>parse_timestamp STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATETIME&quot; data type. <p>If STRING is a valid timestamp keyword (according to validate_timestamp_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATETIME&quot; value.</p> </dd> 
<dt><b>validate_date_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;date&quot; data type. Valid date keywords are:  <pre>    current_timestamp
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid date keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_datetime_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;datetime&quot; data type, false otherwise. Valid datetime keywords are:  <pre>    current_timestamp
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid datetime keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_timestamp_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;timestamp&quot; data type, false otherwise. Valid timestamp keywords are:  <pre>    current_timestamp
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid timestamp keyword if keyword_function_calls is true.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
