---
title: "AnyEvent::XSPromises(3)"
name: "anyevent-xspromises"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-xspromises/"
description: "AnyEvent::XSPromises – Another Promises library, this time implemented in XS for performance"
---

<p>AnyEvent::XSPromises – Another Promises library, this time implemented in XS for performance</p> <h2>SYNOPSIS</h2>
<pre><code>    use AnyEvent::XSPromises qw/deferred/;
    use AnyEvent::YACurl;
    sub do_request {
        my $request_args= @_;
        my $deferred= deferred;
        AnyEvent::YACurl-&gt;new({})-&gt;request(
            sub {
                my ($response, $error)= @_;
                if ($error) { $deferred-&gt;reject($error); return; }
                $deferred-&gt;resolve($response);
            },
            $request_args
        );
        return $deferred-&gt;promise;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This library provides a Promises interface, written in XS for performance, conforming to the Promises/A+ specification.</p>
<p>Performance may not immediately seem important, but when promises are used as the building block for sending thousands of database queries per second from a single Perl process, those extra microseconds suddenly start to matter.</p> <h2>API</h2> <h3>AnyEvent::XSPromises</h3>
<dl> 
<dt><b>deferred()</b></dt> 
<dd>&quot;deferred&quot; is the main entry point for using promises. This function will return a Deferred Object that must be resolved or rejected after some event completes.  <pre>    sub get_perl {
        my $d= deferred;
        http_get(&quot;https://perl.org&quot;, sub {
            $d-&gt;resolve(@_);
        });
        return $d-&gt;promise;
    }
    </pre> </dd> 
<dt>collect(...)</dt> 
<dd>&quot;collect&quot; makes a promise out of a collection of other promises (thenables). If all inputs get resolved, the promise will be resolved with the outputs of each. If any input gets rejected, the promise will be rejected with its reason. <p>Because of how context (array vs scalar) works in Perl, all outputs are wrapped in an arrayref.</p>  <pre>    collect(
        resolved(1),
        resolved(2)
    )-&gt;then(sub {
        # @_ is now ( [1], [2] )
    })
    </pre> </dd> 
<dt>resolved(...)</dt> 
<dd>Shortcut for creating a promise that has been resolved with the given inputs  <pre>    resolved(5)-&gt;then(sub {
        my $five= shift;
    })
    </pre> </dd> 
<dt>rejected(...)</dt> 
<dd>Shortcut for creating a promise that has been rejected with the given inputs. See &quot;resolved&quot;</dd>
</dl> <h3>Deferred objects</h3>
<dl> 
<dt>$d-&gt;<b>promise()</b></dt> 
<dd>Gets a thenable promise associated to the Deferred object.  <pre>    my $d= deferred;
    ...
    return $d-&gt;promise;
    </pre> </dd> 
<dt>$d-&gt;resolve(...)</dt> 
<dd>Resolves the deferred object (assigns a value). All associated promises will have their callback invoked in the next event loop iteration.</dd> 
<dt>$d-&gt;reject(...)</dt> 
<dd>Rejects the deferred object (assigns a reason for why it failed). All associated promises will have their callback invoked in the next event loop iteration.</dd> 
<dt>$d-&gt;<b>is_in_progress()</b></dt> 
<dd>Returns true iff the &quot;reject&quot; or &quot;resolve&quot; method has not been called yet. Useful for racing multiple code paths to resolve/reject a single deferred object, like one would do to build a timeout.  <pre>    sub get_with_timeout {
        my $d= deferred;
        my $timer; $timer= AE::timer 1, 0, sub {
            undef $timer;
            $d-&gt;reject(&quot;Timed out&quot;) if $d-&gt;is_in_progress;
        };
        http_get(&quot;https://perl.org&quot;, sub {
            my $result= shift
            $d-&gt;resolve($result) if $d-&gt;is_in_progress;
        });
    </pre> <p>This method is intentionally not available on promise objects.</p> </dd>
</dl> <h3>Promise objects</h3>
<dl> 
<dt>$p-&gt;then($on_resolve, $on_reject)</dt> 
<dd>Registers the given &quot;on_resolve&quot; and/or &quot;on_reject&quot; callback on the promise, and returns a new promise.</dd> 
<dt>$p-&gt;catch($on_reject)</dt> 
<dd>Similar to &quot;then&quot;, but only takes &quot;on_reject&quot;.</dd> 
<dt>$p-&gt;finally($on_finally)</dt> 
<dd>Register a callback on the promise that will be invoked once it completes. The callback is quietly executed but cannot change the output or status of the promise. Returns a promise that will be resolved/rejected based on the original promise.</dd>
</dl> <h2>COMPARISON TO OTHER PROMISES LIBRARIES</h2>
<dl> 
<dt>Promises</dt> 
<dd>Promises is a pure-Perl Promises implementation that allows selecting one of multiple event loop backends. However, this backend is defined globally and the documentation suggests that it would be best if only the application developer picks a backend. This means that libraries cannot know up front which event loop backend they have to use, and they need to support all event loops or the library would break if a different event loop is chosen. This has lead library authors to mandate that the selected backend is AnyEvent, defying the purpose of backend selection other than for usage in scripts that do not need compatibility with other code such as libraries from CPAN. <p>The library also trades performance and resilience for a few features that are not needed to implement the Promises/A+ specification.</p> <p>Promises from this library are compatible with ours if the backend is set to &quot;AE&quot; or &quot;AnyEvent&quot;.</p> </dd> 
<dt>AnyEvent::Promises</dt> 
<dd>AnyEvent::Promises is another pure-Perl Promises implementation. It is a lot simpler than Promises, but comes with performance implications, and has not been very hardened against developer error. Since it is also based on AnyEvent, and comes with an identical &quot;then($on_resolve, $on_reject)&quot; API, its promises are fully compatible with ours and can be freely passed around between the two libraries if necessary.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tom van der Woerdt &lt;tvdw@cpan.org&gt;</p>
