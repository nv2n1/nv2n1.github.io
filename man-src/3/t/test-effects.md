---
title: "Test::Effects(3)"
name: "test-effects"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-effects/"
description: "Test::Effects – Test all effects at once (return value, I/O, warnings, exceptions, etc.)"
---

<p>Test::Effects – Test all effects at once (return value, I/O, warnings, exceptions, etc.)</p> <h2>VERSION</h2>
<p>This document describes Test::Effects version 0.002000</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test::Effects;
    # Test all possible detectable side-effects of some code...
    effects_ok { your_code_here() }
           {
               return =&gt; $expected_scalar_context_return_value,
               warn   =&gt; qr/match expected warning text/,
               stdout =&gt; '',  # i.e. Doesn't print anything.
           }
           =&gt; 'Description of test';
    # Test only specifically requested side-effects of some code...
    effects_ok { your_code_here() }
           ONLY {
               return =&gt; \@expected_list_context_return_values,
               stderr =&gt; 'Expected output to STDERR',
               die    =&gt; undef,  # i.e. Doesn't die.
               exit   =&gt; undef,  # i.e. Doesn't exit either.
           }
           =&gt; 'Description of test';
    # Test that some code has no detectable side-effects...
    effects_ok { your_code_here() };</code></pre><h2>DESCRIPTION</h2>
<p>Test::Effects provides a single exported subroutine: &quot;effects_ok&quot;</p>
<p>This sub expects a block of code (or sub ref) as its first argument, followed by an optional hash ref as its second, and an optional string as its third.</p>
<p>The first argument specifies some code to be tested. This code is run in void context by default, but may instead be called in either list or scalar context, depending on the test specification provided by the second argument. The block is run within a call to &quot;Test::Trap::trap()&quot;, so all warnings, exceptions, output, and exit attempts are trapped. The block may contain calls to other Test::Builder-based testing modules; these are handled correctly within the overall test.</p>
<p>The second argument is a hash reference, whose entries specify the expected side-effects of executing the block. You specify the name of the side-effect you're interested in as the key, and the &quot;effect&quot; you expected as the value. Side-effects that are not explicitly specified are automatically tested for default behaviour (e.g. no warnings, no exceptions, no output, not call to &quot;exit()&quot;, etc. If the entire hash is omitted, all possible side-effects are tested for default behaviour (in other words, did the block of code have <i>no</i> side-effects whatsoever?)</p>
<p>The third argument is the overall description of the test (i.e. the usual final argument for Perl tests). If omitted, &quot;effects_ok()&quot; generates a description based on the line number at which it was called.</p> <h2>INTERFACE</h2> <h3>&quot;use Test::Effects;&quot;</h3>
<p>Loads the module, and exports the &quot;effects_ok()&quot;, &quot;VERBOSE()&quot;, &quot;ONLY()&quot;, and &quot;TIME()&quot; subroutines (see below). Also exports the standard interface from the Test::More module.</p> <h3>&quot;use Test::Effects tests =&gt; $N;&quot;</h3>
<p>Exactly the same as:</p>

<pre>    use Test::More tests =&gt; $N;
</pre>
<p>In fact, &quot;use Test::Effects&quot; can take all the same arguments as &quot;use Test::More&quot;.</p> <h3>&quot;use Test::Effects import =&gt; [':minimal'];&quot;</h3>
<p>Only export the &quot;effects_ok()&quot; subroutine.</p>
<p>Do not export &quot;VERBOSE()&quot;, &quot;ONLY()&quot;, &quot;TIME()&quot;, or any of the Test::More interface.</p> <h3>&quot;use Test::Effects import =&gt; [':more'];&quot;</h3>
<p>Only export the &quot;effects_ok()&quot; subroutine and the Test::More interface</p>
<p>Do not export &quot;VERBOSE()&quot;, &quot;ONLY()&quot;, or &quot;TIME()&quot;.</p> <h3>&quot;effects_ok {BLOCK} {EFFECTS_HASH} =&gt; 'TEST_DESCRIPTION';&quot;</h3>
<p>Test the code in the block, ensuring that the side-effects named by the keys of the hash match the corresponding hash values. Both the hash and the description arguments are optional.</p>
<p>The effects that can be specified as key/value pairs in the hash are:</p>
<dl> 
<dt>&quot;void_return =&gt; undef&quot;</dt> 
<dd>Call the block in void context.</dd> 
<dt>&quot;return =&gt; $ARRAY_REFERENCE&quot;</dt> 
 
