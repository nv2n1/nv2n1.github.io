---
title: "Test::Output(3)"
name: "test-output"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-output/"
description: "Test::Output – Utilities to test STDOUT and STDERR messages."
---

<p>Test::Output – Utilities to test STDOUT and STDERR messages.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::More tests =&gt; 4;
    use Test::Output;
    sub writer {
      print "Write out.\n";
      print STDERR "Error out.\n";
    }
    stdout_is(\&amp;writer,"Write out.\n",'Test STDOUT');
    stderr_isnt(\&amp;writer,"No error out.\n",'Test STDERR');
    combined_is(
                \&amp;writer,
                "Write out.\nError out.\n",
                'Test STDOUT &amp; STDERR combined'
               );
    output_is(
              \&amp;writer,
              "Write out.\n",
              "Error out.\n",
              'Test STDOUT &amp; STDERR'
            );
   # Use bare blocks.
   stdout_is { print "test" } "test", "Test STDOUT";
   stderr_isnt { print "bad test" } "test", "Test STDERR";
   output_is { print 'STDOUT'; print STDERR 'STDERR' }
     "STDOUT", "STDERR", "Test output";</code></pre><h2>DESCRIPTION</h2>
<p>Test::Output provides a simple interface for testing output sent to &quot;STDOUT&quot; or &quot;STDERR&quot;. A number of different utilities are included to try and be as flexible as possible to the tester.</p>
<p>Likewise, Capture::Tiny provides a much more robust capture mechanism without than the original Test::Output::Tie.</p> <h2>TESTS</h2> <h3>STDOUT</h3>
<dl> 
<dt><b>stdout_is</b></dt> 
 
<dt><b>stdout_isnt</b></dt> 
<dd> <pre>   stdout_is  ( $coderef, $expected, 'description' );
   stdout_is    { ... } $expected, 'description';
   stdout_isnt( $coderef, $expected, 'description' );
   stdout_isnt  { ... } $expected, 'description';
    </pre> <p>stdout_is() captures output sent to &quot;STDOUT&quot; from $coderef and compares it against $expected. The test passes if equal.</p> <p>stdout_isnt() passes if &quot;STDOUT&quot; is not equal to $expected.</p> </dd> 
<dt><b>stdout_like</b></dt> 
 
<dt><b>stdout_unlike</b></dt> 
<dd> <pre>   stdout_like  ( $coderef, qr/$expected/, 'description' );
   stdout_like    { ... } qr/$expected/, 'description';
   stdout_unlike( $coderef, qr/$expected/, 'description' );
   stdout_unlike  { ... } qr/$expected/, 'description';
    </pre> <p>stdout_like() captures the output sent to &quot;STDOUT&quot; from $coderef and compares it to the regex in $expected. The test passes if the regex matches.</p> <p>stdout_unlike() passes if STDOUT does not match the regex.</p> </dd>
</dl> <h3>STDERR</h3>
<dl> 
<dt><b>stderr_is</b></dt> 
 
<dt><b>stderr_isnt</b></dt> 
<dd> <pre>   stderr_is  ( $coderef, $expected, 'description' );
   stderr_is    {... } $expected, 'description';
   stderr_isnt( $coderef, $expected, 'description' );
   stderr_isnt  {... } $expected, 'description';
    </pre> <p>stderr_is() is similar to &quot;stdout_is&quot;, except that it captures &quot;STDERR&quot;. The test passes if &quot;STDERR&quot; from $coderef equals $expected.</p> <p>stderr_isnt() passes if &quot;STDERR&quot; is not equal to $expected.</p> </dd> 
<dt><b>stderr_like</b></dt> 
 
<dt><b>stderr_unlike</b></dt> 
<dd> <pre>   stderr_like  ( $coderef, qr/$expected/, 'description' );
   stderr_like   { ...} qr/$expected/, 'description';
   stderr_unlike( $coderef, qr/$expected/, 'description' );
   stderr_unlike  { ...} qr/$expected/, 'description';
    </pre> <p>stderr_like() is similar to stdout_like() except that it compares the regex $expected to &quot;STDERR&quot; captured from $codref. The test passes if the regex matches.</p> <p>stderr_unlike() passes if &quot;STDERR&quot; does not match the regex.</p> </dd>
