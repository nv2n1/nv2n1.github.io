---
title: "Promise::XS(3)"
name: "promise-xs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-promise-xs/"
description: "Promise::XS – Fast promises in Perl"
---

<p>Promise::XS – Fast promises in Perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use Promise::XS ();
    my $deferred = Promise::XS::deferred();
    # Do one of these once you have the result of your operation:
    $deferred-&gt;resolve( 'foo', 'bar' );
    $deferred-&gt;reject( 'oh', 'no!' );
    # Give this to your caller:
    my $promise = $deferred-&gt;promise();</code></pre><p>The following aggregator functions are exposed:</p><pre><code>    # Resolves with a list of arrayrefs, one per promise.
    # Rejects with the results from the first rejected promise.
    # Non-promises will be passed through as resolve values.
    my $all_p = Promise::XS::all( $promise1, $promise2, 'abc' .. );
    # Resolves/rejects with the results from the first
    # resolved or rejected promise.
    my $race_p = Promise::XS::race( $promise3, $promise4, .. );</code></pre><p>For compatibility with preexisting libraries, all() may also be called as collect().</p><p>The following also exist:</p><pre><code>    my $pre_resolved_promise = Promise::XS::resolved('already', 'done');
    my $pre_rejected_promise = Promise::XS::rejected('it’s', 'bad');</code></pre><p>All of "Promise::XS"’s static functions may be exported at load time, e.g., "use Promise::XS qw(deferred)".</p><h2>DESCRIPTION</h2>
<p>This module exposes a Promise interface with its major parts implemented in XS for speed. It is a fork and refactor of AnyEvent::XSPromises. That module’s interface, a “bare-bones” subset of that from Promises, is retained.</p> <h2>STATUS</h2>
<p>This module is stable, well-tested, and suitable for production use.</p> <h2>DIFFERENCES FROM ECMASCRIPT PROMISES</h2>
<p>This library is built for compatibility with pre-existing Perl promise libraries. It thus exhibits some salient differences from how ECMAScript promises work:</p>
<ul> <li>Neither the resolve() method of deferred objects nor the resolved() convenience function define behavior when given a promise object.</li> <li>The all() and race() functions accept a list of promises, not a “scalar-array-thing” (ECMAScript “arrays” being what in Perl we call “array references”). So whereas in ECMAScript you do:  <pre>    Promise.all( [ promise1, promise2 ] );
    </pre> <p>… in this library it’s:</p>  <pre>    Promise::XS::all( $promise1, $promise2 );
    </pre> </li> <li>Promise resolutions and rejections may contain multiple values. (But see &quot;AVOID MULTIPLES&quot; below.)</li>
</ul>
<p>See Promise::ES6 for an interface that imitates ECMAScript promises more closely.</p> <h2>AVOID MULTIPLES</h2>
<p>For compatibility with preexisting Perl promise libraries, Promise::XS allows a promise to resolve or reject with multiple values. This behavior, while eminently “perlish”, allows for some weird cases where the relevant standards don’t apply: for example, what happens if multiple promises are returned from a promise callback? Or even just a single promise plus extra returns?</p>
<p>Promise::XS tries to help you catch such cases by throwing a warning if multiple return values from a callback contain a promise as the first member. For best results, though—and consistency with promise implementations outside Perl—resolve/reject all promises with <i>single</i> values.</p> <h2>DIFFERENCES FROM Promises ET AL.</h2> <h3>Empty or uninitialized rejection values</h3>
<p>Perl helpfully warns (under the &quot;warnings&quot; pragma, anyhow) when you die(undef) since an uninitialized value isn’t useful as an error report and likely indicates a problem in the error-handling logic.</p>
<p>Promise rejections fulfill the same role in asynchronous code that exceptions do in synchronous code. Thus, Promise::XS mimics Perl’s behavior: if a rejection value list lacks a defined value, a warning is thrown. This can happen if the value list is either empty or contains exclusively uninitialized values.</p> <h3>finally()</h3>
<p>This module implements ECMAScript’s finally() interface, which differs from that in some other Perl promise implementations.</p>
<p>Given the following …</p>

<pre>    my $new = $p-&gt;finally( $callback );
</pre>
<ul> <li>$callback receives <i>no</i> arguments.</li> <li>If $callback returns anything but a single, rejected promise, $new has the same status as $p.</li> <li>If $callback throws, or if it returns a single, rejected promise, $new is rejected with the relevant value(s).</li>
</ul> <h2>ASYNC/AWAIT SUPPORT</h2>
<p>This module is Promise::AsyncAwait-compatible. Once you load that module you can do nifty stuff like:</p>

<pre>    use Promise::AsyncAwait;
    async sub do_stuff {
        return 1 + await fetch_number_p();
    }
    my $one_plus_number = await do_stuff();
</pre>
<p>… which roughly equates to:</p>

<pre>    sub do_stuff {
        return fetch_number_p()-&gt;then( sub { 1 + $foo } );
    }
    do_stuff-&gt;then( sub {
        $one_plus_number = shift;
    } );
</pre>
<p><b>NOTE:</b> As of this writing, DEBUGGING-enabled perls trigger assertion failures in Future::AsyncAwait (which underlies Promise::AsyncAwait). If you’re not sure what that means, you probably don’t need to worry. :)</p> <h2>EVENT LOOPS</h2>
<p>By default this library uses no event loop. This is a generally usable configuration; however, it’ll be a bit different from how promises usually work in evented contexts (e.g., JavaScript) because callbacks will execute immediately rather than at the end of the event loop as the Promises/A+ specification requires. Following this pattern facilitates use of recursive promises without exceeding call stack limits.</p>
<p>To achieve full Promises/A+ compliance it’s necessary to integrate with an event loop interface. This library supports three such interfaces:</p>
<ul> <li>AnyEvent:  <pre>    Promise::XS::use_event('AnyEvent');
    </pre> </li> <li>IO::Async - note the need for an IO::Async::Loop instance as argument:  <pre>    Promise::XS::use_event('IO::Async', $loop_object);
    </pre> </li> <li>Mojo::IOLoop:  <pre>    Promise::XS::use_event('Mojo::IOLoop');
    </pre> </li>
</ul>
<p>Note that all three of the above are event loop <b>interfaces</b>. They aren’t event loops themselves, but abstractions over various event loops. See each one’s documentation for details about supported event loops.</p> <h2>MEMORY LEAK DETECTION</h2>
<p>Any promise created while $Promise::XS::DETECT_MEMORY_LEAKS is truthy will throw a warning if it survives until global destruction.</p> <h2>SUBCLASSING</h2>
<p>You can re-bless a Promise::XS::Promise instance into a different class, and then(), catch(), and finally() will assign their newly-created promise into that other class. (It follows that the other class must subclass Promise::XS::Promise.) This can be useful, e.g., for implementing mid-flight controls like cancellation.</p> <h2>TODO</h2>
<dl> 
<dt>•</dt> 
<dd>race() should ideally be implemented in XS.</dd>
</dl> <h2>KNOWN ISSUES</h2>
<ul> <li>Interpreter-based threads may or may not work.</li> <li>This module interacts badly with Perl’s <b>fork()</b> implementation on Windows. There may be a workaround possible, but none is implemented for now.</li>
</ul> <h2>SEE ALSO</h2>
<p>Besides AnyEvent::XSPromises and Promises, you may like Promise::ES6, which mimics ECMAScript’s “Promise” class &lt;https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise&gt; as much as possible. It can even (experimentally) use this module as a backend, which helps but is still significantly slower than using this module directly.</p>
