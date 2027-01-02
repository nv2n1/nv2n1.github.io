---
title: "Software::Copyright(3)"
name: "software-copyright"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-copyright/"
description: "Software::Copyright – Copyright class"
---

<p>Software::Copyright – Copyright class</p> <h2>VERSION</h2>
<p>version 0.015</p> <h2>SYNOPSIS</h2>
<pre><code> use Software::Copyright;
 my $copyright = Software::Copyright-&gt;new('2020,2021, Joe &lt;joe@example.com&gt;');
 # stringification
 my $s = "$copyright"; # =&gt; is "2020, 2021, Joe &lt;joe\@example.com&gt;"
 # add with merge
 $copyright-&gt;merge('2018-2020 Averell');
 # after addition
 $s = "$copyright"; # =&gt; is "2020, 2021, Joe &lt;joe\@example.com&gt;\n2018-2020, Averell"
 # merge statement which adds email
 $copyright-&gt;merge('2016, Averell &lt;averell@example.com&gt;');
 $s = "$copyright"; # =&gt; is "2020, 2021, Joe &lt;joe\@example.com&gt;\n2016, 2018-2020, Averell &lt;averell\@example.com&gt;"</code></pre><h2>DESCRIPTION</h2>
<p>This class holds a copyright statement, i.e. a set of year range, name and email.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor is called with a copyright statement string. This string can be spread on several lines. The constructor is also compatible with the string given by Debian's licensecheck, i.e. the statements can be separated by &quot;&quot;/&quot;&quot;.</p> <h2>Methods</h2> <h3>statement</h3>
<p>Get the Software::Copyright::Statement object of a given user.</p> <h3>statement_list</h3>
<p>Returns a list of Software::Copyright::Statement object for all users.</p> <h3>stringify</h3>
<p>Returns a string containing a cleaned up copyright statement.</p> <h3>is_valid</h3>
<p>Returns true if the copyright contains valid records, i.e. records with names.</p> <h3>owners</h3>
<p>Return a list of statement owners. An owner is either a name or a record.</p> <h3>statement</h3>
<p>Returns the Software::Copyright::Statement object for the given owner:</p>

<pre>  my $statement = $copyright-&gt;statement('Joe Dalton');
</pre> <h3>merge</h3>
<p>Merge in a statement. This statement is either merged with a existing statement when the owner match or appended to the list of statements.</p>
<p>The statement parameter can either be a string or an Software::Copyright::Statement object.</p> <h3>contains</h3>
<p>Return 1 if the other copyright is contained in current copyright, i.e. all other statements are contained in current statements (See &quot;contains&quot; in Copyright::Statement for details on statement containment).</p>
<p>For instance:</p>
<ul> <li>&quot;2016, Joe&quot; copyright is contained in &quot;2014-2020, Joe&quot; copyright.</li> <li>&quot;2016, Joe&quot; is contained in &quot;2014-2020, Joe / 2019, Jack&quot;</li> <li>&quot;2010, Joe&quot; is <b>not</b> contained in &quot;2014-2020, Joe&quot;</li>
</ul> <h2>Operator overload</h2>
<p>Operator &quot;&quot;, &quot;eq&quot; and &quot;ne&quot; are overloaded.</p> <h2>See also</h2>
<p>Software::Copyright::Statement, Software::Copyright::Owner</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2022 by Dominique Dumont &lt;dod@debian.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
