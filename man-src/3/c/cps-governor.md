---
title: "CPS::Governor(3)"
name: "cps-governor"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cps-governor/"
description: "\"CPS::Governor\" – control the iteration of the \"CPS\" functions"
---

<p>&quot;CPS::Governor&quot; – control the iteration of the &quot;CPS&quot; functions</p> <h2>DESCRIPTION</h2>
<p>Objects based on this abstract class are used by the &quot;gk*&quot; variants of the CPS functions, to control their behavior. These objects are expected to provide a method, &quot;again&quot;, which the functions will use to re-invoke iterations of loops, and so on. By providing a different implementation of this method, governor objects can provide such behaviours as rate-limiting, asynchronisation or parallelism, and integration with event-based IO frameworks.</p> <h2>CONSTRUCTOR</h2> <h3>$gov = CPS::Governor-&gt;new</h3>
<p>Must be called on a subclass which implements the &quot;again&quot; method. Returns a new instance of a governor object in that class.</p> <h2>SUBCLASS METHODS</h2>
<p>Because this is an abstract class, instances of it can only be constructed on a subclass which implements the following methods:</p> <h3>$gov-&gt;again( $code, @args )</h3>
<p>Execute the function given in the &quot;CODE&quot; reference $code, passing in the arguments @args. If this is going to be executed immediately, it should be invoked using a tail-call directly by the &quot;again&quot; method, so that the stack does not grow arbitrarily. This can be achieved by, for example:</p>

<pre> @_ = @args;
 goto &amp;$code;
</pre>
<p>Alternatively, the Sub::Call::Tail may be used to apply syntactic sugar, allowing you to write instead:</p>

<pre> use Sub::Call::Tail;
 ...
 tail $code-&gt;( @args );
</pre> <h2>EXAMPLES</h2> <h3>A Governor With A Time Delay</h3>
<p>Consider the following subclass, which implements a &quot;CPS::Governor&quot; subclass that calls &quot;sleep()&quot; between every invocation.</p>

<pre> package Governor::Sleep
 use base qw( CPS::Governor );
 sub new
 {
    my $class = shift;
    my ( $delay ) = @_;
    my $self = $class-&gt;SUPER::new;
    $self-&gt;{delay} = $delay;
    return $self;
 }
 sub again
 {
    my $self = shift;
    my $code = shift;
    sleep $self-&gt;{delay};
    # @args are still in @_
    goto &amp;$code;
 }
</pre> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>Sub::Call::Tail - Tail calls for subroutines and methods</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
