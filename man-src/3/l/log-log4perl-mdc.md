---
title: "Log::Log4perl::MDC(3)"
name: "log-log4perl-mdc"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-mdc/"
description: "Log::Log4perl::MDC – Mapped Diagnostic Context"
---

<p>Log::Log4perl::MDC – Mapped Diagnostic Context</p> <h2>DESCRIPTION</h2>
<p>Log::Log4perl allows loggers to maintain global thread-specific data, called the Nested Diagnostic Context (NDC) and Mapped Diagnostic Context (MDC).</p>
<p>The MDC is a simple thread-specific hash table, in which the application can stuff values under certain keys and retrieve them later via the &quot;%X{key}&quot; placeholder in &quot;Log::Log4perl::Layout::PatternLayout&quot;s.</p>
<dl> 
<dt>Log::Log4perl::MDC-&gt;put($key, $value);</dt> 
<dd>Store a value $value under key $key in the map.</dd> 
<dt>my $value = Log::Log4perl::MDC-&gt;get($key);</dt> 
<dd>Retrieve the content of the map under the specified key. Typically done by %X{key} in &quot;Log::Log4perl::Layout::PatternLayout&quot;. If no value exists to the given key, &quot;undef&quot; is returned.</dd> 
<dt>my $text = Log::Log4perl::MDC-&gt;<b>remove()</b>;</dt> 
<dd>Delete all entries from the map.</dd> 
<dt>Log::Log4perl::MDC-&gt;<b>get_context()</b>;</dt> 
<dd>Returns a reference to the hash table.</dd>
</dl>
<p>Please note that all of the methods above are class methods, there's no instances of this class. Since the thread model in perl 5.8.0 is &quot;no shared data unless explicitly requested&quot; the data structures used are just global (and therefore thread-specific).</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
