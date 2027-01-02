---
title: "ical2html(1)"
name: "ical2html"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ical2html/"
description: "ical2html – create an HTML table from icalendar data"
---

<p>ical2html – create an HTML table from icalendar data</p> <h2>SYNOPSIS</h2>
<pre><code>ical2html [options] start duration [file]</code></pre><h2>DESCRIPTION</h2>
<p>./ical2html: unrecognized option '--help'</p>
<dl> 
<dt><b>-p</b>, <b>--class</b>=<i>CLASS</i></dt> 
<dd>only (PUBLIC, CONFIDENTIAL, PRIVATE, NONE)</dd> 
<dt><b>-P</b>, <b>--not-class</b>=<i>CLASS</i></dt> 
<dd>exclude (PUBLIC, CONFIDENTIAL, PRIVATE, NONE)</dd> 
<dt><b>-c</b>, <b>--category</b>=<i>CATEGORY</i></dt> 
<dd>only events of this category</dd> 
<dt><b>-C</b>, <b>--not-category</b>=<i>CATEGORY</i></dt> 
<dd>exclude events of this category</dd> 
<dt><b>-d</b>, <b>--description</b></dt> 
<dd>include event's long description in a &lt;PRE&gt;</dd> 
<dt><b>-l</b>, <b>--location</b></dt> 
<dd>include event's location in that &lt;PRE&gt;</dd> 
<dt><b>-t</b>, <b>--title</b>=<i>TEXT</i></dt> 
<dd>use text for HTML title</dd> 
<dt><b>-f</b>, <b>--footer</b>=<i>TEXT</i></dt> 
<dd>add text at the bottom of the HTML file</dd> 
<dt><b>-T</b>, <b>--today</b></dt> 
<dd>mark current day with #today in HTML file</dd> 
<dt><b>-z</b>, <b>--timezone</b>=<i>country</i>/city</dt> 
<dd>adjust for this timezone (default: GMT)</dd> 
<dt><b>-m</b>, <b>--monday</b></dt> 
<dd>draw Monday as first week day (Sunday is default)</dd>
<dd>start is of the form yyyymmdd, e.g., 20020927 (27 Sep 2002) duration is in days or weeks, e.g., P5W (5 weeks) or P60D (60 days) file is an iCalendar file, default is standard input</dd></dl>
