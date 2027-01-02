---
title: "Rose::DB::Object::MakeMethods::Date(3)"
name: "rose-db-object-makemethods-date"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-makemethods-date/"
description: "Rose::DB::Object::MakeMethods::Date – Create date-related methods for Rose::DB::Object-derived objects."
---

<p>Rose::DB::Object::MakeMethods::Date – Create date-related methods for Rose::DB::Object-derived objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyDBObject;
    use base 'Rose::DB::Object';
    use Rose::DB::Object::MakeMethods::Date
    (
      date =&gt; 
      [
        'start_date',
        'end_date' =&gt; { default =&gt; '2005-01-30' }
      ],
      datetime =&gt; 
      [
        'date_created',
        'other_date' =&gt; { type =&gt; 'datetime year to minute' },
      ],
      timestamp =&gt; 
      [
        'last_modified' =&gt; { default =&gt; '2005-01-30 12:34:56.123' }
      ],
      epoch =&gt; 
      [
        due_date    =&gt; { default =&gt; '2003-01-02 12:34:56' },
        event_start =&gt; { hires =&gt; 1 },
      ],
    );
    ...
    $o-&gt;start_date('2/3/2004 8am');
    $dt = $o-&gt;start_date(truncate =&gt; 'day');
    print $o-&gt;end_date(format =&gt; '%m/%d/%Y'); # 2005-01-30
    $o-&gt;date_created('now');
    $o-&gt;other_date('2001-02-20 12:34:56');
    # 02/20/2001 12:34:00
    print $o-&gt;other_date(format =&gt; '%m/%d/%Y %H:%M:%S'); 
    print $o-&gt;last_modified(format =&gt; '%S.%5N'); # 56.12300 
    print $o-&gt;due_date(format =&gt; '%m/%d/%Y'); # 01/02/2003
    $o-&gt;event_start('1980-10-11 6:00.123456');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Rose::DB::Object::MakeMethods::Date&quot; creates methods that deal with dates, and inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below.</p>
<p>All method types defined by this module are designed to work with objects that are subclasses of (or otherwise conform to the interface of) Rose::DB::Object. In particular, the object is expected to have a db method that returns a Rose::DB-derived object. See the Rose::DB::Object documentation for more details.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>date</b></dt> 
<dd>Create get/set methods for date (year, month, day) attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt>&quot;time_zone&quot;</dt> 
<dd>The time zone name, which must be in a format that is understood by DateTime::TimeZone.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set method for a date (year, month, day) attribute. When setting the attribute, the value is passed through the parse_date method of the object's db attribute. If that fails, the value is passed to Rose::DateTime::Util's <b>parse_date()</b> function. If that fails, a fatal error will occur. <p>The time zone of the DateTime object that results from a successful parse is set to the value of the &quot;time_zone&quot; option, if defined. Otherwise, it is set to the server_time_zone value of the object's db attribute using DateTime's set_time_zone method.</p> <p>When saving to the database, the method will pass the attribute value through the format_date method of the object's db attribute before returning it. Otherwise, the value is returned as-is.</p> <p>This method is designed to allow date values to make a round trip from and back into the database without ever being &quot;inflated&quot; into DateTime objects. Any use of the attribute (get or set) outside the context of loading from or saving to the database will cause the value to be &quot;inflated&quot; using the parse_date method of the object's db attribute. If that fails, Rose::DateTime::Util's <b>parse_date()</b> function is tried. If that fails, a fatal error will occur.</p> <p>If passed two arguments and the first argument is &quot;format&quot;, then the second argument is taken as a format string and passed to Rose::DateTime::Util's format_date function along with the current value of the date attribute. Example:</p>  <pre>    $o-&gt;start_date('2004-05-22');
    print $o-&gt;start_date(format =&gt; '%A'); # &quot;Saturday&quot;
    </pre> <p>If passed two arguments and the first argument is &quot;truncate&quot;, then the second argument is taken as the value of the &quot;to&quot; argument to DateTime's truncate method, which is applied to a clone of the current value of the date attribute, which is then returned. Example:</p>  <pre>    $o-&gt;start_date('2004-05-22');
    # Equivalent to: 
    # $d = $o-&gt;start_date-&gt;clone-&gt;truncate(to =&gt; 'month')
    $d = $o-&gt;start_date(truncate =&gt; 'month');
    </pre> <p>If the date attribute is undefined, then undef is returned (i.e., no clone or call to truncate is made).</p> <p>If a valid date keyword is passed as an argument, the value will never be &quot;inflated&quot; but rather passed to the database <i>and</i> returned to other code unmodified. That means that the &quot;truncate&quot; and &quot;format&quot; calls described above will also return the date keyword unmodified. See the Rose::DB documentation for more information on date keywords.</p> </dd> 
