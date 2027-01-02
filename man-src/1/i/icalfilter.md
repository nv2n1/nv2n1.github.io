---
title: "icalfilter(1)"
name: "icalfilter"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icalfilter/"
description: "icalfilter – filter an iCalendar file based on class and/or category"
---

<p>icalfilter – filter an iCalendar file based on class and/or category</p> <h2>SYNOPSIS</h2>
<pre><code>ical2html [options] input output</code></pre><h2>DESCRIPTION</h2>
<p>./icalfilter: unrecognized option '--help'</p>
<dl> 
<dt><b>-p</b>, <b>--class</b>=<i>CLASS</i></dt> 
<dd>only (PUBLIC, CONFIDENTIAL, PRIVATE, NONE)</dd> 
<dt><b>-P</b>, <b>--not-class</b>=<i>CLASS</i></dt> 
<dd>exclude (PUBLIC, CONFIDENTIAL, PRIVATE, NONE)</dd> 
<dt><b>-c</b>, <b>--category</b>=<i>CATEGORY</i></dt> 
<dd>only events of this category</dd> 
<dt><b>-C</b>, <b>--not-category</b>=<i>CATEGORY</i></dt> 
<dd>exclude events of this category</dd> 
<dt><b>--add-category</b>=<i>CATEGORY</i></dt> 
<dd>add category to output events</dd>
<dd>input and output are iCalendar files</dd></dl>
