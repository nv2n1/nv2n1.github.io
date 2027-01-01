---
title: "xapian-delve(1)"
name: "xapian-delve"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xapian-delve/"
description: "delve – Inspect the contents of a Xapian database"
---

<p>delve – Inspect the contents of a Xapian database</p> <h2>SYNOPSIS</h2>
<pre><code>delve [OPTIONS] DATABASE...</code></pre><h2>DESCRIPTION</h2>
<p>delve - Inspect the contents of a Xapian database</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>show all terms in the database</dd> 
<dt><b>-A</b> &lt;prefix&gt;</dt> 
<dd>show all terms in the database with given prefix</dd> 
<dt><b>-r</b> &lt;recno&gt;</dt> 
<dd>for term list(s)</dd> 
<dt><b>-t</b> &lt;term&gt;</dt> 
<dd>for posting list(s)</dd> 
<dt><b>-t</b> &lt;term&gt; <b>-r</b> &lt;recno&gt;</dt> 
<dd>for position list(s)</dd> 
<dt><b>-s</b>, <b>--stemmer</b>=<i>LANG</i></dt> 
<dd>set the stemming language, the default is 'none'</dd> 
<dt><b>-1</b></dt> 
<dd>output one list entry per line</dd> 
<dt><b>-V[</b>&lt;type&gt;]&lt;valueno&gt;</dt> 
<dd>output value valueno for each document referred to (or each document in the database if no <b>-r</b> options). &lt;type&gt; can be: E: escape in a C-like way (default) I: decode as a packed integer R: show the raw value (which may contain binary data,</dd> 
<dt>newlines, invalid UTF-8, etc)</dt> 
<dd>S: decode using Xapian::sortable_unserialise()</dd> 
<dt><b>-V[</b>&lt;type&gt;]</dt> 
<dd>output all values for each document referred to. &lt;type&gt; is as above.</dd> 
<dt><b>-d</b></dt> 
<dd>output document data for each document referred to</dd> 
<dt><b>-z</b></dt> 
<dd>for db, count documents with length 0</dd> 
<dt><b>-v</b></dt> 
<dd>extra info (wdf and len for postlist; wdf and termfreq for termlist; number of terms for db; termfreq when showing all terms; value bounds and freq when showing all values in a slot)</dd> 
<dt><b>-vv</b></dt> 
<dd>even more info (also show collection freq and wdf upper bound for terms)</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd>
</dl>
