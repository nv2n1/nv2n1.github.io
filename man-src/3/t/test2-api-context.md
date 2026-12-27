---
title: "Test2::API::Context(3)"
name: "test2-api-context"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-api-context/"
description: "Test2::API::Context – Object to represent a testing context."
---

<p>Test2::API::Context – Object to represent a testing context.</p> <h2>DESCRIPTION</h2>
<p>The context object is the primary interface for authors of testing tools written with Test2. The context object represents the context in which a test takes place (File and Line Number), and provides a quick way to generate events from that context. The context object also takes care of sending events to the correct Test2::Hub instance.</p> <h2>SYNOPSIS</h2>
<p>In general you will not be creating contexts directly. To obtain a context you should always use context() which is exported by the Test2::API module.</p><pre><code>    use Test2::API qw/context/;
    sub my_ok {
        my ($bool, $name) = @_;
        my $ctx = context();
        if ($bool) {
            $ctx-&gt;pass($name);
        }
        else {
            $ctx-&gt;fail($name);
        }
        $ctx-&gt;release; # You MUST do this!
        return $bool;
    }</code></pre><p>Context objects make it easy to wrap other tools that also use context. Once you grab a context, any tool you call before releasing your context will inherit it:</p><pre><code>    sub wrapper {
        my ($bool, $name) = @_;
        my $ctx = context();
        $ctx-&gt;diag("wrapping my_ok");
        my $out = my_ok($bool, $name);
        $ctx-&gt;release; # You MUST do this!
        return $out;
    }</code></pre><h2>CRITICAL DETAILS</h2>
<dl> 
<dt>you MUST always use the <b>context()</b> sub from Test2::API</dt> 
<dd>Creating your own context via &quot;Test2::API::Context-&gt;new()&quot; will almost never produce a desirable result. Use context() which is exported by Test2::API. <p>There are a handful of cases where a tool author may want to create a new context by hand, which is why the &quot;new&quot; method exists. Unless you really know what you are doing you should avoid this.</p> </dd> 
<dt>You MUST always release the context when done with it</dt> 
<dd>Releasing the context tells the system you are done with it. This gives it a chance to run any necessary callbacks or cleanup tasks. If you forget to release the context it will try to detect the problem and warn you about it.</dd> 
<dt>You MUST NOT pass context objects around</dt> 
<dd>When you obtain a context object it is made specifically for your tool and any tools nested within. If you pass a context around you run the risk of polluting other tools with incorrect context information. <p>If you are certain that you want a different tool to use the same context you may pass it a snapshot. &quot;$ctx-&gt;snapshot&quot; will give you a shallow clone of the context that is safe to pass around or store.</p> </dd> 
<dt>You MUST NOT store or cache a context for later</dt> 
<dd>As long as a context exists for a given hub, all tools that try to get a context will get the existing instance. If you try to store the context you will pollute other tools with incorrect context information. <p>If you are certain that you want to save the context for later, you can use a snapshot. &quot;$ctx-&gt;snapshot&quot; will give you a shallow clone of the context that is safe to pass around or store.</p> <p>context() has some mechanisms to protect you if you do cause a context to persist beyond the scope in which it was obtained. In practice you should not rely on these protections, and they are fairly noisy with warnings.</p> </dd> 
<dt>You SHOULD obtain your context as soon as possible in a given tool</dt> 
<dd>You never know what tools you call from within your own tool will need a context. Obtaining the context early ensures that nested tools can find the context you want them to find.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>$ctx-&gt;done_testing;</dt> 
<dd>Note that testing is finished. If no plan has been set this will generate a Plan event.</dd> 
<dt>$clone = $ctx-&gt;<b>snapshot()</b></dt> 
<dd>This will return a shallow clone of the context. The shallow clone is safe to store for later.</dd> 
<dt>$ctx-&gt;<b>release()</b></dt> 
<dd>This will release the context. This runs cleanup tasks, and several important hooks. It will also restore $!, $?, and $@ to what they were when the context was created. <p><b>Note:</b> If a context is acquired more than once an internal refcount is kept. release() decrements the ref count, none of the other actions of release() will occur unless the refcount hits 0. This means only the last call to release() will reset $?, $!, $@, and run the cleanup tasks.</p> </dd> 
<dt>$ctx-&gt;throw($message)</dt> 
<dd>This will throw an exception reporting to the file and line number of the context. This will also release the context for you.</dd> 
<dt>$ctx-&gt;alert($message)</dt> 
<dd>This will issue a warning from the file and line number of the context.</dd> 
<dt>$stack = $ctx-&gt;<b>stack()</b></dt> 
<dd>This will return the Test2::API::Stack instance the context used to find the current hub.</dd> 
<dt>$hub = $ctx-&gt;<b>hub()</b></dt> 
<dd>This will return the Test2::Hub instance the context recognizes as the current one to which all events should be sent.</dd> 
<dt>$dbg = $ctx-&gt;<b>trace()</b></dt> 
<dd>This will return the Test2::EventFacet::Trace instance used by the context.</dd> 
<dt>$ctx-&gt;do_in_context(\&amp;code, @args);</dt> 
<dd>Sometimes you have a context that is not current, and you want things to use it as the current one. In these cases you can call &quot;$ctx-&gt;do_in_context(sub { ... })&quot;. The codeblock will be run, and anything inside of it that looks for a context will find the one on which the method was called. <p>This <b>DOES NOT</b> affect context on other hubs, only the hub used by the context will be affected.</p>  <pre>    my $ctx = ...;
    $ctx-&gt;do_in_context(sub {
        my $ctx = context(); # returns the $ctx the sub is called on
    });
    </pre> <p><b>Note:</b> The context will actually be cloned, the clone will be used instead of the original. This allows the thread id, process id, and error variables to be correct without modifying the original context.</p> </dd> 
