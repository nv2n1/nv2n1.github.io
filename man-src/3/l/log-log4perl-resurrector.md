---
title: "Log::Log4perl::Resurrector(3)"
name: "log-log4perl-resurrector"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-resurrector/"
description: "Log::Log4perl::Resurrector – Dark Magic to resurrect hidden L4p statements"
---

<p>Log::Log4perl::Resurrector – Dark Magic to resurrect hidden L4p statements</p> <h2>DESCRIPTION</h2>
<p>Loading &quot;use Log::Log4perl::Resurrector&quot; causes subsequently loaded modules to have their hidden</p>

<pre>    ###l4p use Log::Log4perl qw(:easy);
    ###l4p DEBUG(...)
    ###l4p INFO(...)
    ...
</pre>
<p>statements uncommented and therefore 'resurrected', i.e. activated.</p>
<p>This allows for a module &quot;Foobar.pm&quot; to be written with Log4perl statements commented out and running at full speed in normal mode. When loaded via</p>

<pre>    use Foobar;
</pre>
<p>all hidden Log4perl statements will be ignored.</p>
<p>However, if a script loads the module &quot;Foobar&quot; <i>after</i> loading &quot;Log::Log4perl::Resurrector&quot;, as in</p>

<pre>    use Log::Log4perl::Resurrector;
    use Foobar;
</pre>
<p>then &quot;Log::Log4perl::Resurrector&quot; will have put a source filter in place that will extract all hidden Log4perl statements in &quot;Foobar&quot; before &quot;Foobar&quot; actually gets loaded.</p>
<p>Therefore, &quot;Foobar&quot; will then behave as if the</p>

<pre>    ###l4p use Log::Log4perl qw(:easy);
    ###l4p DEBUG(...)
    ###l4p INFO(...)
    ...
</pre>
<p>statements were actually written like</p>

<pre>    use Log::Log4perl qw(:easy);
    DEBUG(...)
    INFO(...)
    ...
</pre>
<p>and the module &quot;Foobar&quot; will indeed be Log4perl-enabled. Whether any activated Log4perl statement will actually trigger log messages, is up to the Log4perl configuration, of course.</p>
<p>There's a startup cost to using &quot;Log::Log4perl::Resurrector&quot; (all subsequently loaded modules are examined) but once the compilation phase has finished, the perl program will run at full speed.</p>
<p>Some of the techniques used in this module have been stolen from the &quot;Acme::Incorporated&quot; CPAN module, written by <i>chromatic</i>. Long live CPAN!</p> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