<dt>&quot;list_return =&gt; $ANY_SCALAR_VALUE&quot;</dt> 
<dd>Call the block in list context. The final value evaluated in the block should (deeply) match the specified array ref or scalar value of the option.</dd> 
<dt>&quot;return =&gt; $NON_ARRAYREF&quot;</dt> 
 
<dt>&quot;scalar_return =&gt; $ANY_SCALAR_VALUE&quot;</dt> 
<dd>Call the block in scalar context. The final value evaluated in block should match the specified scalar value of the option.</dd> 
<dt>&quot;stdout =&gt; $STRING&quot;</dt> 
<dd>What the block wrote to &quot;STDOUT&quot; should be &quot;eq&quot; to $STRING.</dd> 
<dt>&quot;stdout =&gt; $REGEX&quot;</dt> 
<dd>What the block wrote to &quot;STDOUT&quot; should be match $REGEX.</dd> 
<dt>&quot;stdout =&gt; $CODE_REF&quot;</dt> 
<dd>The subroutine specified by the code ref should return true when passed what the block wrote to &quot;STDOUT&quot;. <p>The subroutine can call nested tests (such as Test::More's &quot;is&quot;) or Test::Tolerant's &quot;is_tol&quot;) and these will be correctly handled.</p> </dd> 
<dt>&quot;stderr =&gt; $STRING&quot;</dt> 
 
<dt>&quot;stderr =&gt; $REGEX&quot;</dt> 
 
<dt>&quot;stderr =&gt; $CODE_REF&quot;</dt> 
<dd>What the block writes to &quot;STDERR&quot; should &quot;match&quot; the specified value (either &quot;eq&quot;, or &quot;=~&quot;, or return true when passed as an argument). <p>Note that, if this option is not specified, but the 'warn' option (see below) <i>is</i> specified, then this option defaults to the value of the 'warn' option.</p> </dd> 
<dt>&quot;warn =&gt; $STRING&quot;</dt> 
 
<dt>&quot;warn =&gt; $REGEX&quot;</dt> 
 
<dt>&quot;warn =&gt; $CODE_REF&quot;</dt> 
 
<dt>&quot;warn =&gt; [ $STRING1, $REGEX2, $CODE_REF3, $ETC ]&quot;</dt> 
<dd>The block should issue the specified number of warnings, and each of these warnings should match the corresponding value specified, in the order specified.</dd> 
<dt>&quot;die =&gt; $STRING&quot;</dt> 
 
<dt>&quot;die =&gt; $REGEX&quot;</dt> 
 
<dt>&quot;die =&gt; $CODE_REF&quot;</dt> 
<dd>The block should raise an exception, which should match the value specified. <p>Note: when using OO exceptions, use a code ref to test them:</p>  <pre>    die =&gt; sub { shift-&gt;isa('X::BadData') }
    </pre> <p>You can also use Test::More-ish tests, if you prefer:</p>  <pre>    die =&gt; sub { isa_ok(shift, 'X::BadData') }
    </pre> </dd> 
<dt>&quot;exit =&gt; $NUMBER&quot;</dt> 
 
<dt>&quot;exit =&gt; $REGEX&quot;</dt> 
 
<dt>&quot;exit =&gt; $CODE_REF&quot;</dt> 
<dd>The block should call &quot;exit()&quot; and the exit code should match the value specified.</dd> 
<dt>&quot;timing =&gt; { min =&gt; $MIN_SEC, max =&gt; $MAX_SEC }&quot;</dt> 
 
<dt>&quot;timing =&gt; [$MIN_SEC, $MAX_SEC]&quot;</dt> 
 
