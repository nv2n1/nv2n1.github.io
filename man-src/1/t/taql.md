---
title: "taql(1)"
name: "taql"
section: "1"
letter: "t"
url: "/docs/linux/man/1-taql/"
description: "taql – query language for casacore tables"
---

<p>taql – query language for casacore tables</p> <h2>SYNOPSIS</h2>
<pre><code>taql [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The Table Query Language (TaQL) is an SQL-like high level language to do operations like selection, sort, and update on a casacore table. It is a very versatile language with full support for table columns containing array data. It has inherent support for masked arrays, units, and astronomical coordinates. It has a very rich set of functions (like cone search and array reduction) making it very suitable for astronomical applications. User defined functions can be added easily. It also has full support of grouping/aggregation and nested queries. An operation that can be expressed in a single function is the matching of two sky catalogues.</p>
<p><b>taql</b> can be started with multiple arguments containing options and an optional <b>TaQL</b> command as the last argument. It will run interactively if no <b>TaQL</b> command is given. If possible, interactive commands are kept in $HOME/.taqlhistory for later reuse.</p>
<p>A binding in C++, Python, and Glish is available.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>,<b>--style</b></dt> 
<dd>defines the <b>TaQL</b> style. The default style is python; if no value is given after <b>-s</b> it defaults to glish.</dd> 
<dt><b>-h</b>,<b>--help</b></dt> 
<dd>show help and exits.</dd> 
<dt><b>-ps</b>,<b>--printselect</b></dt> 
<dd>show the values of selected columns.</dd> 
<dt><b>-pm</b>,<b>--printmeasure</b></dt> 
<dd>if possible, show values as formatted measures.</dd> 
<dt><b>-pc</b>,<b>--printcommand</b></dt> 
<dd>show the (expanded) <b>TaQL</b> command.</dd> 
<dt><b>-pr</b>,<b>--printrows</b></dt> 
<dd>show the number of rows selected, updated, etc.</dd>
</dl>
<p>The default for <b>-pc</b> is on for interactive mode, otherwise off. The default for <b>-pr</b>, <b>-ps</b>, and <b>-pm</b> is on.</p> <h2>SEE ALSO</h2>
<p><i>http://www.astron.nl/casacore/trunk/casacore/doc/notes/199.html</i></p> <h2>AUTHOR</h2>
<p>This manual page was written by Benda Xu &lt;heroxbd@gentoo.org&gt;, for the Debian GNU/Linux system.</p>