</dl> <h3>COMBINED OUTPUT</h3>
<dl> 
<dt><b>combined_is</b></dt> 
 
<dt><b>combined_isnt</b></dt> 
<dd> <pre>   combined_is   ( $coderef, $expected, 'description' );
   combined_is   {... } $expected, 'description';
   combined_isnt ( $coderef, $expected, 'description' );
   combined_isnt {... } $expected, 'description';
    </pre> <p>combined_is() directs &quot;STDERR&quot; to &quot;STDOUT&quot; then captures &quot;STDOUT&quot;. This is equivalent to UNIXs &quot;2&gt;&amp;1&quot;. The test passes if the combined &quot;STDOUT&quot; and &quot;STDERR&quot; from $coderef equals $expected.</p> <p>combined_isnt() passes if combined &quot;STDOUT&quot; and &quot;STDERR&quot; are not equal to $expected.</p> </dd> 
<dt><b>combined_like</b></dt> 
 
<dt><b>combined_unlike</b></dt> 
<dd> <pre>   combined_like   ( $coderef, qr/$expected/, 'description' );
   combined_like   { ...} qr/$expected/, 'description';
   combined_unlike ( $coderef, qr/$expected/, 'description' );
   combined_unlike { ...} qr/$expected/, 'description';
    </pre> <p>combined_like() is similar to combined_is() except that it compares a regex (&quot;$expected)&quot; to &quot;STDOUT&quot; and &quot;STDERR&quot; captured from $codref. The test passes if the regex matches.</p> <p>combined_unlike() passes if the combined &quot;STDOUT&quot; and &quot;STDERR&quot; does not match the regex.</p> </dd>
</dl> <h3>OUTPUT</h3>
<dl> 
<dt><b>output_is</b></dt> 
 
<dt><b>output_isnt</b></dt> 
<dd> <pre>   output_is  ( $coderef, $expected_stdout, $expected_stderr, 'description' );
   output_is    {... } $expected_stdout, $expected_stderr, 'description';
   output_isnt( $coderef, $expected_stdout, $expected_stderr, 'description' );
   output_isnt  {... } $expected_stdout, $expected_stderr, 'description';
    </pre> <p>The output_is() function is a combination of the stdout_is() and stderr_is() functions. For example:</p>  <pre>  output_is(sub {print &quot;foo&quot;; print STDERR &quot;bar&quot;;},'foo','bar');
    </pre> <p>is functionally equivalent to</p>  <pre>  stdout_is(sub {print &quot;foo&quot;;},'foo')
    &amp;&amp; stderr_is(sub {print STDERR &quot;bar&quot;;},'bar');
    </pre> <p>except that $coderef is only executed once.</p> <p>Unlike stdout_is() and stderr_is() which ignore STDERR and STDOUT respectively, output_is() requires both &quot;STDOUT&quot; and &quot;STDERR&quot; to match in order to pass. Setting either $expected_stdout or $expected_stderr to &quot;undef&quot; ignores &quot;STDOUT&quot; or &quot;STDERR&quot; respectively.</p>  <pre>  output_is(sub {print &quot;foo&quot;; print STDERR &quot;bar&quot;;},'foo',undef);
    </pre> <p>is the same as</p>  <pre>  stdout_is(sub {print &quot;foo&quot;;},'foo')
    </pre> <p>output_isnt() provides the opposite function of output_is(). It is a combination of stdout_isnt() and stderr_isnt().</p>  <pre>  output_isnt(sub {print &quot;foo&quot;; print STDERR &quot;bar&quot;;},'bar','foo');
    </pre> <p>is functionally equivalent to</p>  <pre>  stdout_isnt(sub {print &quot;foo&quot;;},'bar')
    &amp;&amp; stderr_isnt(sub {print STDERR &quot;bar&quot;;},'foo');
    </pre> <p>As with output_is(), setting either $expected_stdout or $expected_stderr to &quot;undef&quot; ignores the output to that facility.</p>  <pre>  output_isnt(sub {print &quot;foo&quot;; print STDERR &quot;bar&quot;;},undef,'foo');
    </pre> <p>is the same as</p>  <pre>  stderr_is(sub {print STDERR &quot;bar&quot;;},'foo')
    </pre> </dd> 
