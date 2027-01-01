---
title: "Dispatch::Class(3)"
name: "dispatch-class"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dispatch-class/"
description: "Dispatch::Class – dispatch on the type (class) of an argument"
---

<p>Dispatch::Class – dispatch on the type (class) of an argument</p> <h2>SYNOPSIS</h2>
<pre><code>    use Dispatch::Class qw(
        class_case
        dispatch
    );
    # analyze the class of an object
    my $analyze = class_case(
        'Some::Class'  =&gt; 1,
        'Other::Class' =&gt; 2,
        'UNIVERSAL'    =&gt; "???",
    );
    my $foo = $analyze-&gt;(Other::Class-&gt;new);  # 2
    my $bar = $analyze-&gt;(IO::Handle-&gt;new);    # "???"
    my $baz = $analyze-&gt;(["not an object"]);  # undef
    # build a dispatcher
    my $dispatch = dispatch(
        'Dog::Tiny' =&gt; sub { ... },  # handle objects of the class Dog::Tiny
        'Dog'       =&gt; sub { ... },
        'Mammal'    =&gt; sub { ... },
        'Tree'      =&gt; sub { ... },
        'ARRAY'     =&gt; sub { ... },  # handle array refs
        ':str'      =&gt; sub { ... },  # handle non-reference strings
        '*'         =&gt; sub { ... },  # handle any value
    );
    # call the appropriate handler, passing $obj as an argument
    my $result = $dispatch-&gt;($obj);</code></pre><h2>DESCRIPTION</h2>
<p>This module offers a (mostly) simple way to check the class of an object and handle specific cases specially.</p> <h3>Functions</h3>
<p>The following functions are available and can be imported on request:</p>
<dl> 
<dt>&quot;class_case&quot;</dt> 
<dd>&quot;class_case&quot; takes a list of &quot;KEY, VALUE&quot; pairs and returns a code reference that (when called on an object) will analyze the object's class according to the rules described below and return the corresponding <i>VALUE</i> of the first matching <i>KEY</i>. <p>Example:</p>  <pre>    my $subref = class_case(
        KEY1 =&gt; VALUE1,
        KEY2 =&gt; VALUE2,
        ...
    );
    my $value = $subref-&gt;($some_object);
    </pre> <p>This will check the class of $some_object against &quot;KEY1&quot;, &quot;KEY2&quot;, ... in order and return the corresponding &quot;VALUEn&quot; of the first match. If no key matches, an empty list/undef is returned in list/scalar context, respectively.</p> <p>The following things can be used as keys:</p> </dd>
</dl> <dl> 
<dt>&quot;*&quot;</dt> 
<dd>This will match any value. No actual check is performed.</dd> 
<dt>&quot;:str&quot;</dt> 
<dd>This special key will match any non-reference.</dd> 
<dt>&quot;SCALAR&quot;, &quot;ARRAY&quot;, &quot;HASH&quot;, ...</dt> 
<dd>These values match references of the specified type even if they aren't objects (i.e. not &quot;bless&quot;ed). That is, for unblessed references the string returned by &quot;ref&quot; is compared with &quot;eq&quot;.</dd> 
<dt>CLASS</dt> 
<dd>Any other string is interpreted as a class name and matches if the input value is an object for which &quot;$obj-&gt;isa($CLASS)&quot; is true. To match any kind of object (blessed value), use the key 'UNIVERSAL'. <p>Starting with Perl 5.10.0 Perl supports checking for roles with &quot;DOES&quot;, so &quot;Dispatch::Class&quot; actually uses &quot;$obj-&gt;DOES($CLASS)&quot; instead of &quot;isa&quot;. This still returns true for normal base classes but it also accepts roles that have been composed into the object's class.</p> </dd>
</dl> 
<dl> 
<dt>&quot;dispatch&quot;</dt> 
<dd>This works like &quot;class_case&quot; above, but the <i>VALUE</i>s must be code references and get invoked automatically:  <pre>    sub dispatch {
        my $analyze = class_case @_;
        sub {
            my ($obj) = @_;
            my $handler = $analyze-&gt;($obj) or return;
            $handler-&gt;($obj)
        }
    }
    </pre> <p>That is, the matching object is passed on to the matched <i>VALUE</i>s and the return value of the inner sub is whatever the handler returns (or the empty list/undef if no <i>KEY</i> matches).</p> </dd>
</dl>
<p>This module uses &quot;Exporter::Tiny&quot;, so you can rename the imported functions at &quot;use&quot; time.</p> <h2>SEE ALSO</h2>
<p>Exporter::Tiny</p> <h2>AUTHOR</h2>
<p>Lukas Mai, &quot;&lt;l.mai at web.de&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2013, 2014 Lukas Mai.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt; for more information.</p>
