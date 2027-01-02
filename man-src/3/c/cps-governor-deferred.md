---
title: "CPS::Governor::Deferred(3)"
name: "cps-governor-deferred"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cps-governor-deferred/"
description: "\"CPS::Governor::Deferred\" – iterate at some later point"
---

<p>&quot;CPS::Governor::Deferred&quot; – iterate at some later point</p> <h2>SYNOPSIS</h2>
<pre><code> use CPS qw( gkforeach );
 use CPS::Governor::Deferred;
 my $gov = CPS::Governor::Deferred-&gt;new;
 gkforeach( $gov, [ 1 .. 10 ],
    sub { 
       my ( $item, $knext ) = @_;
       print "A$item ";
       goto &amp;$knext;
    },
    sub {},
 );
 gkforeach( $gov, [ 1 .. 10 ],
    sub {
       my ( $item, $knext ) = @_;
       print "B$item ";
       goto &amp;$knext;
    },
    sub {},
 );
 $gov-&gt;flush;</code></pre><h2>DESCRIPTION</h2>
<p>This CPS::Governor allows the functions using it to delay their iteration until some later point when the containing program invokes it. This allows two main advantages:</p>
<ul> <li>CPU-intensive operations may be split apart and mixed with other IO operations</li> <li>Multiple control functions may be executed in pseudo-parallel, interleaving iterations of each giving a kind of concurrency</li>
</ul>
<p>These are achieved by having the governor store a list of code references that need to be invoked, rather than invoking them immediately. These references can then be invoked later, perhaps by using an idle watcher in an event framework.</p>
<p>Because each code reference hasn't yet been invoked by the time the &quot;again&quot; method is called, the original caller is free to store more pending references with the governor. This allows multiple control functions to be interleaved, as in the &quot;A&quot; and &quot;B&quot; example above.</p> <h2>CONSTRUCTOR</h2> <h3>$gov = CPS::Governor::Deferred-&gt;new( %args )</h3>
<p>Returns a new instance of a &quot;CPS::Governor::Deferred&quot; object. Requires no parameters but may take any of the following to adjust its default behaviour:</p>
<dl> 
<dt>defer_after =&gt; INT</dt> 
<dd>If given some positive number, $n then the first &quot;$n-1&quot; invocations of the &quot;again&quot; method will in fact be executed immediately. Thereafter they will be enqueued in the normal mechanism. This gives the effect that longrunning loops will be executed in batches of $n. <p>If not supplied then every invocation of &quot;again&quot; will use the queueing mechanism.</p> </dd>
</dl> <h2>METHODS</h2> <h3>$pending = $gov-&gt;is_pending</h3>
<p>Returns true if at least one code reference has been stored that hasn't yet been invoked.</p> <h3>$gov-&gt;prod</h3>
<p>Invokes all of the currently-stored code references, in the order they were stored. If any new references are stored by these, they will not yet be invoked, but will be available for the next time this method is called.</p> <h3>$gov-&gt;flush</h3>
<p>Repeatedly calls &quot;prod&quot; until no more code references are pending.</p> <h2>SUBCLASS METHODS</h2>
<p>The following methods are used internally to implement the functionality, which may be useful to implementors of subclasses.</p> <h3>$gov-&gt;later( $code, @args )</h3>
<p>Used to enqueue the $code ref to be invoked later with the given @args, once it is determined this should be deferred (rather than being invoked immediately in the case of the first few invocations when &quot;defer_after&quot; is set).</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