<dt>&quot;timing =&gt; $MAX_SEC&quot;</dt> 
<dd>This option performs a separate timing measurment for the block, by running it multiple times over at least 1 cpu-second and averaging the times required for each run (i.e. like the Benchmark module does). <p>When passed a hash reference, the 'min' and 'max' entries specify the range of allowable timings (in seconds) for the block. For example:</p>  <pre>    # Test our new snooze() function...
    effects_ok { snooze(1.5, plus_or_minus=&gt;0.2); }
               {
                    timing =&gt; { min =&gt; 1.3, max =&gt; 1.7 },
               }
               =&gt; 'snooze() slept about the right amount of time';
    </pre> <p>The default for 'min' is zero seconds; the default for 'max' is eternity.</p> <p>If you use an array reference instead of a hash reference, the first value in the array is taken as the minimum time, and the final value is taken as the maximum allowed time. Hence the above time specification could also be written:</p>  <pre>    timing =&gt; [ 1.3, 1.7 ],
    </pre> <p>But don't write:</p>  <pre>    timing =&gt; [ 1.3 .. 1.7 ],
    </pre> <p>(unless your limits are integers), because Perl truncates the bounds of a range, so it treats &quot;[1.3 .. 1.7]&quot; as &quot;[1 .. 1]&quot;.</p> <p>If you use a number instead of a reference, then number is taken as the maximum time allowed:</p>  <pre>    timing =&gt; 3.2,    # Same as: timing =&gt; { min =&gt; 0, max =&gt; 3.2 }
    </pre> <p>If you do not specify either time limit:</p>  <pre>    timing =&gt; {},
    </pre> <p>or:</p>  <pre>    timing =&gt; [],
    </pre> <p>then the &quot;zero-to-eternity&quot; defaults are used and &quot;effects_ok()&quot; simply times the block and reports the timing (as a success).</p> <p>Note that the timings measured using this option are considerably more accurate than those produced by the &quot;TIME =&gt; 1&quot; option (see below), but also take significantly longer to measure.</p> </dd>
</dl>
<p>Other configuration options that can be specified as key/value pairs in the hash are:</p>
<dl> 
<dt>&quot;VERBOSE =&gt; $BOOLEAN&quot;</dt> 
<dd>If the value is true, all side-effect tests are reported individually (running them in a subtest). <p>When this option is false (or omitted) only the overall result, plus any individual failures, are reported.</p> </dd> 
<dt>&quot;ONLY =&gt; $BOOLEAN&quot;</dt> 
<dd>If the value is true, only the effects explicitly requested by the other keys of this hash are tested for. In other words, this option causes &quot;effects_ok()&quot; to omit the &quot;default&quot; tests for unnamed side-effects. <p>When this option is false (or omitted) unspecified options are tested for their expected default behaviour.</p> </dd> 
<dt>&quot;TIME =&gt; $BOOLEAN&quot;</dt> 
<dd>If the value is true, the block is timed as it is executed. The timing is reported in the final TAP line. <p>Note that this option is entirely independent of the 'timing' option (which times the block repeatedly and then tests it against specified limits).</p> <p>In contrast, the 'TIME' option merely times the block once, while it is being evaluated for the other tests. This is much less accurate, but also much faster and much less intrusive, when you merely want an rough indication of performance.</p> </dd> 
<dt>&quot;WITHOUT =&gt; 'Module::Name'&quot;</dt> 
 
<dt>&quot;WITHOUT =&gt; qr/Module::.*/&quot;</dt> 
<dd>Execute the block as if the specified module (or all modules matching the specified pattern) were not installed.</dd> 
<dt>&quot;WITHOUT =&gt; 'lib/path/'&quot;</dt> 
 
