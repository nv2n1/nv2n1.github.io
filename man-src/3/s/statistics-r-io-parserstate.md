---
title: "Statistics::R::IO::ParserState(3)"
name: "statistics-r-io-parserstate"
section: "3"
letter: "s"
url: "/docs/linux/man/3-statistics-r-io-parserstate/"
description: "Statistics::R::IO::ParserState – Current state of the IO parser"
---

<p>Statistics::R::IO::ParserState – Current state of the IO parser</p> <h2>VERSION</h2>
<p>version 1.0002</p> <h2>SYNOPSIS</h2>
<pre><code>    use Statistics::R::IO::ParserState;
    
    my $state = Statistics::R::IO::ParserState-&gt;new(
        data =&gt; 'file.rds'
    );
    say $state-&gt;at
    say $state-&gt;next-&gt;at;</code></pre><h2>DESCRIPTION</h2>
<p>You shouldn't create instances of this class, it exists mainly to handle deserialization of R data files by the &quot;IO&quot; classes.</p> <h2>METHODS</h2> <h3>ACCESSORS</h3>
<dl> 
<dt>data</dt> 
<dd>An array reference to the data being parsed. The constructs accepts a scalar, which will be split into individual characters.</dd> 
<dt>position</dt> 
<dd>Position of the next data element to be processed.</dd> 
<dt>at</dt> 
<dd>Returns the element (byte) at the current &quot;position&quot;.</dd> 
<dt>eof</dt> 
<dd>Returns true if the cursor (&quot;position&quot;) is at the end of the &quot;data&quot;.</dd> 
<dt>singletons</dt> 
<dd>An array reference in which unserialized data that should be exists as singletons can be &quot;stashed&quot; by the parser for later reference.</dd> 
<dt>get_singleton $id</dt> 
<dd>Return the singleton data object with the given $id.</dd>
</dl> <h3>MUTATORS</h3>
<p>&quot;ParserState&quot; is intended to be immutable, so the &quot;mutator&quot; methods actually return a new instance with appropriately modified values of the attributes.</p>
<dl> 
<dt>next</dt> 
<dd>Returns a new ParserState instance with &quot;position&quot; advanced by one.</dd> 
<dt>add_singleton $singleton</dt> 
<dd>Returns a new ParserState instance with $singleton argument appended to the instance's &quot;singletons&quot;.</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>Instances of this class are intended to be immutable. Please do not try to change their value or attributes.</p>
<p>There are no known bugs in this module. Please see Statistics::R::IO for bug reporting.</p> <h2>SUPPORT</h2>
<p>See Statistics::R::IO for support and contact information.</p> <h2>AUTHOR</h2>
<p>Davor Cubranic &lt;cubranic@stat.ubc.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2017 by University of British Columbia.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU General Public License, Version 3, June 2007
</pre>
