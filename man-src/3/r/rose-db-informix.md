---
title: "Rose::DB::Informix(3)"
name: "rose-db-informix"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-informix/"
description: "Rose::DB::Informix – Informix driver class for Rose::DB."
---

<p>Rose::DB::Informix – Informix driver class for Rose::DB.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB;
  Rose::DB-&gt;register_db(
    domain   =&gt; 'development',
    type     =&gt; 'main',
    driver   =&gt; 'Informix',
    database =&gt; 'dev_db',
    host     =&gt; 'localhost',
    username =&gt; 'devuser',
    password =&gt; 'mysecret',
    server_time_zone =&gt; 'UTC',
  );
  Rose::DB-&gt;default_domain('development');
  Rose::DB-&gt;default_type('main');
  ...
  # Set max length of varchar columns used to emulate the array data type
  Rose::DB::Informix-&gt;max_array_characters(128);
  $db = Rose::DB-&gt;new; # $db is really a Rose::DB::Informix-derived object
  $dt  = $db-&gt;parse_datetime_year_to_minute(...);
  $val = $db-&gt;format_datetime_year_to_minute($dt);
  $dt  = $db-&gt;parse_datetime_year_to_second(...);
  $val = $db-&gt;format_datetime_year_to_second($dt);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB blesses objects into a class derived from Rose::DB::Informix when the driver is &quot;informix&quot;. This mapping of driver names to class names is configurable. See the documentation for Rose::DB's <b>new()</b> and <b>driver_class()</b> methods for more information.</p>