<dt>$ctx-&gt;<b>restore_error_vars()</b></dt> 
<dd>This will set $!, $?, and $@ to what they were when the context was created. There is no localization or anything done here, calling this method will actually set these vars.</dd> 
<dt>$! = $ctx-&gt;<b>errno()</b></dt> 
<dd>The (numeric) value of $! when the context was created.</dd> 
<dt>$? = $ctx-&gt;<b>child_error()</b></dt> 
<dd>The value of $? when the context was created.</dd> 
<dt>$@ = $ctx-&gt;<b>eval_error()</b></dt> 
<dd>The value of $@ when the context was created.</dd>
</dl> <h3>EVENT PRODUCTION METHODS</h3>
<p><b>Which one do I use?</b></p>
<p>The &quot;pass*&quot; and &quot;fail*&quot; are optimal if they meet your situation, using one of them will always be the most optimal. That said they are optimal by eliminating many features.</p>
<p>Method such as &quot;ok&quot;, and &quot;note&quot; are shortcuts for generating common 1-task events based on the old API, however they are forward compatible, and easy to use. If these meet your needs then go ahead and use them, but please check back often for alternatives that may be added.</p>
<p>If you want to generate new style events, events that do many things at once, then you want the &quot;*ev2*&quot; methods. These let you directly specify which facets you wish to use.</p>
<dl> 
<dt>$event = $ctx-&gt;<b>pass()</b></dt> 
 
<dt>$event = $ctx-&gt;pass($name)</dt> 
<dd>This will send and return an Test2::Event::Pass event. You may optionally provide a $name for the assertion. <p>The Test2::Event::Pass is a specially crafted and optimized event, using this will help the performance of passing tests.</p> </dd> 
<dt>$true = $ctx-&gt;<b>pass_and_release()</b></dt> 
 
<dt>$true = $ctx-&gt;pass_and_release($name)</dt> 
<dd>This is a combination of pass() and release(). You can use this if you do not plan to do anything with the context after sending the event. This helps write more clear and compact code.  <pre>    sub shorthand {
        my ($bool, $name) = @_;
        my $ctx = context();
        return $ctx-&gt;pass_and_release($name) if $bool;
        ... Handle a failure ...
    }
    sub longform {
        my ($bool, $name) = @_;
        my $ctx = context();
        if ($bool) {
            $ctx-&gt;pass($name);
            $ctx-&gt;release;
            return 1;
        }
        ... Handle a failure ...
    }
    </pre> </dd> 
<dt>my $event = $ctx-&gt;<b>fail()</b></dt> 
 
<dt>my $event = $ctx-&gt;fail($name)</dt> 
 