<dt>&quot;get&quot;</dt> 
<dd>Creates an accessor method for a date (year, month, day) attribute. This method behaves like the &quot;get_set&quot; method, except that the value cannot be set.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Creates a mutator method for a date (year, month, day) attribute. This method behaves like the &quot;get_set&quot; method, except that a fatal error will occur if no arguments are passed. It also does not support the &quot;truncate&quot; and &quot;format&quot; parameters.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    use base 'Rose::DB::Object';
    use Rose::DB::Object::MakeMethods::Date
    (
      date =&gt; 
      [
        'start_date',
        'end_date' =&gt; { default =&gt; '2005-01-30' }
      ],
    );
    ...
    $o-&gt;start_date('2/3/2004');
    $dt = $o-&gt;start_date(truncate =&gt; 'week');
    print $o-&gt;end_date(format =&gt; '%m/%d/%Y'); # 01/30/2005
</pre> <dl> 
<dt><b>datetime</b></dt> 
<dd>Create get/set methods for &quot;datetime&quot; (year, month, day, hour, minute, second) attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt>&quot;time_zone&quot;</dt> 
<dd>The time zone name, which must be in a format that is understood by DateTime::TimeZone.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>The datetime variant as a string. Each space in the string is replaced with an underscore &quot;_&quot;, then the string is appended to &quot;format_&quot; and &quot;parse_&quot; in order to form the names of the methods called on the object's db attribute to format and parse datetime values. The default is &quot;datetime&quot;, which means that the format_datetime() and parse_datetime() methods will be used. <p>Any string that results in a set of method names that are supported by the object's db attribute is acceptable. Check the documentation for the class of the object's db attribute for a list of valid method names.</p> </dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set method for a &quot;datetime&quot; attribute. The exact granularity of the &quot;datetime&quot; value is determined by the value of the &quot;type&quot; option (see above). <p>When setting the attribute, the value is passed through the parse_TYPE() method of the object's db attribute, where &quot;TYPE&quot; is the value of the &quot;type&quot; option. If that fails, the value is passed to Rose::DateTime::Util's <b>parse_date()</b> function. If that fails, a fatal error will occur.</p> <p>The time zone of the DateTime object that results from a successful parse is set to the value of the &quot;time_zone&quot; option, if defined. Otherwise, it is set to the server_time_zone value of the object's db attribute using DateTime's set_time_zone method.</p> <p>When saving to the database, the method will pass the attribute value through the format_TYPE() method of the object's db attribute before returning it, where &quot;TYPE&quot; is the value of the &quot;type&quot; option. Otherwise, the value is returned as-is.</p> <p>This method is designed to allow datetime values to make a round trip from and back into the database without ever being &quot;inflated&quot; into DateTime objects. Any use of the attribute (get or set) outside the context of loading from or saving to the database will cause the value to be &quot;inflated&quot; using the parse_TYPE() method of the object's db attribute, where &quot;TYPE&quot; is the value of the &quot;type&quot; option. If that fails, Rose::DateTime::Util's <b>parse_date()</b> function is tried. If that fails, a fatal error will occur.</p> <p>If passed two arguments and the first argument is &quot;format&quot;, then the second argument is taken as a format string and passed to Rose::DateTime::Util's format_date function along with the current value of the datetime attribute. Example:</p>  <pre>    $o-&gt;start_date('2004-05-22 12:34:56');
    print $o-&gt;start_date(format =&gt; '%A'); # &quot;Saturday&quot;
    </pre> <p>If passed two arguments and the first argument is &quot;truncate&quot;, then the second argument is taken as the value of the &quot;to&quot; argument to DateTime's truncate method, which is applied to a clone of the current value of the datetime attribute, which is then returned. Example:</p>  <pre>    $o-&gt;start_date('2004-05-22 04:32:01');
    # Equivalent to: 
    # $d = $o-&gt;start_date-&gt;clone-&gt;truncate(to =&gt; 'month')
    $d = $o-&gt;start_date(truncate =&gt; 'month');
    </pre> <p>If the datetime attribute is undefined, then undef is returned (i.e., no clone or call to truncate is made).</p> <p>If a valid datetime keyword is passed as an argument, the value will never be &quot;inflated&quot; but rather passed to the database <i>and</i> returned to other code unmodified. That means that the &quot;truncate&quot; and &quot;format&quot; calls described above will also return the datetime keyword unmodified. See the Rose::DB documentation for more information on datetime keywords.</p> </dd> 