<p>This class cannot be used directly. You must use Rose::DB and let its <b>new()</b> method return an object blessed into the appropriate class for you, according to its <b>driver_class()</b> mappings.</p>
<p>Only the methods that are new or have different behaviors than those in Rose::DB are documented here. See the Rose::DB documentation for the full list of methods.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_supports_limit_with_offset [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not all Informix databases that you plan to connect to support the &quot;SELECT SKIP N FIRST M ...&quot; syntax. If undefined, this feature will be looked up on a per-connection basis as needed. The default is undefined.</dd> 
<dt><b>max_array_characters [INT]</b></dt> 
<dd>Get or set the maximum length of varchar columns used to emulate the array data type. The default value is 255. <p>Informix does not have a native &quot;ARRAY&quot; data type, but it can be emulated using a &quot;VARCHAR&quot; column and a specially formatted string. The formatting and parsing of this string is handled by the format_array() and parse_array() object methods. The maximum length limit is honored by the format_array() object method.</p> <p>Informix does have a native &quot;SET&quot; data type, serviced by the parse_set() and format_set() object methods. This is a better choice than the emulated array data type if you don't care about the order of the stored values.</p> </dd>
</dl> <h2>OBJECT METHODS</h2> <h3>Value Parsing and Formatting</h3>
<dl> 
<dt><b>format_array ARRAYREF | LIST</b></dt> 
<dd>Given a reference to an array or a list of values, return a specially formatted string. Undef is returned if ARRAYREF points to an empty array or if LIST is not passed. The array or list must not contain undefined values. <p>If the resulting string is longer than max_array_characters(), a fatal error will occur.</p> </dd> 
<dt><b>format_date DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;DATE&quot; data type.</dd> 
<dt><b>format_datetime DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;DATETIME YEAR TO SECOND&quot; data type.</dd> 
<dt><b>format_datetime_year_to_fraction DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;DATETIME YEAR TO FRACTION&quot; data type.</dd> 
<dt><b>format_datetime_year_to_fraction_[1-5] DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;DATETIME YEAR TO FRACTION(N)&quot; data type, where N is an integer from 1 to 5.</dd> 
<dt><b>format_datetime_year_to_minute DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;DATETIME YEAR TO MINUTE&quot; data type.</dd> 
<dt><b>format_datetime_year_to_month DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;DATETIME YEAR TO MONTH&quot; data type.</dd> 
<dt><b>format_datetime_year_to_second DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;DATETIME YEAR TO SECOND&quot; data type.</dd> 
<dt><b>format_set ARRAYREF | LIST</b></dt> 
<dd>Given a reference to an array or a list of values, return a string formatted according to the rules of Informix's &quot;SET&quot; data type. Undef is returned if ARRAYREF points to an empty array or if LIST is not passed. If the array or list contains undefined values, a fatal error will occur.</dd> 
<dt><b>format_timestamp DATETIME</b></dt> 
<dd>Converts the DateTime object DATETIME into the appropriate format for the &quot;DATETIME YEAR TO <b>FRACTION</b>(5)&quot; data type.</dd> 
<dt><b>parse_array STRING | LIST | ARRAYREF</b></dt> 
<dd>Parse STRING and return a reference to an array. STRING should be formatted according to the Informix array data type emulation format returned by format_array(). Undef is returned if STRING is undefined. <p>If a LIST of more than one item is passed, a reference to an array containing the values in LIST is returned.</p> <p>If a an ARRAYREF is passed, it is returned as-is.</p> </dd> 
<dt><b>parse_boolean STRING</b></dt> 
<dd>Parse STRING and return a boolean value of 1 or 0. STRING should be formatted according to Informix's native &quot;boolean&quot; data type. Acceptable values are 't', 'T', or '1' for true, and 'f', 'F', or '0' for false. <p>If STRING is a valid boolean keyword (according to validate_boolean_keyword) or if it looks like a function call (matches /^\w+\(.*\)$/) and keyword_function_calls is true, then it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;boolean&quot; value.</p> </dd> 
<dt><b>parse_date STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATE&quot; data type. <p>If STRING is a valid date keyword (according to validate_date_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATE&quot; value.</p> </dd> 
<dt><b>parse_datetime STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATETIME YEAR TO SECOND&quot; data type. <p>If STRING is a valid &quot;datetime year to second&quot; keyword (according to validate_datetime_year_to_second_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATETIME YEAR TO SECOND&quot; value.</p> </dd> 
<dt><b>parse_datetime_year_to_fraction STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATETIME YEAR TO FRACTION&quot; data type. <p>If STRING is a valid &quot;datetime year to fraction&quot; keyword (according to validate_datetime_year_to_fraction_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATETIME YEAR TO FRACTION&quot; value.</p> </dd> 
<dt><b>parse_datetime_year_to_fraction_[1-5] STRING</b></dt> 
<dd>These five methods parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATETIME YEAR TO FRACTION(N)&quot; data type, where N is an integer from 1 to 5. <p>If STRING is a valid &quot;datetime year to fraction&quot; keyword (according to validate_datetime_year_to_fraction_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATETIME YEAR TO FRACTION(N)&quot; value.</p> </dd> 
<dt><b>parse_datetime_year_to_minute STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATETIME YEAR TO MINUTE&quot; data type. <p>If STRING is a valid &quot;datetime year to minute&quot; keyword (according to validate_datetime_year_to_minute_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATETIME YEAR TO MINUTE&quot; value.</p> </dd> 
<dt><b>parse_datetime_year_to_month STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATETIME YEAR TO MINUTE&quot; data type. <p>If STRING is a valid &quot;datetime year to month&quot; keyword (according to validate_datetime_year_to_month_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATETIME YEAR TO MONTH&quot; value.</p> </dd> 
<dt><b>parse_datetime_year_to_second STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATETIME YEAR TO SECOND&quot; data type. <p>If STRING is a valid &quot;datetime year to second&quot; keyword (according to validate_datetime_year_to_second_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATETIME YEAR TO SECOND&quot; value.</p> </dd> 
<dt><b>parse_set STRING | LIST | ARRAYREF</b></dt> 
<dd>Parse STRING and return a reference to an array. STRING should be formatted according to Informix's &quot;SET&quot; data type. Undef is returned if STRING is undefined. <p>If a LIST of more than one item is passed, a reference to an array containing the values in LIST is returned.</p> <p>If a an ARRAYREF is passed, it is returned as-is.</p> </dd> 
<dt><b>parse_timestamp STRING</b></dt> 
<dd>Parse STRING and return a DateTime object. STRING should be formatted according to the Informix &quot;DATETIME YEAR TO <b>FRACTION</b>(5)&quot; data type. <p>If STRING is a valid timestamp keyword (according to validate_timestamp_keyword) it is returned unmodified. Returns undef if STRING could not be parsed as a valid &quot;DATETIME YEAR TO <b>FRACTION</b>(5)&quot; value.</p> </dd> 
<dt><b>validate_boolean_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the &quot;boolean&quot; data type of the current data source, false otherwise. Valid (case-insensitive) boolean keywords are:  <pre>    TRUE
    FALSE
    </pre> </dd> 
<dt><b>validate_date_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the Informix &quot;date&quot;, false otherwise. Valid (case-insensitive) date keywords are:  <pre>    current
    today
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid date keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_datetime_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the Informix &quot;datetime year to second&quot; data type, false otherwise. Valid (case-insensitive) datetime keywords are:  <pre>    current
    current year to second
    current year to minute
    current year to hour
    current year to day
    current year to month
    today
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid datetime keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_datetime_year_to_fraction_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the Informix &quot;datetime year to fraction(n)&quot; data type (where n is an integer from 1 to 5), false otherwise. Valid (case-insensitive) &quot;datetime year to fraction&quot; keywords are:  <pre>    current
    current year to fraction
    current year to fraction(1)
    current year to fraction(2)
    current year to fraction(3)
    current year to fraction(4)
    current year to fraction(5)
    current year to second
    current year to minute
    current year to hour
    current year to day
    current year to month
    today
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid &quot;datetime year to fraction&quot; keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_datetime_year_to_minute_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the Informix &quot;datetime year to minute&quot; data type, false otherwise. Valid (case-insensitive) &quot;datetime year to minute&quot; keywords are:  <pre>    current
    current year to second
    current year to minute
    current year to hour
    current year to day
    current year to month
    today
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid &quot;datetime year to minute&quot; keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_datetime_year_to_month_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the Informix &quot;datetime year to month&quot; data type, false otherwise. Valid (case-insensitive) &quot;datetime year to month&quot; keywords are:  <pre>    current
    current year to second
    current year to minute
    current year to hour
    current year to day
    current year to month
    today
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid &quot;datetime year to month&quot; keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_datetime_year_to_second_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the Informix &quot;datetime year to second&quot; data type, false otherwise. Valid (case-insensitive) datetime keywords are:  <pre>    current
    current year to second
    current year to minute
    current year to hour
    current year to day
    current year to month
    today
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid &quot;datetime year to second&quot; keyword if keyword_function_calls is true.</p> </dd> 
<dt><b>validate_timestamp_keyword STRING</b></dt> 
<dd>Returns true if STRING is a valid keyword for the Informix &quot;timestamp&quot; data type, false otherwise. Valid (case-insensitive) timestamp keywords are:  <pre>    current
    current year to fraction
    current year to fraction(1)
    current year to fraction(2)
    current year to fraction(3)
    current year to fraction(4)
    current year to fraction(5)
    current year to second
    current year to minute
    current year to hour
    current year to day
    current year to month
    today
    </pre> <p>The keywords are not case sensitive. Any string that looks like a function call (matches /^\w+\(.*\)$/) is also considered a valid timestamp keyword if keyword_function_calls is true.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