<dt>my $event = $ctx-&gt;fail($name, @diagnostics)</dt> 
<dd>This lets you send an Test2::Event::Fail event. You may optionally provide a $name and @diagnostics messages. <p>Diagnostics messages can be simple strings, data structures, or instances of Test2::EventFacet::Info::Table (which are converted inline into the Test2::EventFacet::Info structure).</p> </dd> 
<dt>my $false = $ctx-&gt;<b>fail_and_release()</b></dt> 
 
<dt>my $false = $ctx-&gt;fail_and_release($name)</dt> 
 
<dt>my $false = $ctx-&gt;fail_and_release($name, @diagnostics)</dt> 
<dd>This is a combination of fail() and release(). This can be used to write clearer and shorter code.  <pre>    sub shorthand {
        my ($bool, $name) = @_;
        my $ctx = context();
        return $ctx-&gt;fail_and_release($name) unless $bool;
        ... Handle a success ...
    }
    sub longform {
        my ($bool, $name) = @_;
        my $ctx = context();
        unless ($bool) {
            $ctx-&gt;pass($name);
            $ctx-&gt;release;
            return 1;
        }
        ... Handle a success ...
    }
    </pre> </dd> 
<dt>$event = $ctx-&gt;ok($bool, $name)</dt> 
 
<dt>$event = $ctx-&gt;ok($bool, $name, \@on_fail)</dt> 
<dd><b>NOTE:</b> Use of this method is discouraged in favor of pass() and fail() which produce Test2::Event::Pass and Test2::Event::Fail events. These newer event types are faster and less crufty. <p>This will create an Test2::Event::Ok object for you. If $bool is false then an Test2::Event::Diag event will be sent as well with details about the failure. If you do not want automatic diagnostics you should use the send_event() method directly.</p> <p>The third argument &quot;\@on_fail&quot;) is an optional set of diagnostics to be sent in the event of a test failure. Unlike with fail() these diagnostics must be plain strings, data structures are not supported.</p> </dd> 
<dt>$event = $ctx-&gt;note($message)</dt> 
<dd>Send an Test2::Event::Note. This event prints a message to STDOUT.</dd> 
<dt>$event = $ctx-&gt;diag($message)</dt> 
<dd>Send an Test2::Event::Diag. This event prints a message to STDERR.</dd> 
<dt>$event = $ctx-&gt;plan($max)</dt> 
 
<dt>$event = $ctx-&gt;plan(0, 'SKIP', $reason)</dt> 
<dd>This can be used to send an Test2::Event::Plan event. This event usually takes either a number of tests you expect to run. Optionally you can set the expected count to 0 and give the 'SKIP' directive with a reason to cause all tests to be skipped.</dd> 
<dt>$event = $ctx-&gt;skip($name, $reason);</dt> 
<dd>Send an Test2::Event::Skip event.</dd> 
<dt>$event = $ctx-&gt;bail($reason)</dt> 
<dd>This sends an Test2::Event::Bail event. This event will completely terminate all testing.</dd> 
<dt>$event = $ctx-&gt;send_ev2(%facets)</dt> 
<dd>This lets you build and send a V2 event directly from facets. The event is returned after it is sent. <p>This example sends a single assertion, a note (comment for stdout in Test::Builder talk) and sets the plan to 1.</p>  <pre>    my $event = $ctx-&gt;send_event(
        plan   =&gt; {count =&gt; 1},
        assert =&gt; {pass  =&gt; 1, details =&gt; &quot;A passing assert&quot;},
        info =&gt; [{tag =&gt; 'NOTE', details =&gt; &quot;This is a note&quot;}],
    );
    </pre> </dd> 
<dt>$event = $ctx-&gt;build_e2(%facets)</dt> 
<dd>This is the same as send_ev2(), except it builds and returns the event without sending it.</dd> 
<dt>$event = $ctx-&gt;send_ev2_and_release($Type, %parameters)</dt> 
<dd>This is a combination of send_ev2() and release().  <pre>    sub shorthand {
        my $ctx = context();
        return $ctx-&gt;send_ev2_and_release(assert =&gt; {pass =&gt; 1, details =&gt; 'foo'});
    }
    sub longform {
        my $ctx = context();
        my $event = $ctx-&gt;send_ev2(assert =&gt; {pass =&gt; 1, details =&gt; 'foo'});
        $ctx-&gt;release;
        return $event;
    }
    </pre> </dd> 
