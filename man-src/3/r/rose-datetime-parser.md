---
title: "Rose::DateTime::Parser(3)"
name: "rose-datetime-parser"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-datetime-parser/"
description: "Rose::DateTime::Parser – DateTime parser object."
---

<p>Rose::DateTime::Parser – DateTime parser object.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DateTime::Parser;
  $parser = Rose::DateTime::Parser-&gt;new(time_zone =&gt; 'UTC');
  $dt = $parser-&gt;parse_date('4/30/2001 8am')
    or warn $parser-&gt;error;</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DateTime::Parser encapsulates a particular kind of call to Rose::DateTime::Util's parse_date and parse_european_date functions. The object maintains the desired time zone, which is then passed to each call.</p>
<p>This class inherits from, and follows the conventions of, Rose::Object. See the Rose::Object documentation for more information.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Constructs a new Rose::DateTime::Parser object based on PARAMS, where PARAMS are name/value pairs. Any object method is a valid parameter name.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>error [ERROR]</b></dt> 
<dd>Get or set the error message string.</dd> 
<dt><b>european [BOOL]</b></dt> 
<dd>Get or set a boolean value that controls how the parse_date method will interpret &quot;xx/xx/xxxx&quot; dates: either month/day/year or year/month/day. <p>If true, then the parse_date method will pass its arguments to Rose::DateTime::Util's parse_european_date function, which interprets such dates as &quot;dd/mm/yyyy&quot;.</p> <p>If false, then the parse_date method will temporarily <b>force</b> non-European date parsing and then call Rose::DateTime::Util's parse_date function, which will interpret the date as &quot;mm/dd/yyyy&quot;.</p> <p>This attribute defaults to the value returned by the Rose::DateTime::Util-&gt;european_dates class method called <i>at the time the Rose::DateTime::Parser object is constructed</i>.</p> <p>If the BOOL argument is undefined (instead of &quot;false, but defined&quot;) then the attribute will return to its default value by calling the Rose::DateTime::Util-&gt;european_dates class method again. To unambiguously set the attribute to true or false, pass a defined value like 1 or 0.</p> </dd> 
<dt><b>parse_date STRING</b></dt> 
<dd>Attempt to parse STRING by passing it to Rose::DateTime::Util's parse_date or parse_european_date function. The choice is controlled by the european attribute. <p>If parsing is successful, the resulting DateTime object is returned. Otherwise, error is set and false is returned.</p> </dd> 
<dt><b>parse_datetime STRING</b></dt> 
<dd>This method is an alias for <b>parse_date()</b></dd> 
<dt><b>parse_european_date STRING</b></dt> 
<dd>Attempt to parse STRING by passing it to Rose::DateTime::Util's parse_european_date function (regardless of the value of the european attribute). If parsing is successful, the resulting DateTime object is returned. Otherwise, error is set and false is returned.</dd> 
<dt><b>time_zone [STRING]</b></dt> 
<dd>Get or set the time zone string passed to Rose::DateTime::Util's parse_date function. Defaults to the value returned by the Rose::DateTime::Util-&gt;time_zone class method.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
