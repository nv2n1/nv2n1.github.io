---
title: "Log::Log4perl::Level(3)"
name: "log-log4perl-level"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-log4perl-level/"
description: "Log::Log4perl::Level – Predefined log levels"
---

<p>Log::Log4perl::Level – Predefined log levels</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Log4perl::Level;
  print $ERROR, "\n";
  # -- or --
  use Log::Log4perl qw(:levels);
  print $ERROR, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Log::Log4perl::Level&quot; simply exports a predefined set of <i>Log4perl</i> log levels into the caller's name space. It is used internally by &quot;Log::Log4perl&quot;. The following scalars are defined:</p>

<pre>    $OFF
    $FATAL
    $ERROR
    $WARN
    $INFO
    $DEBUG
    $TRACE
    $ALL
</pre>
<p>&quot;Log::Log4perl&quot; also exports these constants into the caller's namespace if you pull it in providing the &quot;:levels&quot; tag:</p>

<pre>    use Log::Log4perl qw(:levels);
</pre>
<p>This is the preferred way, there's usually no need to call &quot;Log::Log4perl::Level&quot; explicitly.</p>
<p>The numerical values assigned to these constants are purely virtual, only used by Log::Log4perl internally and can change at any time, so please don't make any assumptions. You can test for numerical equality by directly comparing two level values, that's ok:</p>

<pre>    if( get_logger()-&gt;level() == $DEBUG ) {
        print &quot;The logger's level is DEBUG\n&quot;;
    }
</pre>
<p>But if you want to figure out which of two levels is more verbose, use Log4perl's own comparator:</p>

<pre>    if( Log::Log4perl::Level::isGreaterOrEqual( $level1, $level2 ) ) {
        print Log::Log4perl::Level::to_level( $level1 ), 
            &quot; is equal or more verbose than &quot;, 
            Log::Log4perl::Level::to_level( $level2 ), &quot;\n&quot;;
    }
</pre>
<p>If the caller wants to import level constants into a different namespace, it can be provided with the &quot;use&quot; command:</p>

<pre>    use Log::Log4perl::Level qw(MyNameSpace);
</pre>
<p>After this $MyNameSpace::ERROR, $MyNameSpace::INFO etc. will be defined accordingly.</p> <h3>Numeric levels and Strings</h3>
<p>Level variables like $DEBUG or $WARN have numeric values that are internal to Log4perl. Transform them to strings that can be used in a Log4perl configuration file, use the c&lt;<b>to_level()</b>&gt; function provided by Log::Log4perl::Level:</p>

<pre>    use Log::Log4perl qw(:easy);
    use Log::Log4perl::Level;
        # prints &quot;DEBUG&quot;
    print Log::Log4perl::Level::to_level( $DEBUG ), &quot;\n&quot;;
</pre>
<p>To perform the reverse transformation, which takes a string like &quot;DEBUG&quot; and converts it into a constant like $DEBUG, use the <b>to_priority()</b> function:</p>

<pre>    use Log::Log4perl qw(:easy);
    use Log::Log4perl::Level;
    my $numval = Log::Log4perl::Level::to_priority( &quot;DEBUG&quot; );
</pre>
<p>after which $numval could be used where a numerical value is required:</p>

<pre>    Log::Log4perl-&gt;easy_init( $numval );
</pre> <h2>LICENSE</h2>
<p>Copyright 2002-2013 by Mike Schilli &lt;m@perlmeister.com&gt; and Kevin Goess &lt;cpan@goess.org&gt;.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Please contribute patches to the project on Github:</p>

<pre>    http://github.com/mschilli/log4perl
</pre>
<p>Send bug reports or requests for enhancements to the authors via our</p>
<p>MAILING LIST (questions, bug reports, suggestions/patches): log4perl-devel@lists.sourceforge.net</p>
<p>Authors (please contact them via the list above, not directly): Mike Schilli &lt;m@perlmeister.com&gt;, Kevin Goess &lt;cpan@goess.org&gt;</p>
<p>Contributors (in alphabetical order): Ateeq Altaf, Cory Bennett, Jens Berthold, Jeremy Bopp, Hutton Davidson, Chris R. Donnelly, Matisse Enzer, Hugh Esco, Anthony Foiani, James FitzGibbon, Carl Franks, Dennis Gregorovic, Andy Grundman, Paul Harrington, Alexander Hartmaier David Hull, Robert Jacobson, Jason Kohles, Jeff Macdonald, Markus Peter, Brett Rann, Peter Rabbitson, Erik Selberg, Aaron Straup Cope, Lars Thegler, David Viner, Mac Yang.</p>
