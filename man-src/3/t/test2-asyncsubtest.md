---
title: "Test2::AsyncSubtest(3)"
name: "test2-asyncsubtest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-asyncsubtest/"
description: "Test2::AsyncSubtest – Object representing an async subtest."
---

<p>Test2::AsyncSubtest – Object representing an async subtest.</p> <h2>DESCRIPTION</h2>
<p>Regular subtests have a limited scope, they start, events are generated, then they close and send an Test2::Event::Subtest event. This is a problem if you want the subtest to keep receiving events while other events are also being generated. This class implements subtests that stay open until you decide to close them.</p>
<p>This is mainly useful for tools that start a subtest in one process and then spawn children. In many cases it is nice to let the parent process continue instead of waiting on the children.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::AsyncSubtest;
    my $ast = Test2::AsyncSubtest-&gt;new(name =&gt; foo);
    $ast-&gt;run(sub {
        ok(1, "Event in parent" );
    });
    ok(1, "Event outside of subtest");
    $ast-&gt;run_fork(sub {
        ok(1, "Event in child process");
    });
    ...
    $ast-&gt;finish;
    done_testing;</code></pre><h2>CONSTRUCTION</h2>
<pre>    my $ast = Test2::AsyncSubtest-&gt;new( ... );
</pre>
<dl> 
<dt>name =&gt; $name (required)</dt> 
<dd>Name of the subtest. This construction argument is required.</dd> 
<dt>send_to =&gt; $hub (optional)</dt> 
<dd>Hub to which the final subtest event should be sent. This must be an instance of Test2::Hub or a subclass. If none is specified then the current top hub will be used.</dd> 
<dt>trace =&gt; $trace (optional)</dt> 
<dd>File/Line to which errors should be attributed. This must be an instance of Test2::Util::Trace. If none is specified then the file/line where the constructor was called will be used.</dd> 
<dt>hub =&gt; $hub (optional)</dt> 
<dd>Use this to specify a hub the subtest should use. By default a new hub is generated. This must be an instance of Test2::AsyncSubtest::Hub.</dd>
</dl> <h2>METHODS</h2> <h3>SIMPLE ACCESSORS</h3>
<dl> 
<dt>$bool = $ast-&gt;active</dt> 
<dd>True if the subtest is active. The subtest is active if its hub appears in the global hub stack. This is true when &quot;$ast-&gt;run(...)&quot; us running.</dd> 
<dt>$arrayref = $ast-&gt;children</dt> 
<dd>Get an arrayref of child processes/threads. Numerical items are PIDs, blessed items are threads instances.</dd> 
<dt>$arrayref = $ast-&gt;events</dt> 
<dd>Get an arrayref of events that have been sent to the subtests hub.</dd> 
<dt>$bool = $ast-&gt;finished</dt> 
<dd>True if finished() has already been called.</dd> 
<dt>$hub = $ast-&gt;hub</dt> 
<dd>The hub created for the subtest.</dd> 
<dt>$int = $ast-&gt;id</dt> 
<dd>Attach/Detach counter. Used internally, not useful to users.</dd> 
<dt>$str = $ast-&gt;name</dt> 
<dd>Name of the subtest.</dd> 
<dt>$pid = $ast-&gt;pid</dt> 
<dd>PID in which the subtest was created.</dd> 
<dt>$tid = $ast-&gt;tid</dt> 
<dd>Thread ID in which the subtest was created.</dd> 
<dt>$hub = $ast-&gt;send_to</dt> 
<dd>Hub to which the final subtest event should be sent.</dd> 
<dt>$arrayref = $ast-&gt;stack</dt> 
<dd>Stack of async subtests at the time this one was created. This is mainly for internal use.</dd> 
<dt>$trace = $ast-&gt;trace</dt> 
<dd>Test2::Util::Trace instance used for error reporting.</dd>
</dl> <h3>INTERFACE</h3>
<dl> 
<dt>$ast-&gt;attach($id)</dt> 
<dd>Attach a subtest in a child/process to the original. <p><b>Note:</b> &quot;my $id = $ast-&gt;cleave&quot; must have been called in the parent process/thread before the child was started, the id it returns must be used in the call to &quot;$ast-&gt;attach($id)&quot;</p> </dd> 
<dt>$id = $ast-&gt;cleave</dt> 
<dd>Prepare a slot for a child process/thread to attach. This must be called BEFORE the child process or thread is started. The ID returned is used by attach(). <p>This must only be called in the original process/thread.</p> </dd> 
<dt>$ctx = $ast-&gt;context</dt> 
<dd>Get an Test2::API::Context instance that can be used to send events to the context in which the hub was created. This is not a canonical context, you should not call &quot;$ctx-&gt;release&quot; on it.</dd> 
<dt>$ast-&gt;detach</dt> 
<dd>Detach from the parent in a child process/thread. This should be called just before the child exits.</dd> 
<dt>$ast-&gt;finish</dt> 
 
