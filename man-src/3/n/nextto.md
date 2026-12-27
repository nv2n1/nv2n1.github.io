---
title: "nextto(3)"
name: "nextto"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nextto/"
description: "next, nextto – invoke superclass method implementations"
---

<p>next, nextto – invoke superclass method implementations</p> <h2>SYNOPSIS</h2>
<pre><code>package require TclOO
next ?arg ...?
nextto class ?arg ...?
</code></pre><h2>DESCRIPTION</h2>
<p>The <b>next</b> command is used to call implementations of a method by a class, superclass or mixin that are overridden by the current method. It can only be used from within a method. It is also used within filters to indicate the point where a filter calls the actual implementation (the filter may decide to not go along the chain, and may process the results of going along the chain of methods as it chooses). The result of the <b>next</b> command is the result of the next method in the method chain; if there are no further methods in the method chain, the result of <b>next</b> will be an error. The arguments, <i>arg</i>, to <b>next</b> are the arguments to pass to the next method in the chain.</p>
<p>The <b>nextto</b> command is the same as the <b>next</b> command, except that it takes an additional <i>class</i> argument that identifies a class whose implementation of the current method chain (see <b>info object</b> <b>call</b>) should be used; the method implementation selected will be the one provided by the given class, and it must refer to an existing non-filter invocation that lies further along the chain than the current implementation.</p> <h2>THE METHOD CHAIN</h2>
<p>When a method of an object is invoked, things happen in several stages:</p>
<dl> 
<dt>[1]</dt> 
<dd>The structure of the object, its class, superclasses, filters, and mixins, are examined to build a <i>method chain</i>, which contains a list of method implementations to invoke.</dd> 
<dt>[2]</dt> 
<dd>The first method implementation on the chain is invoked.</dd> 
<dt>[3]</dt> 
<dd>If that method implementation invokes the <b>next</b> command, the next method implementation is invoked (with its arguments being those that were passed to <b>next</b>).</dd> 
<dt>[4]</dt> 
<dd>The result from the overall method call is the result from the outermost method implementation; inner method implementations return their results through <b>next</b>.</dd> 
<dt>[5]</dt> 
<dd>The method chain is cached for future use.</dd>
</dl> <h3>METHOD SEARCH ORDER</h3>
<p>When constructing the method chain, method implementations are searched for in the following order:</p>
<dl> 
<dt>[1]</dt> 
<dd>In the classes mixed into the object, in class traversal order. The list of mixins is checked in natural order.</dd> 
<dt>[2]</dt> 
<dd>In the classes mixed into the classes of the object, with sources of mixing in being searched in class traversal order. Within each class, the list of mixins is processed in natural order.</dd> 
<dt>[3]</dt> 
<dd>In the object itself.</dd> 
<dt>[4]</dt> 
<dd>In the object's class.</dd> 
<dt>[5]</dt> 
<dd>In the superclasses of the class, following each superclass in a depth-first fashion in the natural order of the superclass list.</dd>
</dl>
<p>Any particular method implementation always comes as <i>late</i> in the resulting list of implementations as possible; this means that if some class, A, is both mixed into a class, B, and is also a superclass of B, the instances of B will always treat A as a superclass from the perspective of inheritance. This is true even when the multiple inheritance is processed indirectly.</p> <h3>FILTERS</h3>
<p>When an object has a list of filter names set upon it, or is an instance of a class (or has mixed in a class) that has a list of filter names set upon it, before every invocation of any method the filters are processed. Filter implementations are found in class traversal order, as are the lists of filter names (each of which is traversed in natural list order). Explicitly invoking a method used as a filter will cause that method to be invoked twice, once as a filter and once as a normal method.</p>
<p>Each filter should decide for itself whether to permit the execution to go forward to the proper implementation of the method (which it does by invoking the <b>next</b> command as filters are inserted into the front of the method call chain) and is responsible for returning the result of <b>next</b>.</p>
<p>Filters are invoked when processing an invocation of the <b>unknown</b> method because of a failure to locate a method implementation, but <i>not</i> when invoking either constructors or destructors. (Note however that the <b>destroy</b> method is a conventional method, and filters are invoked as normal when it is called.)</p> <h2>EXAMPLES</h2>
<p>This example demonstrates how to use the <b>next</b> command to call the (super)class's implementation of a method. The script:</p>
 <pre>oo::class create theSuperclass {
    method example {args} {
        puts &quot;in the superclass, args = $args&quot;
    }
}
oo::class create theSubclass {
    superclass theSuperclass
    method example {args} {
        puts &quot;before chaining from subclass, args = $args&quot;
        <b>next</b> a {*}$args b
        <b>next</b> pureSynthesis
        puts &quot;after chaining from subclass&quot;
    }
}
theSubclass create obj
oo::objdefine obj method example args {
    puts &quot;per-object method, args = $args&quot;
    <b>next</b> x {*}$args y
    <b>next</b>
}
obj example 1 2 3</pre> <p>prints the following:</p>
 <pre>per-object method, args = 1 2 3
before chaining from subclass, args = x 1 2 3 y
in the superclass, args = a x 1 2 3 y b
in the superclass, args = pureSynthesis
after chaining from subclass
before chaining from subclass, args =
in the superclass, args = a b
in the superclass, args = pureSynthesis
after chaining from subclass</pre> <p>This example demonstrates how to build a simple cache class that applies memoization to all the method calls of the objects it is mixed into, and shows how it can make a difference to computation times:</p>
 <pre>oo::class create cache {
    filter Memoize
    method Memoize args {
        <i># Do not filter the core method implementations</i>
        if {[lindex [self target] 0] eq &quot;::oo::object&quot;} {
            return [<b>next</b> {*}$args]
        }
        <i># Check if the value is already in the cache</i>
        my variable ValueCache
        set key [self target],$args
        if {[info exist ValueCache($key)]} {
            return $ValueCache($key)
        }
        <i># Compute value, insert into cache, and return it</i>
        return [set ValueCache($key) [<b>next</b> {*}$args]]
    }
    method flushCache {} {
        my variable ValueCache
        unset ValueCache
        <i># Skip the caching</i>
        return -level 2 &quot;&quot;
    }
}
oo::object create demo
oo::objdefine demo {
    mixin cache
    method compute {a b c} {
        after 3000 <i>;# Simulate deep thought</i>
        return [expr {$a + $b * $c}]
    }
    method compute2 {a b c} {
        after 3000 <i>;# Simulate deep thought</i>
        return [expr {$a * $b + $c}]
    }
}
puts [demo compute  1 2 3]      <i>→ prints &quot;7&quot; after delay</i>
puts [demo compute2 4 5 6]      <i>→ prints &quot;26&quot; after delay</i>
puts [demo compute  1 2 3]      <i>→ prints &quot;7&quot; instantly</i>
puts [demo compute2 4 5 6]      <i>→ prints &quot;26&quot; instantly</i>
puts [demo compute  4 5 6]      <i>→ prints &quot;34&quot; after delay</i>
puts [demo compute  4 5 6]      <i>→ prints &quot;34&quot; instantly</i>
puts [demo compute  1 2 3]      <i>→ prints &quot;7&quot; instantly</i>
demo flushCache
puts [demo compute  1 2 3]      <i>→ prints &quot;7&quot; after delay</i></pre> <h2>SEE ALSO</h2>
<p>oo::class(3tcl), oo::define(3tcl), oo::object(3tcl), self(3tcl)</p> <h2>KEYWORDS</h2>
<p>call, method, method chain</p>
