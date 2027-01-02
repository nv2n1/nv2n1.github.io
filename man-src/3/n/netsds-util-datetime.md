---
title: "NetSDS::Util::DateTime(3)"
name: "netsds-util-datetime"
section: "3"
letter: "n"
url: "/docs/linux/man/3-netsds-util-datetime/"
description: "NetSDS::Util::DateTime – common date/time processing routines"
---

<p>NetSDS::Util::DateTime – common date/time processing routines</p> <h2>SYNOPSIS</h2>
<pre><code>        use NetSDS::Util::DateTime;
        print "Current date: " . date_now();</code></pre><h2>DESCRIPTION</h2>
<p>This package provides set of routines for date and time processing.</p> <h2>EXPORTED FUNCTIONS</h2>
<dl> 
<dt><b>date_now_array([TIME])</b></dt> 
<dd>Returns array of date items for given date. If source date is not set current date used.</dd> 
<dt><b>date_now([TIME])</b></dt> 
<dd>Return [given] date as string.  <pre>    2001-12-23 14:39:53
    </pre> </dd> 
<dt><b>date_now_iso8601([TIME])</b></dt> 
<dd>Return date as ISO 8601 string.  <pre>    20011223T14:39:53Z
    </pre> <p>&lt;http://en.wikipedia.org/wiki/ISO_8601&gt; &lt;http://www.w3.org/TR/NOTE-datetime&gt;</p> </dd> 
<dt><b>date_strip(DATE)</b></dt> 
<dd>Trim miliseconds from date.</dd> 
<dt><b>date_date(DATE)</b></dt> 
<dd>Trim time part from date.</dd> 
<dt><b>date_time(DATE)</b></dt> 
<dd>Trim date part from date.</dd> 
<dt><b>time_from_string($string)</b></dt> 
<dd>Return parsed date/time structure.</dd> 
<dt><b>date_from_string($string)</b></dt> 
<dd>Return date from string representation.</dd> 
<dt><b>date_inc([INCREMENT, [TIME]])</b></dt> 
<dd>Return date incremented with given number of seconds.</dd> 
<dt><b>date_inc_string([INCREMENT, [TIME]])</b></dt> 
<dd>Return string representation of date incremented with given number of seconds.</dd>
</dl> <h2>EXAMPLES</h2>
<p>None yet</p> <h2>BUGS</h2>
<p>Unknown yet</p> <h2>SEE ALSO</h2>
<p>Date::Parse, Date::Format</p> <h2>TODO</h2>
<p>Import stuff from Wono project</p> <h2>AUTHOR</h2>
<p>Valentyn Solomko &lt;val@pere.org.ua&gt;</p>
<p>Michael Bochkaryov &lt;misha@rattler.kiev.ua&gt;</p>
