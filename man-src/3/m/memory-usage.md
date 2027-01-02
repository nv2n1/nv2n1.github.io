---
title: "Memory::Usage(3)"
name: "memory-usage"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memory-usage/"
description: "Memory::Usage – Tools to determine actual memory usage"
---

<p>Memory::Usage – Tools to determine actual memory usage</p> <h2>VERSION</h2>
<p>Version 0.201</p> <h2>SYNOPSIS</h2>
<pre><code>    use Memory::Usage;
    my $mu = Memory::Usage-&gt;new();
    # Record amount of memory used by current process
    $mu-&gt;record('starting work');
    # Do the thing you want to measure
    $object-&gt;something_memory_intensive();
    # Record amount in use afterwards
    $mu-&gt;record('after something_memory_intensive()');
    # Spit out a report
    $mu-&gt;dump();</code></pre><h2>DESCRIPTION</h2>
<p>This module lets you attempt to measure, from your operating system's perspective, how much memory a process is using at any given time.</p> <h2>METHODS</h2> <h3>Class Methods</h3>
<dl> 
<dt>new ( )</dt> 
<dd>Creates a new Memory::Usage object. This object will contain usage state as recorded along the way.</dd>
</dl> <h3>Instance Methods</h3>
<dl> 
<dt>record ( $message [, $pid ])</dt> 
<dd>Record the memory usage at call time, logging it internally with the provided message. Optionally takes a process ID to record memory usage for, defaulting to the current process.</dd> 
<dt>report ( )</dt> 
<dd>Generates report on memory usage.</dd> 
<dt>dump ( )</dt> 
<dd>Prints report on memory usage to stderr.</dd> 
<dt>state ( )</dt> 
<dd>Return arrayref of internal state. Returned arrayref contains zero or more references to arrays with the following columns (in order). All sizes are in kilobytes.</dd>
</dl> <dl> 
<dt>timestamp (in seconds since epoch)</dt> 
 
<dt>message (as passed to -&gt;<b>record()</b>)</dt> 
 
<dt>virtual memory size</dt> 
 
<dt>resident set size</dt> 
 
<dt>shared memory size</dt> 
 
<dt>text (aka code or exe) size</dt> 
 
<dt>data and stack size</dt> 

</dl>  <h2>AUTHOR</h2>
<p>Dave O'Neill, &quot;&lt;dmo at dmo.ca&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-memory-usage at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Memory-Usage&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Memory::Usage
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Memory-Usage&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Memory-Usage/&gt;</p> </li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Memchmark <p>Iteratively run coderefs (similar to Benchmark) and compare their memory usage. Useful for optimizing specific subroutines with large memory usage once you've identified them as memory hogs. Uses same technique for gathering usage information as this module, so accuracy and precision suffer similarly.</p> </li> <li>Devel::Size <p>Show the size of Perl variables. Also useful for microoptimzations when you know what you're looking for. Looks at Perl internals, so accuracy is good.</p> </li>
</ul> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2010 Dave O'Neill.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