<dt>&quot;get&quot;</dt> 
<dd>Creates an accessor method for a &quot;datetime&quot; attribute. This method behaves like the &quot;get_set&quot; method, except that the value cannot be set.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Creates a mutator method for a &quot;datetime&quot; attribute. This method behaves like the &quot;get_set&quot; method, except that a fatal error will occur if no arguments are passed. It also does not support the &quot;truncate&quot; and &quot;format&quot; parameters.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    use base 'Rose::DB::Object';
    use Rose::DB::Object::MakeMethods::Date
    (
      datetime =&gt; 
      [
        'start_date',
        'end_date'   =&gt; { default =&gt; '2005-01-30 12:34:56' }
        'other_date' =&gt; { type =&gt; 'datetime year to minute' },
      ],
    );
    ...
    $o-&gt;start_date('2/3/2004 8am');
    $dt = $o-&gt;start_date(truncate =&gt; 'day');
    # 01/30/2005 12:34:56
    print $o-&gt;end_date(format =&gt; '%m/%d/%Y %H:%M:%S'); 
    $o-&gt;other_date('2001-02-20 12:34:56');
    # 02/20/2001 12:34:00
    print $o-&gt;other_date(format =&gt; '%m/%d/%Y %H:%M:%S');
</pre> <dl> 
<dt><b>epoch</b></dt> 
<dd>Create get/set methods for an attribute that stores seconds since the Unix epoch.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;hires&quot;</dt> 
<dd>A boolean flag that indicates whether or not epoch values should be stored with fractional seconds. If true, then up to six (6) digits past the decimal point are preserved. The default is false.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt>&quot;time_zone&quot;</dt> 
<dd>The time zone name, which must be in a format that is understood by DateTime::TimeZone.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set method for an attribute that stores seconds since the Unix epoch. When setting the attribute, the value is passed through Rose::DateTime::Util's <b>parse_date()</b> function. If that fails, a fatal error will occur. <p>The time zone of the DateTime object that results from a successful parse is set to the value of the &quot;time_zone&quot; option, if defined. Otherwise, it is set to the server_time_zone value of the object's db attribute using DateTime's set_time_zone method.</p> <p>When saving to the database, the epoch or hires_epoch method will be called on the DateTime object, depending on the value of the &quot;hires&quot; option. (See above.)</p> <p>This method is designed to allow values to make a round trip from and back into the database without ever being &quot;inflated&quot; into DateTime objects. Any use of the attribute (get or set) outside the context of loading from or saving to the database will cause the value to be &quot;inflated&quot; using Rose::DateTime::Util's <b>parse_date()</b> function. If that fails, a fatal error will occur.</p> <p>If passed two arguments and the first argument is &quot;format&quot;, then the second argument is taken as a format string and passed to Rose::DateTime::Util's format_date function along with the current value of the attribute. Example:</p>  <pre>    $o-&gt;due_date('2004-05-22');
    print $o-&gt;due_date(format =&gt; '%A'); # &quot;Saturday&quot;
    </pre> <p>If passed two arguments and the first argument is &quot;truncate&quot;, then the second argument is taken as the value of the &quot;to&quot; argument to DateTime's truncate method, which is applied to a clone of the current value of the attribute, which is then returned. Example:</p>  <pre>    $o-&gt;due_date('2004-05-22');
    # Equivalent to: 
    # $d = $o-&gt;due_date-&gt;clone-&gt;truncate(to =&gt; 'month')
    $d = $o-&gt;due_date(truncate =&gt; 'month');
    </pre> <p>If the attribute is undefined, then undef is returned (i.e., no clone or call to truncate is made).</p> </dd> 
<dt>&quot;get&quot;</dt> 
<dd>Creates an accessor method an attribute that stores seconds since the Unix epoch. This method behaves like the &quot;get_set&quot; method, except that the value cannot be set.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Creates a mutator method for an attribute that stores seconds since the Unix epoch. This method behaves like the &quot;get_set&quot; method, except that a fatal error will occur if no arguments are passed. It also does not support the &quot;truncate&quot; and &quot;format&quot; parameters.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    use base 'Rose::DB::Object';
    use Rose::DB::Object::MakeMethods::Date
    (
      epoch =&gt; 
      [
        due_date    =&gt; { default =&gt; '2003-01-02 12:34:56' },
        event_start =&gt; { hires =&gt; 1 },
      ],
    );
    ...
    print $o-&gt;due_date(format =&gt; '%m/%d/%Y'); # 01/02/2003
    $dt = $o-&gt;due_date(truncate =&gt; 'week');
    $o-&gt;event_start('1980-10-11 6:00.123456');
    print $o-&gt;event_start(format =&gt; '%6N'); # 123456
