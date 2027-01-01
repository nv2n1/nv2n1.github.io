---
title: "PDL::Demos(3)"
name: "pdl-demos"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdl-demos/"
description: "PDL::Demos – PDL demo infrastructure"
---

<p>PDL::Demos – PDL demo infrastructure</p> <h2>SYNOPSIS</h2>
<pre><code>  # in a demo, if text-orientated
  package PDL::Demos::Blah;
  sub info { ('blah', 'Longer description of demo') }
  sub init { 'use PDL::Graphics::Simple;' }
  my @demo = (
    [comment =&gt; "Welcome to the Blah demo"],
    [act =&gt; &lt;&lt;'EOF'],
  print "PDL can make n-dimensional sequences:\n";
  print $x = sequence(2,3);
  EOF
  );
  sub demo { @demo }
  sub done { "# return things to previous state\n" }
  # a GUI-orientated one
  package PDL::Demos::GUIBlah;
  use GUIBlah; # so demo won't show up in list if GUIBlah not installed
  sub info { ('blahgui', 'GUIBlah demo') }
  sub demo {[actnw =&gt; q|
    # starting up the GUI demo app
    |.__PACKAGE__.q|::run();
  |]}
  sub run { # this is just a convention, but a good one
    # ...
  }
  # iterate a demo of your own module - call it PDL::Demos::(something)
  make &amp;&amp; perl -Mblib -S perldl # run "demo" and it will see your demo
  # in a CLI or REPL
  use PDL::Demos;
  sub demo {
    if (!$_[0]) {
      require List::Util;
      my @kw = sort grep $_ ne 'pdl', PDL::Demos-&gt;keywords;
      my $maxlen = List::Util::max(map length, @kw);
      print "Use:\n";
      printf "   demo %-${maxlen}s # %s\n", @$_[0,1] for map [PDL::Demos-&gt;info($_)], 'pdl', @kw;
      return;
    }
    no strict;
    PDL::Demos-&gt;init($_[0]);
    $_-&gt;[0]-&gt;($_-&gt;[1]) for PDL::Demos-&gt;demo($_[0]);
    PDL::Demos-&gt;done($_[0]);
  }</code></pre><h2>DESCRIPTION</h2>
<p>Provides utilities to make demos for PDL modules.</p>
<p>PDL demos should be in the &quot;PDL::Demos::*&quot; namespace so that they can be auto-discovered.</p>
<p>Please ensure that your demo module is included in a CPAN distribution and add it to the appropriate metadata (e.g. &quot;Makefile.PL&quot; and &quot;MANIFEST&quot;).</p> <h2>METHODS</h2> <h3>list</h3>
<p>Class method; goes through @INC finding all modules starting with &quot;PDL::Demos::&quot; (with up to two &quot;::&quot;-separated words). Cached after first run. Does not distinguish demo modules that did not load.</p> <h3>keywords</h3>
<p>Returns the list of keywords (first element of &quot;info&quot; return-list) of all found modules that loaded successfully and implement an &quot;info&quot; method. Caches results.</p> <h3>info</h3>
<p>Given a keyword, returns the result of calling &quot;info&quot; on the relevant module plus the module name (three elements) or throws exception if unknown keyword.</p> <h3>init</h3>
<p>Given a keyword, &quot;eval&quot;s the result of calling &quot;init&quot; on the relevant module if it has one, or throws exception if unknown keyword.</p> <h3>demo</h3>
<p>Given a keyword, returns the result of calling &quot;demo&quot; on the relevant module or throws exception if unknown keyword.</p> <h3>done</h3>
<p>Given a keyword, &quot;eval&quot;s the result of calling &quot;done&quot; on the relevant module if it has one, or throws exception if unknown keyword.</p> <h2>DEMO MODULE METHODS</h2>
<p>Each demo module must provide these class methods:</p>
<dl> 
<dt>info</dt> 
<dd>Return a two-element list of strings: a single keyword (probably lower-case), and a short description of the demo. Both will be displayed when a user enters &quot;demo&quot; without giving a name.</dd> 
<dt>demo</dt> 
<dd>Returns a list of array-refs of two elements: a function provided by this module, and an argument for it.</dd> 
<dt>init</dt> 
<dd>Return a string of Perl code which will be evaluated in the package running the demo. Use this e.g. for &quot;use&quot; statements that import functions needed in your demo.</dd>
</dl> <h2>FUNCTIONS</h2>
<p>These are all exported.</p> <h3>comment</h3>
<p>Prints its argument, prompts user to press enter before returning.</p> <h3>actnw</h3>
<p>The argument must be a string containing valid Perl code. The string is printed with a separator, then evaluated as Perl code in the package running the demo, with &quot;PDL&quot; loaded. Doesn't prompt, so use this for e.g. GUI demos that return when the user tells them to.</p>
<p>Multiline code string should start with a newline.</p> <h3>act</h3>
<p>As above, but prompts before returning.</p> <h2>ERROR HANDLING</h2>
<p>Check the prerequisites (e.g. optional Perl modules) for your demo in your demo module and not only in the code string you pass to the &quot;init&quot; routine. If the code in your demo module dies, then the demo will not be offered in the demo overview. Fatal errors in the init routine will be printed and mess up the output layout. Also, error messages might be difficult to understand if users just want to run the demo.</p>
<p>If you want to show the demo in the overview though it can't run in the current situation, then make sure that your &quot;demo&quot; method informs the user what is missing, and where they can obtain it.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 1998 Tuomas J. Lukka. Tweaks by Ed J for PDL 2.077, 2022.</p>
