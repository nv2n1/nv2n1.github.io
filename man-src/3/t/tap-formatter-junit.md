---
title: "TAP::Formatter::JUnit(3)"
name: "tap-formatter-junit"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tap-formatter-junit/"
description: "TAP::Formatter::JUnit – Harness output delegate for JUnit output"
---

<p>TAP::Formatter::JUnit – Harness output delegate for JUnit output</p> <h2>SYNOPSIS</h2>
<p>On the command line, with prove:</p><pre><code>  $ prove --formatter TAP::Formatter::JUnit ...</code></pre><p>Or, in your own scripts:</p><pre><code>  use TAP::Harness;
  # What TAP output did we save from a previous run, with
  # PERL_TEST_HARNESS_DUMP_TAP=tap/
  my @tests = glob("tap/*.t");
  # Convert the TAP to JUnit
  my $harness = TAP::Harness-&gt;new( {
      formatter_class =&gt; 'TAP::Formatter::JUnit',
      merge =&gt; 1,
  } );
  $harness-&gt;runtests(@tests);</code></pre><h2>DESCRIPTION</h2>
<p><b>This code is currently in alpha state and is subject to change.</b></p>
<p>&quot;TAP::Formatter::JUnit&quot; provides JUnit output formatting for &quot;TAP::Harness&quot;.</p>
<p>By default (e.g. when run with <i>prove</i>), the <i>entire</i> test suite is gathered together into a single JUnit XML document, which is then displayed on &quot;STDOUT&quot;. You can, however, have individual JUnit XML files dumped for each individual test, by setting &quot;PERL_TEST_HARNESS_DUMP_TAP&quot; to a directory that you would like the JUnit XML dumped to. Note, that this will <b>also</b> cause &quot;TAP::Harness&quot; to dump the original TAP output into that directory as well (but IMHO that's ok as you've now got the data in two parseable formats).</p>
<p>Timing information is included in the JUnit XML, <i>if</i> you specified &quot;--timer&quot; when you ran <i>prove</i>.</p>
<p>In standard use, a &quot;passing TODO&quot; is treated as failure conditions (and is reported as such in the generated JUnit). If you wish to treat these as a &quot;pass&quot; and not a &quot;fail&quot; condition, setting &quot;ALLOW_PASSING_TODOS&quot; in your environment will turn these into pass conditions.</p>
<p>The JUnit output generated is partial to being grokked by Hudson (&lt;http://hudson.dev.java.net/&gt;). That's the build tool I'm using at the moment and needed to be able to generate JUnit output for.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt>testsuites</dt> 
<dd>List-ref of test suites that have been executed.</dd> 
<dt>xml</dt> 
<dd>An &quot;XML::Generator&quot; instance, to be used to generate XML output.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>open_test($test, $parser)</dt> 
<dd>Over-ridden open_test() method. <p>Creates a &quot;TAP::Formatter::JUnit::Session&quot; session, instead of a console formatter session.</p> </dd> 
<dt><b>summary()</b></dt> 
<dd>Prints the summary report (in JUnit) after all tests are run.</dd> 
<dt>add_testsuite($suite)</dt> 
<dd>Adds the given XML test $suite to the list of test suites that we've executed and need to summarize.</dd>
</dl> <h2>AUTHOR</h2>
<p>Graham TerMarsch &lt;cpan@howlingfrog.com&gt;</p>
<p>Many thanks to Andy Armstrong and all those involved for the <b>fabulous</b> set of tests in &quot;Test::Harness&quot;; they became the basis for the unit tests here.</p>
<p>Other thanks go out to those that have provided feedback, comments, or patches:</p>

<pre>  Mark Aufflick
  Joe McMahon
  Michael Nachbaur
  Marc Abramowitz
  Colin Robertson
  Phillip Kimmey
  Dave Lambley
</pre> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2010, Graham TerMarsch. All Rights Reserved.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>TAP::Formatter::Console</dt> 
 
<dt>TAP::Formatter::JUnit::Session</dt> 
 
<dt>Hudson home page &lt;http://hudson.dev.java.net/&gt;</dt> 
 
<dt>JUnitXSchema.xsd &lt;http://jra1mw.cvs.cern.ch:8180/cgi-bin/jra1mw.cgi/org.glite.testing.unit/config/JUnitXSchema.xsd?view=markup&amp;content-type=text%2Fvnd.viewcvs-markup&amp;revision=HEAD&gt;</dt> 
 
<dt>JUnit parsing in Bamboo &lt;http://confluence.atlassian.com/display/BAMBOO/JUnit+parsing+in+Bamboo&gt;.</dt> 

</dl>