</pre> <dl> 
<dt><b>timestamp</b></dt> 
<dd>Create get/set methods for &quot;timestamp&quot; (year, month, day, hour, minute, second, fractional seconds) attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. The default interface is &quot;get_set&quot;.</dd> 
<dt>&quot;time_zone&quot;</dt> 
<dd>A time zone name, which must be in a format that is understood by DateTime::TimeZone.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set method for a &quot;timestamp&quot; (year, month, day, hour, minute, second, fractional seconds) attribute. When setting the attribute, the value is passed through the parse_timestamp() method of the object's db attribute. If that fails, the value is passed to Rose::DateTime::Util's <b>parse_date()</b> function. If that fails, a fatal error will occur. <p>The time zone of the DateTime object that results from a successful parse is set to the value of the &quot;time_zone&quot; option, if defined. Otherwise, it is set to the server_time_zone value of the object's db attribute using DateTime's set_time_zone method.</p> <p>When saving to the database, the method will pass the attribute value through the format_timestamp method of the object's db attribute before returning it. Otherwise, the value is returned as-is.</p> <p>This method is designed to allow timestamp values to make a round trip from and back into the database without ever being &quot;inflated&quot; into DateTime objects. Any use of the attribute (get or set) outside the context of loading from or saving to the database will cause the value to be &quot;inflated&quot; using the parse_timestamp() method of the object's db attribute. If that fails, Rose::DateTime::Util's <b>parse_date()</b> function is tried. If that fails, a fatal error will occur.</p> <p>If passed two arguments and the first argument is &quot;format&quot;, then the second argument is taken as a format string and passed to Rose::DateTime::Util's format_date function along with the current value of the timestamp attribute. Example:</p>  <pre>    $o-&gt;start_date('2004-05-22 12:34:56.123');
    print $o-&gt;start_date(format =&gt; '%A'); # &quot;Saturday&quot;
    </pre> <p>If passed two arguments and the first argument is &quot;truncate&quot;, then the second argument is taken as the value of the &quot;to&quot; argument to DateTime's truncate method, which is applied to a clone of the current value of the timestamp attribute, which is then returned. Example:</p>  <pre>    $o-&gt;start_date('2004-05-22 04:32:01.456');
    # Equivalent to: 
    # $d = $o-&gt;start_date-&gt;clone-&gt;truncate(to =&gt; 'month')
    $d = $o-&gt;start_date(truncate =&gt; 'month');
    </pre> <p>If the timestamp attribute is undefined, then undef is returned (i.e., no clone or call to truncate is made).</p> <p>If a valid timestamp keyword is passed as an argument, the value will never be &quot;inflated&quot; but rather passed to the database <i>and</i> returned to other code unmodified. That means that the &quot;truncate&quot; and &quot;format&quot; calls described above will also return the timestamp keyword unmodified. See the Rose::DB documentation for more information on timestamp keywords.</p> </dd> 
<dt>&quot;get&quot;</dt> 
<dd>Creates an accessor method for a &quot;timestamp&quot; (year, month, day, hour, minute, second, fractional seconds) attribute. This method behaves like the &quot;get_set&quot; method, except that the value cannot be set.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Creates a mutator method for a &quot;timestamp&quot; (year, month, day, hour, minute, second, fractional seconds) attribute. This method behaves like the &quot;get_set&quot; method, except that a fatal error will occur if no arguments are passed. It also does not support the &quot;truncate&quot; and &quot;format&quot; parameters.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    use base 'Rose::DB::Object';
    use Rose::DB::Object::MakeMethods::Date
    (
      timestamp =&gt; 
      [
        'start_date',
        'end_date' =&gt; { default =&gt; '2005-01-30 12:34:56.123' }
      ],
    );
    ...
    $o-&gt;start_date('2/3/2004 8am');
    $dt = $o-&gt;start_date(truncate =&gt; 'day');
    # 01/30/2005 12:34:56.12300
    print $o-&gt;end_date(format =&gt; '%m/%d/%Y %H:%M:%S.%5N');
