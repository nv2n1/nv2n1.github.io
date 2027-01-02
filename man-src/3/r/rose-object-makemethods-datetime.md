---
title: "Rose::Object::MakeMethods::DateTime(3)"
name: "rose-object-makemethods-datetime"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-object-makemethods-datetime/"
description: "Rose::Object::MakeMethods::DateTime – Create methods that store DateTime objects."
---

<p>Rose::Object::MakeMethods::DateTime – Create methods that store DateTime objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Rose::Object::MakeMethods::DateTime
  (
    datetime =&gt; 
    [
      'birthday',
      'arrival' =&gt; { tz =&gt; 'UTC' }
    ],
  );
  ...
  $obj = MyObject-&gt;new(birthday =&gt; '1/24/1984 1am');
  $dt = $obj-&gt;birthday; # DateTime object
  $bday = $obj-&gt;birthday(format =&gt; '%B %E'); # 'January 24th'
  # Shortcut for $obj-&gt;birthday-&gt;clone-&gt;truncate(to =&gt; 'month');
  $month = $obj-&gt;birthday(truncate =&gt; 'month');
  $obj-&gt;birthday('blah');       # croaks - invalid date!
  $obj-&gt;birthday('1999-04-31'); # croaks - invalid date!</code></pre><h2>DESCRIPTION</h2>
<p>Rose::Object::MakeMethods::DateTime is a method maker that inherits from Rose::Object::MakeMethods. See the Rose::Object::MakeMethods documentation to learn about the interface. The method types provided by this module are described below. All methods work only with hash-based objects.</p> <h2>METHODS TYPES</h2>
<dl> 
<dt><b>datetime</b></dt> 
<dd>Create get/set methods for scalar attributes that store DateTime objects.</dd>
</dl> <dl> 
<dt>Options</dt> 

</dl> <dl> 
<dt>&quot;hash_key&quot;</dt> 
<dd>The key inside the hash-based object to use for the storage of this attribute. Defaults to the name of the method.</dd> 
<dt>&quot;init_method&quot;</dt> 
<dd>The name of the method to call when initializing the value of an undefined attribute. This option is only applicable when using the &quot;get_set_init&quot; interface. Defaults to the method name with the prefix &quot;init_&quot; added. <p>This method should return a value that can be parsed by Rose::DateTime::Util's the <b>parse_date()</b> function. If the return value is a DateTime object, it will have its time zone set (see the &quot;tz&quot; option below) using DateTime's <b>set_time_zone()</b> method.</p> </dd> 
<dt>&quot;interface&quot;</dt> 
<dd>Chooses one of the two possible interfaces. Defaults to &quot;get_set&quot;.</dd> 
<dt>&quot;tz&quot;</dt> 
<dd>The time zone of the DateTime object to be stored. If present, this value will be passed as the second argument to Rose::DateTime::Util's the <b>parse_date()</b> function when creating DateTime objects for storage. If absent, DateTime objects will use the default time zone of the Rose::DateTime::Util class, which is set by Rose::DateTime::Util's <b>time_zone()</b> class method. See the Rose::DateTime::Util documentation for more information.</dd>
</dl> 
<dl> 
<dt>Interfaces</dt> 

</dl> <dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Creates a get/set accessor method for an object attribute that stores a DateTime object. <p>When called with a single argument, the argument is passed through Rose::DateTime::Util's <b>parse_date()</b> function in order to create the DateTime object that is stored. The current value of the attribute is returned. Passing a value that is not understood by Rose::DateTime::Util's <b>parse_date()</b> function causes a fatal error.</p> <p>When called with two arguments and the first argument is the string 'format', then the second argument is taken as a format specifier which is passed to Rose::DateTime::Util's <b>format_date()</b> function. The formatted string is returned. In other words, this:</p>  <pre>    $obj-&gt;birthday(format =&gt; '%m/%d/%Y');
    </pre> <p>Is just a shortcut for this:</p>  <pre>    Rose::DateTime::Util::format_date($obj-&gt;birthday, 
                                      '%m/%d/%Y');
    </pre> <p>When called with two arguments and the first argument is the string 'truncate', then the second argument is taken as a truncation specifier which is passed to DateTime's <b>truncate()</b> method called on a clone of the existing DateTime object. The cloned, truncated DateTime object is returned. In other words, this:</p>  <pre>    $obj-&gt;birthday(truncate =&gt; 'month');
    </pre> <p>Is just a shortcut for this:</p>  <pre>    $obj-&gt;birthday-&gt;clone-&gt;truncate(to =&gt; 'month');
    </pre> <p>Passing more than two arguments or passing two arguments where the first argument is not 'format' or 'truncate' will cause a fatal error.</p> </dd> 
<dt>&quot;get_set_init&quot;</dt> 
<dd>Behaves like the &quot;get_set&quot; interface unless the value of the attribute is undefined. In that case, the method specified by the &quot;init_method&quot; option is called, the return value is passed through Rose::DateTime::Util's <b>parse_date()</b> function, and the attribute is set to the return value. An init method that returns a value that is not understood by Rose::DateTime::Util's <b>parse_date()</b> function will cause a fatal error.</dd>
</dl>  <p>Example:</p>

<pre>    package MyObject;
    use Rose::Object::MakeMethods::DateTime
    (
      datetime =&gt; 
      [
        'birthday',
        'arrival' =&gt; { tz =&gt; 'UTC' }
      ],
      'datetime --get_set_init' =&gt;
      [
        'departure' =&gt; { tz =&gt; 'UTC' }
      ],
    );
    sub init_departure 
    {
      DateTime-&gt;new(month =&gt; 1, 
                    day   =&gt; 10,
                    year  =&gt; 2000,
                    time_zone =&gt; 'America/Chicago');
    }
    ...
    $obj = MyObject-&gt;new(birthday =&gt; '1/24/1984 1am');
    $dt = $obj-&gt;birthday; # DateTime object
    $bday = $obj-&gt;birthday(format =&gt; '%B %E'); # 'January 24th'
    # Shortcut for $obj-&gt;birthday-&gt;clone-&gt;truncate(to =&gt; 'month');
    $month = $obj-&gt;birthday(truncate =&gt; 'month');
    $obj-&gt;birthday('blah');       # croaks - invalid date!
    $obj-&gt;birthday('1999-04-31'); # croaks - invalid date!
    # DateTime object with time zone set to UTC
    $dt = $obj-&gt;arrival('2005-21-01 4pm');
    # DateTime object with time zone set to UTC, not America/Chicago!
    #   Start with 2000-01-10T00:00:00 America/Chicago,
    #   then set_time_zone('UTC'), 
    #   which results in: 2000-01-10T06:00:00 UTC
    $dt = $obj-&gt;departure;
    print $dt; # &quot;2000-01-10T06:00:00&quot;
</pre> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
