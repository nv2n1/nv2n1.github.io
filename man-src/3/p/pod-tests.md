---
title: "Pod::Tests(3)"
name: "pod-tests"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-tests/"
description: "Pod::Tests – (DEPRECATED) Extracts embedded tests and code examples from POD"
---

<p>Pod::Tests – (DEPRECATED) Extracts embedded tests and code examples from POD</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Tests;
  $p = Pod::Tests-&gt;new;
  $p-&gt;parse_file($file);
  $p-&gt;parse_fh($fh);
  $p-&gt;parse(@code);
  my @examples = $p-&gt;examples;
  my @tests    = $p-&gt;tests;
  foreach my $example (@examples) {
      print "The example:  '$example-&gt;{code}' was on line ".
            "$example-&gt;{line}\n";
  }
  my @test_code         = $p-&gt;build_tests(@tests);
  my @example_test_code = $p-&gt;build_examples(@examples);</code></pre><h2>DESCRIPTION</h2>
<p>This is a specialized POD viewer to extract embedded tests and code examples from POD. It doesn't do much more than that. pod2test does the useful work.</p> <h3>Parsing</h3>
<p>After creating a Pod::Tests object, you parse the POD by calling one of the available parsing methods documented below. You can call parse as many times as you'd like, all examples and tests found will stack up inside the object.</p> <h3>Testing</h3>
<p>Once extracted, the tests can be built into stand-alone testing code using the <b>build_tests()</b> and <b>build_examples()</b> methods. However, it is recommended that you first look at the pod2test program before embarking on this.</p> <h3>Methods</h3> <h3>new</h3>
<pre>  $parser = Pod::Tests-&gt;new;
</pre>
<p>Returns a new Pod::Tests object which lets you read tests and examples out of a POD document.</p> <h3>parse</h3>
<pre>  $parser-&gt;parse(@code);
</pre>
<p>Finds the examples and tests in a bunch of lines of Perl @code. Once run they're available via <b>examples()</b> and <b>testing()</b>.</p> <h3>parse_file $file</h3>
<pre>  $parser-&gt;parse_file($filename);
</pre>
<p>Just like <b>parse()</b> except it works on a file.</p> <h3>parse_fh $fh</h3>
<pre>  $parser-&gt;parse_fh($fh);
</pre>
<p>Just like <b>parse()</b> except it works on a filehandle.</p> <h3>tests</h3>
<pre>  @testing  = $parser-&gt;tests;
</pre>
<p>Returns the tests found in the parsed POD documents. Each element of @testing is a hash representing an individual testing block and contains information about that block.</p>

<pre>  $test-&gt;{code}         actual testing code
  $test-&gt;{line}         line from where the test was taken
</pre> <h3>examples</h3>
<pre>  @examples = $parser-&gt;examples;
</pre>
<p>Returns the examples found in the parsed POD documents. Each element of @examples is a hash representing an individual testing block and contains information about that block.</p>

<pre>  $test-&gt;{code}         actual testing code
  $test-&gt;{line}         line from where the test was taken
</pre> <h3>build_tests</h3>
<pre>  my @code = $p-&gt;build_tests(@tests);
</pre>
<p>Returns a code fragment based on the given embedded @tests. This fragment is expected to print the usual &quot;ok/not ok&quot; (or something Test::Harness can read) or nothing at all.</p>
<p>Typical usage might be:</p>

<pre>    my @code = $p-&gt;build_tests($p-&gt;tests);
</pre>
<p>This fragment is suitable for placing into a larger test script.</p>
<p><b>NOTE</b> Look at pod2test before embarking on your own test building.</p> <h3>build_examples</h3>
<pre>  my @code = $p-&gt;build_examples(@examples);
</pre>
<p>Similar to <b>build_tests()</b>, it creates a code fragment which tests the basic validity of your example code. Essentially, it just makes sure it compiles.</p>
<p>If your example has an &quot;example testing&quot; block associated with it it will run the the example code and the example testing block.</p> <h2>EXAMPLES</h2>
<p>Here's the simplest example, just finding the tests and examples in a single module.</p>

<pre>  my $p = Pod::Tests-&gt;new;
  $p-&gt;parse_file(&quot;path/to/Some.pm&quot;);
</pre>
<p>And one to find all the tests and examples in a directory of files. This illustrates building a set of examples and tests through multiple calls to <b>parse_file()</b>.</p>

<pre>  my $p = Pod::Tests-&gt;new;
  opendir(PODS, &quot;path/to/some/lib/&quot;) || die $!;
  while( my $file = readdir PODS ) {
      $p-&gt;parse_file($file);
  }
  printf &quot;Found %d examples and %d tests in path/to/some/lib\n&quot;,
         scalar $p-&gt;examples, scalar $p-&gt;tests;
</pre>
<p>Finally, an example of parsing your own POD using the DATA filehandle.</p>

<pre>  use Fcntl qw(:seek);
  my $p = Pod::Tests-&gt;new;
  # Seek to the beginning of the current code.
  seek(DATA, 0, SEEK_SET) || die $!;
  $p-&gt;parse_fh(\*DATA);
</pre> <h3>SUPPORT</h3>
<p>This module has been replaced by the newer Test::Inline 2. Most testing code that currently works with &quot;pod2test&quot; should continue to work with the new version. The most notable exceptions are &quot;=for begin&quot; and &quot;=for end&quot;, which are deprecated.</p>
<p>After upgrading, Pod::Tests and &quot;pod2test&quot; were split out to provide a compatibility package for legacy code.</p>
<p>&quot;pod2test&quot; will stay in CPAN, but should remain unchanged indefinately, with the exception of any minor bugs that will require squishing.</p>
<p>Bugs in this dist should be reported via the following URL. Feature requests should not be submitted, as further development is now occuring in Test::Inline.</p>
<p>&lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Pod-Tests&gt;</p> <h2>AUTHOR</h2>
<p>Michael G Schwern &lt;schwern@pobox.com&gt;</p>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Test::Inline</p>
<p>pod2test, Perl 6 RFC 183 http://dev.perl.org/rfc183.pod</p>
<p>Short set of slides on Pod::Tests http://www.pobox.com/~schwern/talks/Embedded_Testing/</p>
<p>Similar schemes can be found in SelfTest and Test::Unit.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005 - 2008 Adam Kennedy.</p>
<p>Copyright 2001 - 2003 Michael G Schwern.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