<dt>$ast-&gt;finish(%options)</dt> 
<dd>Finish the subtest, wait on children, and send the final subtest event. <p>This must only be called in the original process/thread.</p> <p><b>Note:</b> This calls &quot;$ast-&gt;wait&quot;.</p> <p>These are the options:</p> </dd>
</dl> <dl> 
<dt>collapse =&gt; 1</dt> 
<dd>This intelligently allows a subtest to be empty. <p>If no events bump the test count then the subtest no final plan will be added. The subtest will not be considered a failure (normally an empty subtest is a failure).</p> <p>If there are no events at all the subtest will be collapsed into an Test2::Event::Ok event.</p> </dd> 
<dt>silent =&gt; 1</dt> 
<dd>This will prevent finish from generating a final Test2::Event::Subtest event. This effectively ends the subtest without it affecting the parent subtest (or top level test).</dd> 
<dt>no_plan =&gt; 1</dt> 
<dd>This will prevent a final plan from being added to the subtest for you when none is directly specified.</dd> 
<dt>skip =&gt; &quot;reason&quot;</dt> 
<dd>This will issue an Test2::Event::Skip instead of a subtest. This will throw an exception if any events have been seen, or if state implies events have occurred.</dd>
</dl> 
<dl> 
<dt>$out = $ast-&gt;fork</dt> 
<dd>This is a slightly higher level interface to fork. Running it will fork your code in-place just like fork(). It will return a pid in the parent, and an Test2::Util::Guard instance in the child. An exception will be thrown if fork fails. <p>It is recommended that you use &quot;$ast-&gt;run_fork(sub { ... })&quot; instead.</p> </dd> 
<dt>$bool = $ast-&gt;pending</dt> 
<dd>True if there are child processes, threads, or subtests that depend on this one.</dd> 
<dt>$bool = $ast-&gt;ready</dt> 
<dd>This is essentially &quot;!$ast-&gt;pending&quot;.</dd> 
<dt>$ast-&gt;run(sub { ... })</dt> 
<dd>Run the provided codeblock inside the subtest. This will push the subtest hub onto the stack, run the code, then pop the hub off the stack.</dd> 
<dt>$pid = $ast-&gt;run_fork(sub { ... })</dt> 
<dd>Same as &quot;$ast-&gt;run()&quot;, except that the codeblock is run in a child process. <p>You do not need to directly call wait($pid), that will be done for you when &quot;$ast-&gt;wait&quot;, or &quot;$ast-&gt;finish&quot; are called.</p> </dd> 
<dt>my $thr = $ast-&gt;run_thread(sub { ... });</dt> 
<dd><b>** DISCOURAGED **</b> Threads cause problems. This method remains for anyone who REALLY wants it, but it is no longer supported. Tests for this functionality do not even run unless the AUTHOR_TESTING or T2_DO_THREAD_TESTS env vars are enabled. <p>Same as &quot;$ast-&gt;run()&quot;, except that the codeblock is run in a child thread.</p> <p>You do not need to directly call &quot;$thr-&gt;join&quot;, that is done for you when &quot;$ast-&gt;wait&quot;, or &quot;$ast-&gt;finish&quot; are called.</p> </dd> 
<dt>$passing = $ast-&gt;start</dt> 
<dd>Push the subtest hub onto the stack. Returns the current pass/fail status of the subtest.</dd> 
<dt>$ast-&gt;stop</dt> 
<dd>Pop the subtest hub off the stack. Returns the current pass/fail status of the subtest.</dd> 
<dt>$ast-&gt;wait</dt> 
<dd>Wait on all threads/processes that were started using &quot;$ast-&gt;fork&quot;, &quot;$ast-&gt;run_fork&quot;, or &quot;$ast-&gt;run_thread&quot;.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-AsyncSubtest can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
