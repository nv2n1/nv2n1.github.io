---
title: "stWriteTime(3)"
name: "stwritetime"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stwritetime/"
description: "stMktime, stWriteTime – date and time handling"
---

<p>stMktime, stWriteTime – date and time handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;config.h&gt;
#include &lt;sttk.h.h&gt;
time_t stMktime (char *string);
char* stWriteTime (time_t date);</code></pre><h2>DESCRIPTION</h2>
<p><i>stMktime</i> scans the given <i>string</i> and tries to read a date and time from it. It understands various formats of date strings. The following is a list of all valid formats, optional parts in brackets.</p>
<dl> 
<dt>[Tue] Jan 5[,] [19]93</dt> 
<dd>This includes the standard <a href="/docs/linux/man/3-asctime/">asctime</a>(3) format.</dd> 
<dt>Jan 5</dt> 
<dd>With no year given, the year defaults to the current year.</dd> 
<dt>[19]93/01/05</dt> 
<dd>This notation requires month and day represented by exactly two digits.</dd> 
<dt>5.1.[19]93</dt> 
<dd>This is the usual German notation.</dd> 
<dt>5.1.</dt> 
<dd>German notation referencing the current year.</dd>
</dl>
<p>A certain time, given together with the date must always have the following form.</p>
<dl> 
<dt>hours:minutes[:seconds]</dt> 
<dd>Each of the fields must be an integer value within the proper range (hours: 0-23, minutes and seconds: 0-59). Values below 10 may be written as one digit numbers.</dd>
</dl>
<p>The time value may be placed anywhere in the date string: at the beginning, at the end, or somewhere in the middle. Any amount of whitespace may be given between a field of the time value and the separating colon. The time is always considered to be local time.</p>
<p><i>stWriteTime</i> generates a time string similar to <a href="/docs/linux/man/3-asctime/">asctime</a>(3) from its <i>date</i> argument.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-asctime/">asctime</a>(3)</p> <h2>BUGS</h2>
<p>Time Zone Names within the time string (like `MET') are not handled properly. In most cases they will cause a failure.</p>
