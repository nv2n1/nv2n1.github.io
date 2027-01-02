---
title: "Test::Trap(3)"
name: "test-trap"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-trap/"
description: "Test::Trap – Trap exit codes, exceptions, output, etc."
---

<p>Test::Trap – Trap exit codes, exceptions, output, etc.</p> <h2>VERSION</h2>
<p>Version 0.3.5</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More;
  use Test::Trap;
  my @r = trap { some_code(@some_parameters) };
  is ( $trap-&gt;exit, 1, 'Expecting &amp;some_code to exit with 1' );
  is ( $trap-&gt;stdout, '', 'Expecting no STDOUT' );
  like ( $trap-&gt;stderr, qr/^Bad parameters; exiting\b/, 'Expecting warnings.' );</code></pre><h2>DESCRIPTION</h2>
<p>Primarily (but not exclusively) for use in test scripts: A block eval on steroids, configurable and extensible, but by default trapping (Perl) STDOUT, STDERR, warnings, exceptions, would-be exit codes, and return values from boxed blocks of test code.</p>
<p>The values collected by the latest trap can then be queried or tested through a special trap object.</p> <h2>EXPORT</h2>
<p>A function and a scalar may be exported by any name. The function (by default named &quot;trap&quot;) is an analogue to block <b>eval()</b>, and the scalar (by default named $trap) is the corresponding analogue to $@.</p>
<p>Optionally, you may specify the layers of the exported trap. Layers may be specified by name, with a colon sigil. Multiple layers may be given in a list, or just stringed together like &quot;:flow:stderr:warn&quot;.</p>
<p>(For the advanced user, you may also specify anonymous layer implementations -- i.e. an appropriate subroutine.)</p>
<p>See below for a list of the built-in layers, most of which are enabled by default. Note, finally, that the ordering of the layers matter: The :raw layer is always on the bottom (anything underneath it is ignored), and any other &quot;flow control&quot; layers used should be right down there with it.</p> <h2>FUNCTION</h2> <h3>trap BLOCK</h3>
<p>This function may be exported by any name, but defaults to &quot;trap&quot;.</p>
<p>By default, traps exceptions (like block eval), but also exits and exit codes, returns and return values, context, and (Perl) output on STDOUT or STDERR, and warnings. All information trapped can be queried through the trap object, which is by default exported as $trap, but can be exported by any name.</p>
<p>The value returned from &quot;trap&quot; mimics that returned from &quot;eval&quot;: If the <i>BLOCK</i> would die or exit, it returns an undefined value in scalar context or an empty list in list context; otherwise it returns whatever the <i>BLOCK</i> would return in the given context (also available as the trapped return values).</p> <h2>TRAP LAYERS</h2>
<p>Exactly what the &quot;trap&quot; traps depends on the layers of the trap. It is possible to register more (see Test::Trap::Builder), but the following layers are pre-defined by this module:</p> <h3>:raw</h3>
<p>The only built-in terminating layer, at which the processing of the layers stops, and the actual call to the user code is performed. On success, it collects the return value(s) in the appropriate context. Pushing the :raw layer on a trap will for most purposes remove all layers below.</p> <h3>:die</h3>
<p>The layer emulating block eval, trapping normal exceptions.</p> <h3>:exit</h3>
<p>The third &quot;flow control&quot; layer, capturing exit codes if anything used in the dynamic scope of the trap calls <b>CORE::GLOBAL::exit()</b>. (See CAVEATS below for more.)</p> <h3>:flow</h3>
<p>A shortcut for :raw:die:exit (effectively pushing all three layers on the trap). Since this includes :raw, it is also terminating: Pushing :flow on a trap will effectively remove all layers below.</p> <h3>:stdout, :stderr</h3>
<p>Layers trapping Perl output on STDOUT and STDERR, respectively.</p> <h3>:stdout(perlio), :stderr(perlio)</h3>
<p>As above, but specifying a capture strategy using PerlIO::scalar. If this strategy is not available (typically if PerlIO is not), this is an error. See &quot;CAPTURE STRATEGIES&quot;.</p> <h3>:stdout(tempfile), :stderr(tempfile)</h3>
<p>As above, but specifying a capture strategy using File::Temp. Note that this is the default strategy, unless the &quot;:output()&quot; layer is used to set another default. See &quot;CAPTURE STRATEGIES&quot;.</p> <h3>:stdout(a;b;c), :stderr(a,b,c)</h3>
<p>(Either syntax, commas or semicolons, is permitted, as is any number of names in the list.) As above, but specifying the capture strategy by the first existing name among <i>a</i>, <i>b</i>, and <i>c</i>. If no such strategy is found, this is an error. See &quot;CAPTURE STRATEGIES&quot;.</p> <h3>:warn</h3>
<p>A layer trapping warnings, with additional tee: If STDERR is open, it will also print the warnings there. (This output may be trapped by the :stderr layer, be it above or below the :warn layer.)</p> <h3>:default</h3>
<p>A short-cut for :raw:die:exit:stdout:stderr:warn (effectively pushing all six layers on the trap). Since this includes :raw, it is also terminating: Pushing :default on a trap will effectively remove all layers below.</p>
<p>The other interesting property of :default is that it is what every trap starts with: In order not to include the six layers that make up :default, you need to push a terminating layer (such as :raw or :flow) on the trap.</p> <h3>:on_fail(m)</h3>
<p>A (non-default, non-trapping) layer that installs a callback method (by name) <i>m</i> to be run on test failures. To run the &quot;diag_all&quot; method every time a test fails:</p>