</pre> <dl> 
<dt><b>timestamp_without_time_zone</b></dt> 
<dd>This is identical to the timestamp method described above, but with the &quot;time_zone&quot; parameter always set to the value &quot;floating&quot;. Any attempt to set the &quot;time_zone&quot; parameter explicitly will cause a fatal error.</dd> 
<dt><b>timestamp_with_time_zone</b></dt> 
<dd>Create get/set methods for &quot;timestamp with time zone&quot; (year, month, day, hour, minute, second, fractional seconds, time zone) attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. The default interface is &quot;get_set&quot;.</dd> 
<dt>&quot;time_zone&quot;</dt> 
<dd>A time zone name, which must be in a format that is understood by DateTime::TimeZone.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set method for a &quot;timestamp with time zone&quot; (year, month, day, hour, minute, second, fractional seconds, time zone) attribute. When setting the attribute, the value is passed through the parse_timestamp_with_timezone() method of the object's db attribute. If that fails, the value is passed to Rose::DateTime::Util's <b>parse_date()</b> function. If that fails, a fatal error will occur. <p>The time zone of the DateTime object will be set according to the successful parse of the &quot;timestamp with time zone&quot; value. If the &quot;time_zone&quot; option is set, then the time zone of the DateTime object is set to this value. Note that this happens <i>after</i> the successful parse, which means that this operation may change the time and/or date according to the difference between the time zone of the value as originally parsed and the new time zone set according to the &quot;time_zone&quot; option.</p> <p>When saving to the database, the method will pass the attribute value through the format_timestamp_with_timezone method of the object's db attribute before returning it. Otherwise, the value is returned as-is.</p> <p>This method is designed to allow timestamp values to make a round trip from and back into the database without ever being &quot;inflated&quot; into DateTime objects. Any use of the attribute (get or set) outside the context of loading from or saving to the database will cause the value to be &quot;inflated&quot; using the parse_timestamp_with_time_zone() method of the object's db attribute. If that fails, Rose::DateTime::Util's <b>parse_date()</b> function is tried. If that fails, a fatal error will occur.</p> <p>If passed two arguments and the first argument is &quot;format&quot;, then the second argument is taken as a format string and passed to Rose::DateTime::Util's format_date function along with the current value of the timestamp attribute. Example:</p>  <pre>    $o-&gt;start_date('2004-05-22 12:34:56.123');
    print $o-&gt;start_date(format =&gt; '%A'); # &quot;Saturday&quot;
    </pre> <p>If passed two arguments and the first argument is &quot;truncate&quot;, then the second argument is taken as the value of the &quot;to&quot; argument to DateTime's truncate method, which is applied to a clone of the current value of the timestamp attribute, which is then returned. Example:</p>  <pre>    $o-&gt;start_date('2004-05-22 04:32:01.456');
    # Equivalent to: 
    # $d = $o-&gt;start_date-&gt;clone-&gt;truncate(to =&gt; 'month')
    $d = $o-&gt;start_date(truncate =&gt; 'month');
    </pre> <p>If the timestamp attribute is undefined, then undef is returned (i.e., no clone or call to truncate is made).</p> <p>If a valid timestamp keyword is passed as an argument, the value will never be &quot;inflated&quot; but rather passed to the database <i>and</i> returned to other code unmodified. That means that the &quot;truncate&quot; and &quot;format&quot; calls described above will also return the timestamp keyword unmodified. See the Rose::DB documentation for more information on timestamp keywords.</p> </dd> 
<dt>&quot;get&quot;</dt> 
<dd>Creates an accessor method for a &quot;timestamp with time zone&quot; (year, month, day, hour, minute, second, fractional seconds, time zone) attribute. This method behaves like the &quot;get_set&quot; method, except that the value cannot be set.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Creates a mutator method for a &quot;timestamp with time zone&quot; (year, month, day, hour, minute, second, fractional seconds, time zone) attribute. This method behaves like the &quot;get_set&quot; method, except that a fatal error will occur if no arguments are passed. It also does not support the &quot;truncate&quot; and &quot;format&quot; parameters.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    use base 'Rose::DB::Object';
    use Rose::DB::Object::MakeMethods::Date
    (
      timestamp_with_timezone =&gt; 
      [
        'start_date',
        'end_date' =&gt; { default =&gt; '2005-01-30 12:34:56.123' }
      ],
    );
    ...
    $o-&gt;start_date('2/3/2004 8am');
    $dt = $o-&gt;start_date(truncate =&gt; 'day');
    # 01/30/2005 12:34:56.12300
    print $o-&gt;end_date(format =&gt; '%m/%d/%Y %H:%M:%S.%5N');
</pre> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
