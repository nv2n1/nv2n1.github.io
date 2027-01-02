---
title: "lp-bug-dupe-properties(1)"
name: "lp-bug-dupe-properties"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lp-bug-dupe-properties/"
description: "lp-bug-dupe-properties – find duplicate Launchpad bug reports"
---

<p>lp-bug-dupe-properties – find duplicate Launchpad bug reports</p>
 <h2>SYNOPSIS</h2>
<pre><code>lp-bug-dupe-properties [OPTION]</code></pre><h2>DESCRIPTION</h2>
<p><b>lp-bug-dupe-properties</b> displays information such as date, tags, and Ubuntu release information for duplicate Launchpad bugs. It also allows you to filter by certain apport keys.</p>
 <h2>OPTIONS</h2>
<p>Listed below are the command line options for <b>lp-bug-dupe-properties</b>:</p>
<dl> 
<dt><b>-r</b>, <b>--reporter</b></dt> 
<dd>Display reporter of duplicates</dd> 
<dt><b>-m , --month</b></dt> 
<dd>Display month duplicates were reported</dd> 
<dt><b>-d , --day</b></dt> 
<dd>Display day duplicates were reported</dd> 
<dt><b>-t , --tags</b></dt> 
<dd>Display tags of duplicates</dd> 
<dt><b>-rt , --rtags</b></dt> 
<dd>Display Ubuntu release tags of duplicates</dd> 
<dt><b>-D , --desc</b></dt> 
<dd>Search apport bug description for this key e.g. Package</dd> 
<dt><b>-b , --bug</b></dt> 
<dd>Bug number of which to check the duplicates  </dd>
</dl> <h2>AUTHORS</h2>
<p><b>lp-bug-dupe-properties</b> was written by Brian Murray &lt;brian@canonical.com&gt;, and this manual page was written by Nathan Handler &lt;nhandler@ubuntu.com&gt;.</p>
