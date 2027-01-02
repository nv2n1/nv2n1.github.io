---
title: "fiheader(1)"
name: "fiheader"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fiheader/"
description: "fiheader – reading and manipulating FITS header keywords"
---

<p>fiheader – reading and manipulating FITS header keywords</p> <h2>SYNOPSIS</h2>
<pre><code>fiheader [opions] [input] [-o|--output &lt;output&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This program allows the user to read, set, alter or remove a set of values associated with the specified keywords from the primary header unit (a.k.a. simply &quot;header&quot;) of a FITS image file.</p> <h2>OPTIONS</h2> <h3>General options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Gives general summary about the command line options.</dd> 
<dt><b>--long-help</b>, <b>--help-long</b></dt> 
<dd>Gives a detailed list of command line options.</dd> 
<dt><b>--wiki-help</b>, <b>--help-wiki</b>, <b>--mediawiki-help</b>, <b>--help-mediawiki</b></dt> 
<dd>Gives a detailed list of command line options in Mediawiki format.</dd> 
<dt><b>--version</b>, <b>--version-short</b>, <b>--short-version</b></dt> 
<dd>Gives some version information about the program.</dd> 
<dt><b>-i</b>, <b>--input</b> &lt;image file&gt;</dt> 
<dd>Name of the input FITS image file.</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;image file&gt;</dt> 
<dd>Name of the output FITS image file (can be the same as the input image file).</dd>
</dl> <h3>Read keyword values:</h3>
<dl> 
<dt><b>-g</b>, <b>--get</b>, <b>--read</b> &lt;keyword&gt;,...</dt> 
<dd>List of keywords to get from FITS header.</dd> 
<dt><b>-F</b>, <b>--format</b> &lt;format&gt;</dt> 
<dd>Format of the output, space separated list of the arguments &quot;filename&quot;, &quot;keyword&quot;, &quot;value&quot;, &quot;comment&quot; or &quot;list&quot;, in the desired order. The &quot;list&quot; here is a list of tab-separated values of matched keywords.</dd> 
<dt><b>-x</b>, <b>--extension</b> &lt;extension&gt;</dt> 
<dd>Read keyword values from the given extension.</dd>
</dl>
<p>Note that shell wildcard character patterns can be used in the keyword specifications.</p> <h3>Altering FITS headers:</h3>
<dl> 
<dt><b>-s</b>, <b>--set</b>, <b>--update</b> &lt;keyword&gt;=&lt;value&gt;[/&lt;comment&gt;],...</dt> 
<dd>List of keywords with their new values (and optional comments) to be altered.</dd> 
<dt><b>-a</b>, <b>--append</b> &lt;keyword&gt;=&lt;value&gt;[/&lt;comment&gt;],...</dt> 
<dd>List of keywords with their new values (and optional comments) to be appended to the existing list of keywords.</dd> 
<dt><b>-d</b>, <b>--delete</b> &lt;keyword&gt;,...</dt> 
<dd>List of keywords to be removed from the header.</dd> 
<dt><b>--force-alter-reserved-keywords</b></dt> 
<dd>Enable to alter reserved FITS keywords (use with caution).</dd> 
<dt><b>-w</b>, <b>--rewrite</b></dt> 
<dd>Re-write the input file(s) directly. Use this option exclusively from <b>-o</b>|--output.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;apal@szofi.net&gt;, see also https://fitsh.net/.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1996, 2002, 2004-2008, 2010-2016, 2018-2020; Pal, Andras &lt;apal@szofi.net&gt;</p>