<dt>&quot;WITHOUT =&gt; qr{lib/*}&quot;</dt> 
<dd>Execute the block as if the specified library directory (or all directories matching the specified pattern) were not accessible. <p>The specified patch <i>must</i> include at least one slash (&quot;/&quot;), otherwise it will be interpreted as a module name (see above). You can always add a redundant slash at the end of the path, if necessary:</p>  <pre>    WITHOUT =&gt; 'lib',     # Test without the C&lt;lib.pm&gt; module
    WITHOUT =&gt; 'lib/',    # Test without the C&lt;lib&gt; directory
    </pre> </dd>
</dl> <h3>&quot;VERBOSE <i>$HASH_REF</i>&quot;</h3>
<p>A call to:</p>

<pre>    effects_ok { BLOCK }
               VERBOSE { return =&gt; 0, stdout =&gt; 'ok' }
</pre>
<p>is just a shorthand for:</p>

<pre>    effects_ok { BLOCK }
               { return =&gt; 0, stdout =&gt; 'ok', VERBOSE =&gt; 1 }
</pre> <h3>&quot;ONLY <i>$HASH_REF</i>&quot;</h3>
<p>A call such as:</p>

<pre>    effects_ok { BLOCK }
               ONLY { return =&gt; 0, stdout =&gt; 'ok' }
</pre>
<p>is just a shorthand for:</p>

<pre>    effects_ok { BLOCK }
               { return =&gt; 0, stdout =&gt; 'ok', ONLY =&gt; 1 }
</pre> <h3>&quot;TIME <i>$HASH_REF</i>&quot;</h3>
<p>A call such as:</p>

<pre>    effects_ok { BLOCK }
               TIME { return =&gt; 0, stdout =&gt; 'ok' }
</pre>
<p>is just a shorthand for:</p>

<pre>    effects_ok { BLOCK }
               { return =&gt; 0, stdout =&gt; 'ok', TIME =&gt; 1 }
</pre>
<p>Note that the &quot;VERBOSE&quot;, &quot;ONLY&quot;, and &quot;TIME&quot; subs can be &quot;stacked&quot; (in any combination and order):</p>

<pre>    effects_ok { BLOCK }
               TIME ONLY VERBOSE { return =&gt; 0, stdout =&gt; 'ok' }
    effects_ok { BLOCK }
               VERBOSE ONLY { return =&gt; 0, stdout =&gt; 'ok' }
</pre> <h3>&quot;use Test::Effects::VERBOSE;&quot;</h3>
<p>This causes every subsequent call to &quot;effects_ok()&quot; in the current lexical scope to act as if it had a &quot;VERBOSE =&gt; 1&quot; option set.</p>
<p>Note, however, that an explicit &quot;VERBOSE =&gt; 0&quot; in any call in the scope overrides this default.</p> <h3>&quot;no Test::Effects::VERBOSE;&quot;</h3>
<p>This causes every subsequent call to &quot;effects_ok()&quot; in the current lexical scope to act as if it had a &quot;VERBOSE =&gt; 0&quot; option set. Again, however, an explicit &quot;VERBOSE =&gt; 1&quot; in any call in the scope overrides this default.</p> <h3>&quot;use Test::Effects::ONLY;&quot;</h3>
<p>This causes every subsequent call to &quot;effects_ok()&quot; in the current lexical scope to act as if it had a &quot;ONLY =&gt; 1&quot; option set.</p>
<p>Note, however, that an explicit &quot;ONLY =&gt; 0&quot; in any call in the scope overrides this default.</p> <h3>&quot;no Test::Effects::ONLY;&quot;</h3>
<p>This causes every subsequent call to &quot;effects_ok()&quot; in the current lexical scope to act as if it had a &quot;ONLY =&gt; 0&quot; option set. Again, however, an explicit &quot;ONLY =&gt; 1&quot; in any call in the scope overrides this default.</p> <h3>&quot;use Test::Effects::TIME;&quot;</h3>
<p>This causes every subsequent call to &quot;effects_ok()&quot; in the current lexical scope to act as if it had a &quot;TIME =&gt; 1&quot; option set.</p>
<p>Note, however, that an explicit &quot;TIME =&gt; 0&quot; in any call in the scope overrides this default.</p> <h3>&quot;no Test::Effects::TIME;&quot;</h3>
<p>This causes every subsequent call to &quot;effects_ok()&quot; in the current lexical scope to act as if it had <i>no</i> &quot;TIME =&gt; 0&quot; option set. Again, however, an explicit &quot;TIME =&gt; 1&quot; in any call in the scope overrides this default.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>&quot;Second argument to effects_ok() must be hash or hash reference, not %s&quot;</dt> 
<dd>&quot;effects_ok()&quot; expects a hash as its second argument, but you passed something else. This can happen if you forget to put braces around a single option, such as:  <pre>    effects_ok { test_code() }
               warn =&gt; qr/Missing arg/;
    </pre> <p>That needs to be:</p>  <pre>    effects_ok { test_code() }
               { warn =&gt; qr/Missing arg };
    </pre> <p>Or you may have accidentally used an array instead of a hash:</p>  <pre>    effects_ok { test_code() }
               [ warn =&gt; qr/Missing arg ];
    </pre> <p>That is not supported, as it is being reserved for a future feature.</p> </dd> 
<dt>&quot;Invalid timing specification: timing =&gt; %s&quot;</dt> 
<dd>The 'timing' option expects a hash reference, array reference, or a single number as its value. You specified some value that was something else (and which &quot;effects_ok()&quot; therefore didn't understand).</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>Test::Effects requires no configuration files or environment variables.</p> <h2>DEPENDENCIES</h2>
<p>Requires Perl 5.14 (or better).</p>
<p>Requires the Test::Trap module, v0.2.1 (or better).</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>Ironically, the test suite for this module is as yet unsatisfactory. (T.D.D. Barbie says: &quot;Testing test modules is <b></b><b><i>HARD!</i></b><b></b>&quot;)</p>
<p>No other bugs have been reported.</p>
<p>Please report any bugs or feature requests to &quot;bug-test-effects@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;.</p> <h2>AUTHOR</h2>
<p>Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>Copyright (c) 2012, Damian Conway &quot;&lt;DCONWAY@CPAN.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