<pre>  use Test::Trap qw/ :on_fail(diag_all) /;
</pre> <h3>:void, :scalar, :list</h3>
<p>These (non-default, non-trapping) layers will cause the trapped user code to be run in void, scalar, or list context, respectively. (By default, the trap will propagate context, that is, it will run the code in whatever context the trap itself is in.)</p>
<p>If more than one of these layers are pushed on the trap, the deepest (that is, leftmost) takes precedence:</p>

<pre>  use Test::Trap qw/ :scalar:void:list /;
  trap { 42, 13 };
  $trap-&gt;return_is_deeply( [ 13 ], 'Scalar comma.' );
</pre> <h3>:output(a;b;c)</h3>
<p>A (non-default, non-trapping) layer that sets the default capture strategy for any output trapping (&quot;:stdout&quot;, &quot;:stderr&quot;, or other similarly defined) layers below iton the trap.</p>

<pre>  use Test::Trap qw/ :output(systemsafe) /;
  trap { system echo =&gt; 'Hello Unix!' }; # trapped!
  use Test::Trap qw/ :flow:stderr:output(systemsafe):stdout /;
  trap { system echo =&gt; 'Hello Unix!' }; # *not* trapped!
  trap { system q/ echo 'Hello Unix!' &gt;&amp;2 / }; # trapped!
