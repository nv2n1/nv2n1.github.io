---
title: "Rose::DB::Object::MakeMethods::Time(3)"
name: "rose-db-object-makemethods-time"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-makemethods-time/"
description: "Rose::DB::Object::MakeMethods::Time – Create time-related methods for Rose::DB::Object-derived objects."
---

<p>Rose::DB::Object::MakeMethods::Time – Create time-related methods for Rose::DB::Object-derived objects.</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyDBObject;
    use base 'Rose::DB::Object';
    use Rose::DB::Object::MakeMethods::Time
    (
      interval =&gt; 
      [
        t1 =&gt; { scale =&gt; 6 },
        t2 =&gt; { default =&gt; '3 days 6 minutes 5 seconds' },
      ],
      time =&gt;
      [
        start =&gt; { scale =&gt; 5 },
        end   =&gt; { default =&gt; '12:34:56' },
      ],
    );
    ...
    $o-&gt;t1('5 minutes 0.003 seconds');
    $dt_dur = $o-&gt;t1; # DateTime::Duration object
    print $o-&gt;t1-&gt;minutes;    # 5
    print $o-&gt;t1-&gt;nanosecond; # 3000000
    $o-&gt;start('12:34:56.12345');
    print $o-&gt;start-&gt;nanosecond; # 123450000
    print $o-&gt;start-&gt;as_string;  # 12:34:56.12345
    $o-&gt;end('6pm');
    $tc = $o-&gt;end; # Time::Clock object
    print $o-&gt;end-&gt;hour; # 18
    print $o-&gt;end-&gt;ampm; # PM
    print $o-&gt;end-&gt;format('%I:%M %p'); # 6:00 PM
    $o-&gt;end-&gt;add(hours =&gt; 1);
    print $o-&gt;end-&gt;format('%I:%M %p'); # 7:00 PM</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Rose::DB::Object::MakeMethods::Time&quot; creates methods that deal with times, and inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below.</p>
<p>All method types defined by this module are designed to work with objects that are subclasses of (or otherwise conform to the interface of) Rose::DB::Object. In particular, the object is expected to have a db method that returns a Rose::DB-derived object. See the Rose::DB::Object documentation for more details.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>interval</b></dt> 
<dd>Create get/set methods for interval (years, months, days, hours, minutes, seconds) attributes.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt>&quot;end_of_month_mode&quot;</dt> 
<dd>This mode determines how math is done on duration objects. If defined, the &quot;end_of_month&quot; setting for each DateTime::Duration object created by this method will be set to the specified mode. Otherwise, the &quot;end_of_month&quot; parameter will not be passed to the DateTime::Duration constructor. <p>Valid modes are &quot;wrap&quot;, &quot;limit&quot;, and &quot;preserve&quot;. See the documentation for DateTime::Duration for a full explanation.</p> </dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt>&quot;scale&quot;</dt> 
<dd>An integer number of places past the decimal point preserved for fractional seconds. Defaults to 0.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set method for a interval (years, months, days, hours, minutes, seconds) attribute. When setting the attribute, the value is passed through the parse_interval method of the object's db attribute. If that fails, a fatal error will occur. <p>When saving to the database, the method will pass the attribute value through the format_interval method of the object's db attribute before returning it.</p> <p>This method is designed to allow interval values to make a round trip from and back into the database without ever being &quot;inflated&quot; into DateTime::Duration objects. Any use of the attribute (get or set) outside the context of loading from or saving to the database will cause the value to be &quot;inflated&quot; using the parse_interval method of the object's db attribute.</p> </dd> 
<dt>&quot;get&quot;</dt> 
<dd>Creates an accessor method for a interval (years, months, days, hours, minutes, seconds) attribute. This method behaves like the &quot;get_set&quot; method, except that the value cannot be set.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Creates a mutator method for a interval (years, months, days, hours, minutes, seconds) attribute. This method behaves like the &quot;get_set&quot; method, except that a fatal error will occur if no arguments are passed.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    use base 'Rose::DB::Object';
    use Rose::DB::Object::MakeMethods::Time
    (
      time =&gt; 
      [
        't1' =&gt; { scale =&gt; 6 },
        't2' =&gt; { default =&gt; '3 days 6 minutes 5 seconds' },
      ],
    );
    ...
    $o-&gt;t1('5 minutes 0.003 seconds');
    $dt_dur = $o-&gt;t1; # DateTime::Duration object
    print $o-&gt;t1-&gt;minutes;    # 5
    print $o-&gt;t1-&gt;nanosecond; # 3000000
</pre> <dl> 
<dt><b>time</b></dt> 
<dd>Create get/set methods for time (hours, minutes, seconds) attributes. Fractional seconds up to nanosecond precision are supported.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;default&quot;</dt> 
<dd>Determines the default value of the attribute.</dd> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Choose the interface. The default is &quot;get_set&quot;.</dd> 
<dt>&quot;scale&quot;</dt> 
<dd>An integer number of places past the decimal point preserved for fractional seconds. Defaults to 0. The maximum value is 9.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set method for a time attribute. When setting the attribute, the value is passed through the parse_time method of the object's db attribute. If that fails, a fatal error will occur. <p>When saving to the database, the method will pass the attribute value through the format_time method of the object's db attribute before returning it.</p> <p>This method is designed to allow time values to make a round trip from and back into the database without ever being &quot;inflated&quot; into Time::Clock objects. Any use of the attribute (get or set) outside the context of loading from or saving to the database will cause the value to be &quot;inflated&quot; using the parse_time method of the object's db attribute.</p> </dd> 
<dt>&quot;get&quot;</dt> 
<dd>Creates an accessor method for a time attribute. This method behaves like the &quot;get_set&quot; method, except that the value cannot be set.</dd> 
<dt>&quot;set&quot;</dt> 
<dd>Creates a mutator method for a time attribute. This method behaves like the &quot;get_set&quot; method, except that a fatal error will occur if no arguments are passed.</dd>
</dl>  <p>Example:</p>

<pre>    package MyDBObject;
    use base 'Rose::DB::Object';
    use Rose::DB::Object::MakeMethods::Time
    (
      time =&gt;
      [
        start =&gt; { scale =&gt; 5 },
        end   =&gt; { default =&gt; '12:34:56' },
      ],
    );
    ...
    $o-&gt;start('12:34:56.12345');
    print $o-&gt;start-&gt;nanosecond; # 123450000
    print $o-&gt;start-&gt;as_string;  # 12:34:56.12345
    $o-&gt;end('6pm');
    $tc = $o-&gt;end; # Time::Clock object
    print $o-&gt;end-&gt;hour; # 18
    print $o-&gt;end-&gt;ampm; # PM
    print $o-&gt;end-&gt;format('%I:%M %p'); # 6:00 PM
    $o-&gt;end-&gt;add(hours =&gt; 1);
    print $o-&gt;end-&gt;format('%I:%M %p'); # 7:00 PM
</pre> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
