---
title: "BSON::Time(3)"
name: "bson-time"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-time/"
description: "BSON::Time – BSON type wrapper for date and time"
---

<p>BSON::Time – BSON type wrapper for date and time</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>SYNOPSIS</h2>
<pre><code>    use BSON::Types ':all';
    bson_time();        # now
    bson_time( $secs ); # floating point seconds since epoch</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a BSON type wrapper for a 64-bit date-time value in the form of milliseconds since the Unix epoch (UTC only).</p>
<p>On a Perl without 64-bit integer support, the value must be a Math::BigInt object.</p> <h2>ATTRIBUTES</h2> <h3>value</h3>
<p>A integer representing milliseconds since the Unix epoch. The default is 0.</p> <h2>METHODS</h2> <h3>epoch</h3>
<p>Returns the number of seconds since the epoch (i.e. a floating-point value).</p> <h3>as_iso8601</h3>
<p>Returns the &quot;value&quot; as an ISO-8601 formatted string of the form &quot;YYYY-MM-DDThh:mm:ss.sssZ&quot;. The fractional seconds will be omitted if they are zero.</p> <h3>as_datetime</h3>
<p>Loads DateTime and returns the &quot;value&quot; as a DateTime object.</p> <h3>as_datetime_tiny</h3>
<p>Loads DateTime::Tiny and returns the &quot;value&quot; as a DateTime::Tiny object.</p> <h3>as_mango_time</h3>
<p>Loads Mango::BSON::Time and returns the &quot;value&quot; as a Mango::BSON::Time object.</p> <h3>as_time_moment</h3>
<p>Loads Time::Moment and returns the &quot;value&quot; as a Time::Moment object.</p> <h3>TO_JSON</h3>
<p>Returns a string formatted by &quot;as_iso8601&quot;.</p>
<p>If the &quot;BSON_EXTJSON&quot; option is true, it will instead be compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>
<p>If the &quot;BSON_EXTJSON&quot; environment variable is true and the &quot;BSON_EXTJSON_RELAXED&quot; environment variable is false, returns a hashref compatible with MongoDB's extended JSON &lt;https://github.com/mongodb/specifications/blob/master/source/extended-json.rst&gt; format, which represents it as a document as follows:</p>

<pre>    {&quot;$date&quot; : { &quot;$numberLong&quot;: &quot;22337203685477580&quot; } }
</pre>
<p>If the &quot;BSON_EXTJSON&quot; and &quot;BSON_EXTJSON_RELAXED&quot; environment variables are both true, then it will return a hashref with an ISO-8601 string for dates after the Unix epoch and before the year 10,000 and a $numberLong style value otherwise.</p>

<pre>    {&quot;$date&quot; : &quot;2012-12-24T12:15:30.500Z&quot;}
    {&quot;$date&quot; : { &quot;$numberLong&quot;: &quot;-10000000&quot; } }
</pre> <h2>OVERLOADING</h2>
<p>Both numification (&quot;0+&quot;) and stringification (&quot;&quot;) are overloaded to return the result of &quot;epoch&quot;. Numeric comparison and string comparison are overloaded based on those and fallback overloading is enabled.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
