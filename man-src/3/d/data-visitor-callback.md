---
title: "Data::Visitor::Callback(3)"
name: "data-visitor-callback"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-visitor-callback/"
description: "Data::Visitor::Callback – A Data::Visitor with callbacks."
---

<p>Data::Visitor::Callback – A Data::Visitor with callbacks.</p> <h2>VERSION</h2>
<p>version 0.32</p> <h2>SYNOPSIS</h2>
<pre><code>        use Data::Visitor::Callback;
        my $v = Data::Visitor::Callback-&gt;new(
                # you can provide callbacks
                # $_ will contain the visited value
                value =&gt; sub { ... },
                array =&gt; sub { ... },
                # you can also delegate to method names
                # this specific example will force traversal on objects, by using the
                # 'visit_ref' callback which normally traverse unblessed references
                object =&gt; "visit_ref",
                # you can also use class names as callbacks
                # the callback will be invoked on all objects which inherit that class
                'Some::Class' =&gt; sub {
                        my ( $v, $obj ) = @_; # $v is the visitor
                        ...
                },
        );
        $v-&gt;visit( $some_perl_value );</code></pre><h2>DESCRIPTION</h2>
<p>This is a Data::Visitor subclass that lets you invoke callbacks instead of needing to subclass yourself.</p> <h2>METHODS</h2>
<dl> 
<dt>new %opts, %callbacks</dt> 
<dd>Construct a new visitor. <p>The options supported are:</p> </dd>
</dl> <dl> 
<dt>ignore_return_values</dt> 
<dd>When this is true (off by default) the return values from the callbacks are ignored, thus disabling the fmapping behavior as documented in Data::Visitor. <p>This is useful when you want to modify $_ directly</p> </dd> 
<dt>tied_as_objects</dt> 
<dd>Whether or not to visit the &quot;tied&quot; in perlfunc of a tied structure instead of pretending the structure is just a normal one. <p>See &quot;visit_tied&quot; in Data::Visitor.</p> </dd>
</dl>  <h2>CALLBACKS</h2>
<p>Use these keys for the corresponding callbacks.</p>
<p>The callback is in the form:</p>

<pre>        sub {
                my ( $visitor, $data ) = @_;
                # or you can use $_, it's aliased
                return $data; # or modified data
        }
</pre>
<p>Within the callback $_ is aliased to the data, and this is also passed in the parameter list.</p>
<p>Any method can also be used as a callback:</p>

<pre>        object =&gt; &quot;visit_ref&quot;, # visit objects anyway
</pre>
<dl> 
<dt>visit</dt> 
<dd>Called for all values</dd> 
<dt>value</dt> 
<dd>Called for non objects, non container (hash, array, glob or scalar ref) values.</dd> 
<dt>ref_value</dt> 
<dd>Called after &quot;value&quot;, for references to regexes, globs and code.</dd> 
<dt>plain_value</dt> 
<dd>Called after &quot;value&quot; for non references.</dd> 
<dt>object</dt> 
<dd>Called for blessed objects. <p>Since &quot;visit_object&quot; in Data::Visitor will not recurse downwards unless you delegate to &quot;visit_ref&quot;, you can specify &quot;visit_ref&quot; as the callback for &quot;object&quot; in order to enter objects.</p> <p>It is recommended that you specify the classes (or base classes) you want though, instead of just visiting any object forcefully.</p> </dd> 
<dt>Some::Class</dt> 
<dd>You can use any class name as a callback. This is called only after the &quot;object&quot; callback. <p>If the object &quot;isa&quot; the class then the callback will fire.</p> <p>These callbacks are called from least derived to most derived by comparing the classes' &quot;isa&quot; at construction time.</p> </dd> 
<dt>object_no_class</dt> 
<dd>Called for every object that did not have a class callback.</dd> 
<dt>object_final</dt> 
<dd>The last callback called for objects, useful if you want to post process the output of any class callbacks.</dd> 
<dt>array</dt> 
<dd>Called for array references.</dd> 
<dt>hash</dt> 
<dd>Called for hash references.</dd> 
<dt>glob</dt> 
<dd>Called for glob references.</dd> 
<dt>scalar</dt> 
<dd>Called for scalar references.</dd> 
<dt>tied</dt> 
<dd>Called on the return value of &quot;tied&quot; for all tied containers. Also passes in the variable as the second argument.</dd> 
<dt>seen</dt> 
<dd>Called for a reference value encountered a second time. <p>Passes in the result mapping as the second argument.</p> </dd>
</dl> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Data-Visitor&gt; (or bug-Data-Visitor@rt.cpan.org &lt;mailto:bug-Data-Visitor@rt.cpan.org&gt;).</p> <h2>AUTHORS</h2>
<ul> <li>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</li> <li>Marcel Grünauer &lt;marcel@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2023 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
