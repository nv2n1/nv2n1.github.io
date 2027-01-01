---
title: "Log::Log4perl::NDC(3)"
name: "log-log4perl-ndc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-ndc/"
description: "Log::Log4perl::NDC – Nested Diagnostic Context"
---

<p>Log::Log4perl::NDC – Nested Diagnostic Context</p> <h2>DESCRIPTION</h2>
<p>Log::Log4perl allows loggers to maintain global thread-specific data, called the Nested Diagnostic Context (NDC).</p>
<p>At some point, the application might decide to push a piece of data onto the NDC stack, which other parts of the application might want to reuse. For example, at the beginning of a web request in a server, the application might decide to push the IP address of the client onto the stack to provide it for other loggers down the road without having to pass the data from function to function.</p>
<p>The Log::Log4perl::Layout::PatternLayout class even provides the handy %x placeholder which is replaced by the blank-separated list of elements currently on the stack.</p>
<p>This module maintains a simple stack which you can push data on to, query what's on top, pop it off again or delete the entire stack.</p>
<p>Its purpose is to provide a thread-specific context which all Log::Log4perl loggers can refer to without the application having to pass around the context data between its functions.</p>
<p>Since in 5.8.0 perl's threads don't share data only upon request, global data is by definition thread-specific.</p>
<dl> 
<dt>Log::Log4perl::NDC-&gt;push($text);</dt> 
<dd>Push an item onto the stack. If the stack grows beyond the defined limit ($Log::Log4perl::NDC::MAX_SIZE), just the topmost element will be replated. <p>This is typically done when a context is entered.</p> </dd> 
<dt>Log::Log4perl::NDC-&gt;<b>pop()</b>;</dt> 
<dd>Discard the upmost element of the stack. This is typically done when a context is left.</dd> 
<dt>my $text = Log::Log4perl::NDC-&gt;<b>get()</b>;</dt> 
<dd>Retrieve the content of the stack as a string of blank-separated values without disrupting the stack structure. Typically done by %x. If the stack is empty the value &quot;[undef]&quot; is being returned.</dd> 
<dt>Log::Log4perl::NDC-&gt;<b>remove()</b>;</dt> 
<dd>Reset the stack, remove all items.</dd>
</dl>
<p>Please note that all of the methods above are class methods, there's no instances of this class.</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
