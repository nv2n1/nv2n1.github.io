---
title: "Software::Copyright::Statement(3)"
name: "software-copyright-statement"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-copyright-statement/"
description: "Software::Copyright::Statement – a copyright statement for one owner"
---

<p>Software::Copyright::Statement – a copyright statement for one owner</p> <h2>VERSION</h2>
<p>version 0.015</p> <h2>SYNOPSIS</h2>
<pre><code> use Software::Copyright::Statement;
 my $statement = Software::Copyright::Statement-&gt;new('2020,2021, Joe &lt;joe@example.com&gt;');
 $statement-&gt;name; # =&gt; is "Joe"
 $statement-&gt;email; # =&gt; is 'joe@example.com'
 $statement-&gt;range; # =&gt; is '2020, 2021'
 # merge records
 $statement-&gt;merge(Software::Copyright::Statement-&gt;new('2022, Joe &lt;joe@example.com&gt;'));
 $statement-&gt;range; # =&gt; is '2020-2022'
 # update the year range
 $statement-&gt;add_years('2015, 2016-2019')-&gt;stringify; # =&gt; is '2015-2022, Joe &lt;joe@example.com&gt;'
 # stringification
 my $string = "$statement"; # =&gt; is '2015-2022, Joe &lt;joe@example.com&gt;'
 # test if a statement "contains" another one
 my $st_2020 = Software::Copyright::Statement-&gt;new('2020, Joe &lt;joe@example.com&gt;');
 $statement-&gt;contains($st_2020); # =&gt; is '1'</code></pre><h2>DESCRIPTION</h2>
<p>This class holds one copyright statement, i.e. year range, name and email of one copyright contributor.</p>
<p>On construction, a cleanup is done to make the statement more standard. Here are some cleanup example:</p>

<pre> 2002-6 Joe =&gt; 2002-2006, Joe
 2001,2002,2003,2004 Joe =&gt; 2001-2004, Joe
 # found in markdown documents
 2002 Joe mailto:joe@example.com =&gt; 2002, Joe &lt;joe@example.com&gt;
</pre> <h2>CONSTRUCTOR</h2>
<p>The constructor can be called without argument or with a string containing:</p>
<ul> <li>a year range (optional)</li> <li>a name (mandatory)</li> <li>an email address (optional)</li>
</ul>
<p>E.g:</p>

<pre> my $st = Software::Copyright::Statement-&gt;new();
 my $st = Software::Copyright::Statement-&gt;new('2002, Joe &lt;joe@example.com&gt;');
</pre> <h2>Methods</h2> <h3>name</h3>
<p>Set or get owner's name</p> <h3>email</h3>
<p>Set or get owner's name</p> <h3>owner</h3>
<p>Returns a Software::Copyright::Owner object. This object can be used as a string.</p> <h3>merge</h3>
<p>Merge 2 statements. Note that the 2 statements must belong to the same owner (the name attributes must be identical).</p>
<p>See the Synopsis for an example.</p>
<p>This method returns $self</p> <h3>add_years</h3>
<p>Add a year range to the copyright owner. This method accepts year ranges like &quot;2020&quot;, &quot;2018, 2020&quot;, &quot;2016-2020,2022&quot;. White spaces are ignored.</p>
<p>This method returns $self</p> <h3>stringify</h3>
<p>Returns a string containing a year range (if any), a name and email (if any) of the copyright owner.</p> <h3>contains</h3>
<p>Return 1 if the other statement is contained in current statement, i.e. owner or record are identical and other year range is contained in current year range.</p>
<p>For instance:</p>
<ul> <li>&quot;2016, Joe&quot; is contained in &quot;2014-2020, Joe&quot;</li> <li>&quot;2010, Joe&quot; is <b>not</b> contained in &quot;2014-2020, Joe&quot;</li>
</ul> <h3>Operator overload</h3>
<p>Operator &quot;&quot; is overloaded to call &quot;stringify&quot;.</p> <h2>AUTHOR</h2>
<p>Dominique Dumont</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2022 by Dominique Dumont &lt;dod@debian.org&gt;.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