</pre>
<p>See &quot;CAPTURE STRATEGIES&quot;.</p> <h2>CAPTURE STRATEGIES</h2>
<p>How output is trapped, depends on the capture strategy used. It is possible to register more (see Test::Trap::Builder), but the following strategies are pre-defined by this module:</p> <h3>tempfile</h3>
<p>The default capture strategy, provided by Test::Trap::Builder::TempFile, in which output is temporarily redirected to (and read back from) a tempfile.</p> <h3>tempfile-preserve</h3>
<p>A variant of the capture strategy provided by Test::Trap::Builder::TempFile, in which the handles used to write to and read from the tempfile are both binmoded with the same perlio layers as the trapped output handle originally had.</p>
<p>Caveat emptor: If the handle has perlio custom layers, they may (or may not) fail to apply to the tempfile read and write handles.</p> <h3>systemsafe</h3>
<p>A capture strategy provided by Test::Trap::Builder::SystemSafe, like the default strategy, except it outputs on file handles with the same file descriptors as the trapped output handle originally had, and so can be used to trap output from forked-off processes, including <b>system()</b>.</p>
<p>This strategy may be &quot;safe&quot; in relation to forked-off processes, but it is fragile. For one, it only works with handles that have &quot;real&quot; file descriptors. For another, it depends on the original file descriptors being available after closing. (If signal handlers or threads open files, they may well not be.) And it may fail in other ways. But in relation to forked-off processes, the other pre-defined strategies will silently fail to trap, as will similarly simple strategies. This one, when not crashing, will trap that output.</p> <h3>systemsafe-preserve</h3>
<p>A variant of the capture strategy provided by Test::Trap::Builder::SystemSafe, in which the handles used to write to and read from the tempfile are both binmoded with the same perlio layers as the trapped output handle originally had.</p>
<p>Caveat emptor: If the handle has perlio custom layers, they may (or may not) fail to apply to the tempfile read and write handles.</p> <h3>perlio</h3>
<p>A capture strategy provided by Test::Trap::Builder::PerlIO, in which output is temporarily redirected to an in-memory file via PerlIO::scalar.</p>
<p>If PerlIO::scalar is not available, neither is this strategy.</p> <h2>RESULT ACCESSORS</h2>
<p>The following methods may be called on the trap objects after any trap has been sprung, and access the outcome of the run.</p>
<p>Any property will be undef if not actually trapped -- whether because there is no layer to trap them or because flow control passed them by. (If there is an active and successful trap layer, empty strings and empty arrays trapped will of course be defined.)</p>
<p>When properties are set, their values will be as follows:</p> <h3>leaveby</h3>
<p>A string indicating how the trap terminated: &quot;return&quot;, &quot;die&quot;, or &quot;exit&quot;.</p> <h3>die</h3>
<p>The exception, if the latest trap threw one.</p> <h3>exit</h3>
<p>The exit code, if the latest trap tried to exit (by way of the trap's own &amp;CORE::GLOBAL::exit only; see &quot;CAVEATS&quot;).</p> <h3>return [INDEX ...]</h3>
<p>Returns undef if the latest trap did not terminate with a return; otherwise returns three different views of the return array:</p>
<ul> <li>if no <i>INDEX</i> is passed, returns a reference to the array (NB! an empty array of indices qualifies as &quot;no index&quot;)</li> <li>if called with at least one <i>INDEX</i> in scalar context, returns the array element indexed by the first <i>INDEX</i> (ignoring the rest)</li> <li>if called with at least one <i>INDEX</i> in list context, returns the slice of the array by these indices</li>
</ul>
<p>Note: The array will hold but a single value if the trap was sprung in scalar context, and will be empty if it was in void context.</p> <h3>stdout, stderr</h3>
<p>The captured output on the respective file handles.</p> <h3>warn [INDEX]</h3>
<p>Returns undef if the latest trap had no warning-trapping layer; otherwise returns three different views of the warn array:</p>
<ul> <li>if no <i>INDEX</i> is passed, returns a reference to the array (NB! an empty array of indices qualifies as &quot;no index&quot;)</li> <li>if called with at least one <i>INDEX</i> in scalar context, returns the array element indexed by the first <i>INDEX</i> (ignoring the rest)</li> <li>if called with at least one <i>INDEX</i> in list context, returns the slice of the array by these indices</li>
</ul> <h3>wantarray</h3>
<p>The context in which the latest code trapped was called. (By default a propagated context, but layers can override this.)</p> <h3>list, scalar, void</h3>
<p>True if the latest code trapped was called in the indicated context. (By default the code will be called in a propagated context, but layers can override this.)</p> <h2>RESULT TESTS</h2>
<p>For each accessor, a number of convenient standard test methods are also available. By default, these are a few standard tests from Test::More, plus the &quot;nok&quot; test (a negated &quot;ok&quot; test). All for convenience:</p> <h3><i>ACCESSOR</i>_ok [INDEX,] TEST_NAME</h3> <h3><i>ACCESSOR</i>_nok [INDEX,] TEST_NAME</h3> <h3><i>ACCESSOR</i>_is [INDEX,] SCALAR, TEST_NAME</h3> <h3><i>ACCESSOR</i>_isnt [INDEX,] SCALAR, TEST_NAME</h3> <h3><i>ACCESSOR</i>_isa_ok [INDEX,] SCALAR, INVOCANT_NAME</h3> <h3><i>ACCESSOR</i>_like [INDEX,] REGEX, TEST_NAME</h3> <h3><i>ACCESSOR</i>_unlike [INDEX,] REGEX, TEST_NAME</h3> <h3><i>ACCESSOR</i>_is_deeply STRUCTURE, TEST_NAME</h3>
<p><i>INDEX</i> is not optional: It is required for array accessors (like &quot;return&quot; and &quot;warn&quot;), and disallowed for scalar accessors. Note that the &quot;is_deeply&quot; test does not accept an index. Even for array accessors, it operates on the entire array.</p>
<p>For convenience and clarity, tests against a flow control <i>ACCESSOR</i> (&quot;return&quot;, &quot;die&quot;, &quot;exit&quot;, or any you define yourself) will first test whether the trap was left by way of the flow control mechanism in question, and fail with appropriate diagnostics otherwise.</p> <h3>did_die, did_exit, did_return</h3>
<p>Conveniences: Tests whether the trap was left by way of the flow control mechanism in question. Much like &quot;leaveby_is('die')&quot; etc, but with better diagnostics and (run-time) spell checking.</p> <h3>quiet</h3>
<p>Convenience: Passes if zero-length output was trapped on both STDOUT and STDERR, and generate better diagnostics otherwise.</p> <h2>UTILITIES</h2> <h3>diag_all</h3>
<p>Prints a diagnostic message (as per &quot;diag&quot; in Test::More) consisting of a dump (in Perl code, as per Data::Dump) of the trap object.</p> <h3>diag_all_once</h3>
<p>As &quot;diag_all&quot;, except if this instance of the trap object has already been diag_all_once'd, the diagnostic message will instead consist of the string &quot;(as above)&quot;.</p>
<p>This could be useful with the &quot;on_fail&quot; layer:</p>

<pre>  use Test::Trap qw/ :on_fail(diag_all_once) /;
</pre> <h2>CAVEATS</h2>
<p>This module must be loaded before any code containing <b>exit()</b>s to be trapped is compiled. Any <b>exit()</b> already compiled won't be trappable, and will terminate the program anyway.</p>
<p>This module overrides &amp;CORE::GLOBAL::exit, so may not work correctly (or even at all) in the presence of other code overriding &amp;CORE::GLOBAL::exit. More precisely: This module installs its own <b>exit()</b> on entry of the block, and restores the previous one, if any, only upon leaving the block.</p>
<p>If you use <b>fork()</b> in the dynamic scope of a trap, beware that the (default) :exit layer of that trap does not trap <b>exit()</b> in the children, but passes them to the outer handler. If you think about it, this is what you are likely to want it to do in most cases.</p>
<p>Note that the (default) :exit layer only traps &amp;CORE::GLOBAL::exit calls (and bare <b>exit()</b> calls that compile to that). It makes no attempt to trap <b>CORE::exit()</b>, <b>POSIX::_exit()</b>, <b>exec()</b>, untrapped exceptions from <b>die()</b>, nor segfault. Nor does it attempt to trap anything else that might terminate the program. The trap is a block eval on steroids -- not the last block eval of Krypton!</p>
<p>This module traps warnings using $SIG{__WARN__}, so may not work correctly (or even at all) in the presence of other code setting this handler. More precisely: This module installs its own __WARN__ handler on entry of the block, and restores the previous one, if any, only upon leaving the block.</p>
<p>The (default) :stdout and :stderr handlers will not trap output from <b>system()</b> calls.</p>
<p>Threads? No idea. It might even work correctly.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests directly to the author.</p> <h2>AUTHOR</h2>
<p>Eirik Berg Hanssen, &quot;&lt;ebhanssen@cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006-2014 Eirik Berg Hanssen, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
