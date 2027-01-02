---
title: "wmclockmon-cal(1)"
name: "wmclockmon-cal"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wmclockmon-cal/"
description: "wmclockmon-cal – A calendar to use with wmclockmon"
---

<p>wmclockmon-cal – A calendar to use with wmclockmon</p>

 <h2>SYNOPSIS</h2>
<pre><code>wmclockmon-cal [-h] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>wmclockmon-cal</b> command.</p>
<p><b>wmclockmon-cal</b> is a program that displays a calendar and TODO list with wmclockmon.</p>
<p>A calendar/TODO list can contain special lines that will be taken as alarms for <b>wmclockmon</b>. An alarm line MUST begin with an @, then contain the time (hours and minutes un 24h format) and, at least, the message, such as :</p>
<dl> 
<dt>@ 09:20 Prepare for RDV hairdresser at 9:30...</dt> 

</dl> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options is included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>show help text and exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>show program version and exit.   </dd>
</dl> <h2>FILE</h2>
<p><b>wmclockmon-cal</b> uses files in ~/.wmclockmoncal/. Each file contain a day's TODO list. Calendar files are all in form of yyyy-mm-dd. Yearly files are in form of XXXX-mm-dd and monthly files are in form of XXXX-XX-dd. There are currently no weekly files since weekly alarms are in wmclockmon's configuration file.</p>

 <h2>SEE ALSO</h2>
<p>wmclockmon(1), wmclockmon-config(1)</p>

 <h2>AUTHOR</h2>
<p>WMClockMon-cal was written by Thomas Nemeth &lt;tnemeth@free.fr&gt;.</p>