<dt><b>output_like</b></dt> 
 
<dt><b>output_unlike</b></dt> 
<dd> <pre>  output_like  ( $coderef, $regex_stdout, $regex_stderr, 'description' );
  output_like  { ... } $regex_stdout, $regex_stderr, 'description';
  output_unlike( $coderef, $regex_stdout, $regex_stderr, 'description' );
  output_unlike { ... } $regex_stdout, $regex_stderr, 'description';
    </pre> <p>output_like() and output_unlike() follow the same principles as output_is() and output_isnt() except they use a regular expression for matching.</p> <p>output_like() attempts to match $regex_stdout and $regex_stderr against &quot;STDOUT&quot; and &quot;STDERR&quot; produced by $coderef. The test passes if both match.</p>  <pre>  output_like(sub {print &quot;foo&quot;; print STDERR &quot;bar&quot;;},qr/foo/,qr/bar/);
    </pre> <p>The above test is successful.</p> <p>Like output_is(), setting either $regex_stdout or $regex_stderr to &quot;undef&quot; ignores the output to that facility.</p>  <pre>  output_like(sub {print &quot;foo&quot;; print STDERR &quot;bar&quot;;},qr/foo/,undef);
    </pre> <p>is the same as</p>  <pre>  stdout_like(sub {print &quot;foo&quot;; print STDERR &quot;bar&quot;;},qr/foo/);
    </pre> <p>output_unlike() test pass if output from $coderef doesn't match $regex_stdout and $regex_stderr.</p> </dd>
</dl> <h2>EXPORTS</h2>
<p>By default, all subroutines are exported by default.</p>
<ul> <li>:stdout - the subs with &quot;stdout&quot; in the name.</li> <li>:stderr - the subs with &quot;stderr&quot; in the name.</li> <li>:functions - the subs with &quot;_from&quot; at the end.</li> <li>:output - the subs with &quot;output&quot; in the name.</li> <li>:combined - the subs with &quot;combined&quot; in the name.</li> <li>:tests - everything that outputs TAP</li> <li>:all - everything (which is the same as the default)</li>
</ul> <h2>FUNCTIONS</h2> <h3>stdout_from</h3>
<pre>  my $stdout = stdout_from($coderef)
  my $stdout = stdout_from { ... };
</pre>
<p><b>stdout_from()</b> executes $coderef and captures STDOUT.</p> <h3>stderr_from</h3>
<pre>  my $stderr = stderr_from($coderef)
  my $stderr = stderr_from { ... };
</pre>
<p>stderr_from() executes $coderef and captures &quot;STDERR&quot;.</p> <h3>output_from</h3>
<pre>  my ($stdout, $stderr) = output_from($coderef)
  my ($stdout, $stderr) = output_from {...};
</pre>
<p>output_from() executes $coderef one time capturing both &quot;STDOUT&quot; and &quot;STDERR&quot;.</p> <h3>combined_from</h3>
<pre>  my $combined = combined_from($coderef);
  my $combined = combined_from {...};
</pre>
<p>combined_from() executes $coderef one time combines &quot;STDOUT&quot; and &quot;STDERR&quot;, and captures them. combined_from() is equivalent to using &quot;2&gt;&amp;1&quot; in UNIX.</p> <h2>AUTHOR</h2>
<p>Currently maintained by brian d foy, &quot;briandfoy@pobox.com&quot;.</p>
<p>Shawn Sorichetti, &quot;&lt;ssoriche@cpan.org&gt;&quot;</p> <h2>SOURCE AVAILABILITY</h2>
<p>This module is in Github:</p>

<pre>        http://github.com/briandfoy/test-output
</pre> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-test-output@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to chromatic whose TieOut.pm was the basis for capturing output.</p>
<p>Also thanks to rjbs for his help cleaning the documentation, and pushing me to Sub::Exporter. (This feature has been removed since it uses none of Sub::Exporter's strengths).</p>
<p>Thanks to David Wheeler for providing code block support and tests.</p>
<p>Thanks to Michael G Schwern for the solution to combining &quot;STDOUT&quot; and &quot;STDERR&quot;.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2005-2021 Shawn Sorichetti, All Rights Reserved.</p>
<p>This module is licensed under the Artistic License 2.0.</p>