<dt>$event = $ctx-&gt;send_event($Type, %parameters)</dt> 
<dd><b>It is better to use send_ev2() in new code.</b> <p>This lets you build and send an event of any type. The $Type argument should be the event package name with &quot;Test2::Event::&quot; left off, or a fully qualified package name prefixed with a '+'. The event is returned after it is sent.</p>  <pre>    my $event = $ctx-&gt;send_event('Ok', ...);
    </pre> <p>or</p>  <pre>    my $event = $ctx-&gt;send_event('+Test2::Event::Ok', ...);
    </pre> </dd> 
<dt>$event = $ctx-&gt;build_event($Type, %parameters)</dt> 
<dd><b>It is better to use build_ev2() in new code.</b> <p>This is the same as send_event(), except it builds and returns the event without sending it.</p> </dd> 
<dt>$event = $ctx-&gt;send_event_and_release($Type, %parameters)</dt> 
<dd><b>It is better to use send_ev2_and_release() in new code.</b> <p>This is a combination of send_event() and release().</p>  <pre>    sub shorthand {
        my $ctx = context();
        return $ctx-&gt;send_event_and_release(Pass =&gt; { name =&gt; 'foo' });
    }
    sub longform {
        my $ctx = context();
        my $event = $ctx-&gt;send_event(Pass =&gt; { name =&gt; 'foo' });
        $ctx-&gt;release;
        return $event;
    }
    </pre> </dd>
</dl> <h2>HOOKS</h2>
<p>There are 2 types of hooks, init hooks, and release hooks. As the names suggest, these hooks are triggered when contexts are created or released.</p> <h3>INIT HOOKS</h3>
<p>These are called whenever a context is initialized. That means when a new instance is created. These hooks are <b>NOT</b> called every time something requests a context, just when a new one is created.</p>
<p><i>GLOBAL</i></p>
<p>This is how you add a global init callback. Global callbacks happen for every context for any hub or stack.</p>

<pre>    Test2::API::test2_add_callback_context_init(sub {
        my $ctx = shift;
        ...
    });
</pre>
<p><i>PER HUB</i></p>
<p>This is how you add an init callback for all contexts created for a given hub. These callbacks will not run for other hubs.</p>

<pre>    $hub-&gt;add_context_init(sub {
        my $ctx = shift;
        ...
    });
</pre>
<p><i>PER CONTEXT</i></p>
<p>This is how you specify an init hook that will only run if your call to context() generates a new context. The callback will be ignored if context() is returning an existing context.</p>

<pre>    my $ctx = context(on_init =&gt; sub {
        my $ctx = shift;
        ...
    });
</pre> <h3>RELEASE HOOKS</h3>
<p>These are called whenever a context is released. That means when the last reference to the instance is about to be destroyed. These hooks are <b>NOT</b> called every time &quot;$ctx-&gt;release&quot; is called.</p>
<p><i>GLOBAL</i></p>
<p>This is how you add a global release callback. Global callbacks happen for every context for any hub or stack.</p>

<pre>    Test2::API::test2_add_callback_context_release(sub {
        my $ctx = shift;
        ...
    });
</pre>
<p><i>PER HUB</i></p>
<p>This is how you add a release callback for all contexts created for a given hub. These callbacks will not run for other hubs.</p>

<pre>    $hub-&gt;add_context_release(sub {
        my $ctx = shift;
        ...
    });
</pre>
<p><i>PER CONTEXT</i></p>
<p>This is how you add release callbacks directly to a context. The callback will <b>ALWAYS</b> be added to the context that gets returned, it does not matter if a new one is generated, or if an existing one is returned.</p>

<pre>    my $ctx = context(on_release =&gt; sub {
        my $ctx = shift;
        ...
    });
</pre> <h2>THIRD PARTY META-DATA</h2>
<p>This object consumes Test2::Util::ExternalMeta which provides a consistent way for you to attach meta-data to instances of this class. This is useful for tools, plugins, and other extensions.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 
 
<dt>Kent Fredric &lt;kentnl@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
