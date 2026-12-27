---
title: "Time::localtime(3)"
name: "time-localtime"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-localtime/"
description: "Time::localtime – by-name interface to Perl's built-in localtime() function"
---

<p>Time::localtime – by-name interface to Perl's built-in localtime() function</p> <h2>SYNOPSIS</h2>
<pre><code> use Time::localtime;
 printf "Year is %d\n", localtime-&gt;year() + 1900;
 $now = ctime();
 use Time::localtime;
 use File::stat;
 $date_string = ctime(stat($file)-&gt;mtime);</code></pre><h2>DESCRIPTION</h2>
<p>This module's default exports override the core <b>localtime()</b> function, replacing it with a version that returns &quot;Time::tm&quot; objects. This object has methods that return the similarly named structure field name from the C's tm structure from <i>time.h</i>; namely sec, min, hour, mday, mon, year, wday, yday, and isdst.</p>
<p>You may also import all the structure fields directly into your namespace as regular variables using the :FIELDS import tag. (Note that this still overrides your core functions.) Access these fields as variables named with a preceding &quot;tm_&quot; in front their method names. Thus, &quot;$tm_obj-&gt;mday()&quot; corresponds to $tm_mday if you import the fields.</p>
<p>The <b>ctime()</b> function provides a way of getting at the scalar sense of the original <b>CORE::localtime()</b> function.</p>
<p>To access this functionality without the core overrides, pass the &quot;use&quot; an empty import list, and then access function functions with their full qualified names. On the other hand, the built-ins are still available via the &quot;CORE::&quot; pseudo-package.</p> <h2>NOTE</h2>
<p>While this class is currently implemented using the Class::Struct module to build a struct-like class, you shouldn't rely upon this.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p>
