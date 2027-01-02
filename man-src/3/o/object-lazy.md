---
title: "Object::Lazy(3)"
name: "object-lazy"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-lazy/"
description: "Object::Lazy – create objects late from non-owned (foreign) classes"
---

<p>Object::Lazy – create objects late from non-owned (foreign) classes</p> <h2>VERSION</h2>
<p>0.16</p> <h2>SYNOPSIS</h2>
<pre><code>    use Foo 123; # because the class of the real object is Foo, version could be 123
    use Object::Lazy;
    my $foo = Object::Lazy-&gt;new(
        sub {
            return Foo-&gt;new;
        },
    );
    bar($foo);
    sub bar {
        my $foo = shift;
        if ($condition) {
            # a foo object will be created
            print $foo-&gt;output;
        }
        else {
            # foo object is not created
        }
        return;
    }</code></pre><p>To combine this and a lazy use, write somthing like that:</p><pre><code>    use Object::Lazy;
    my $foo = Object::Lazy-&gt;new(
        sub {
            # 3 lines instead of "use Foo 123"
            require Foo;
            Foo-&gt;import;
            Foo-&gt;VERSION('123');
            return Foo-&gt;new;
        },
    );
    # and so on</code></pre><p>After a build object the scalar which hold the object will be updated too.</p><pre><code>  $object-&gt;method;
  ^^^^^^^-------------- will update this scalar after a build</code></pre><p>Read topic SUBROUTINES/METHODS to find the entended constructor and all the optional parameters.</p><h2>EXAMPLE</h2>
<p>Inside of this Distribution is a directory named example. Run this *.pl files.</p> <h2>DESCRIPTION</h2>
<p>This module implements lazy evaluation and can create lazy objects from every class.</p>
<p>Creates a dummy object including a subroutine which knows how to build the real object.</p>
<p>Later, if a method of the object is called, the real object will be built.</p>
<p>Inherited methods from UNIVERSAL.pm are implemented and so overwritten. This are isa, DOES, can and VERSION.</p> <h2>SUBROUTINES/METHODS</h2> <h3>method new</h3>
<p><i>short constructor</i></p>

<pre>    $object = Object::Lazy-&gt;new(
        sub {
            return RealClass-&gt;new(...);
        },
    );
</pre>
<p><i>extended constructor</i></p>

<pre>    $object = Object::Lazy-&gt;new({
        build =&gt; sub {
            return RealClass-&gt;new(...);
        },
    });
</pre>
<ul> <li>optional parameter isa <p>There are 3 ways to check the class or inheritance.</p> <p>If there is no parameter isa, the object must be built before.</p> <p>If the &quot;use RealClass;&quot; is outside of &quot;&lt;build =&quot; sub {...}&gt;&gt; then the class method &quot;&lt;RealClass-&quot;isa(...);&gt;&gt; checks the class or inheritance.</p> <p>Otherwise the isa parameter is a full notation of the class and possible of the inheritance.</p>  <pre>    $object = Object::Lazy-&gt;new({
        ...
        isa =&gt; 'RealClass',
    });
    </pre> <p>or</p>  <pre>    $object = Object::Lazy-&gt;new({
        ...
        isa =&gt; [qw(RealClass BaseClassOfRealClass)],
    });
    </pre> </li> <li>optional parameter DOES <p>It is similar to parameter isa. But do not note the inheritance. Note the Rules here.</p>  <pre>    $object = Object::Lazy-&gt;new({
        ...
        DOES =&gt; 'Role1',
    });
    </pre> <p>or</p>  <pre>    $object = Object::Lazy-&gt;new({
        ...
        DOES =&gt; [qw(Role1 Role2)],
    });
    </pre> </li> <li>optional parameter VERSION <p>For the VERSION method tell Object::Lazy which version shold be checked.</p>  <pre>    $object = Object::Lazy-&gt;new({
        ...
        VERSION =&gt; '123',
    });
    </pre> <p>or</p>  <pre>    use version;
    $object = Object::Lazy-&gt;new({
        ...
        VERSION =&gt; qv('1.2.3'), # version object
    });
    </pre> </li> <li>optional parameter version_from <p>For the VERSION method tell Object::Lazy which class shold be version checked.</p>  <pre>    $object = Object::Lazy-&gt;new({
        ...
        version_from =&gt; 'RealClass',
    });
    </pre> </li> <li>optional parameter logger <p>Optional notation of the logger code to show the build process.</p>  <pre>    $object = Object::Lazy-&gt;new({
        ...
        logger =&gt; sub {
            my $at_stack = shift;
            print &quot;RealClass $at_stack&quot;;
        },
    });
    </pre> </li> <li>optional parameter ref <p>Optional notation of the ref answer.</p> <p>It is not a good idea to use the Object::Lazy::Ref module by default. But there are situations, the lazy idea would run down the river if I had not implemented this feature.</p>  <pre>    use Object::Lazy::Ref; # overwrite CORE::GLOBAL::ref
    $object = Object::Lazy-&gt;new({
        ...
        ref =&gt; 'RealClass',
    });
    $boolean_true = ref $object eq 'RealClass';
    </pre> </li>
</ul> <h3>method isa</h3>
<p>If no isa parameter was given at method new, the object will build.</p>
<p>Otherwise the method isa checks by isa class method or only the given parameters.</p>

<pre>    $boolean = $object-&gt;isa('RealClass');
</pre>
<p>or</p>

<pre>    $boolean = $object-&gt;isa('BaseClassOfRealClass');
</pre> <h3>method DOES</h3>
<p>If no isa or DOES parameter was given at method new, the object will build.</p>
<p>Otherwise the method DOES checks by DOES class method or only the given parameters isa and DOES.</p>

<pre>    $boolean = $object-&gt;DOES('Role');
</pre> <h3>method can</h3>
<p>The object will build. After that the can method checks the built object.</p>

<pre>    $coderef_or_undef = $object-&gt;can('method');
</pre> <h3>method VERSION</h3>
<p>If no VERSION or version_from parameter was given at method new, the object will build.</p>
<p><i>VERSION parameter set</i></p>
<p>The given version will be returnd or checked.</p>

<pre>    $version = $object-&gt;VERSION;
</pre>
<p>or</p>

<pre>    $object-&gt;VERSION($required_version);
</pre>
<p><i>version_from parameter set</i></p>
<p>The version of the class in version_from will be returnd or checked. This class should be used or required before. Is that not possible use parameter VERSION instead.</p>

<pre>    $version = $object-&gt;VERSION;
</pre>
<p>or</p>

<pre>    $object-&gt;VERSION($required_version);
</pre> <h2>DIAGNOSTICS</h2>
<p>The constructor can confess at false parameters.</p>
<p>UNIVERSAL 1.04 (Perl 5.10) required for method DOES.</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>nothing</p> <h2>DEPENDENCIES</h2>
<p>Carp</p>
<p>Try::Tiny</p>
<p>Object::Lazy::Validate</p> <h2>INCOMPATIBILITIES</h2>
<p>not known</p> <h2>BUGS AND LIMITATIONS</h2>
<p>UNIVERSAL.pm 1.04 implements DOES first time. This version is part of the Perl 5.10 distribution.</p> <h2>SEE ALSO</h2>
<p>UNIVERSAL</p>
<p>Data::Lazy The scalar will be built at &quot;my $scalar = shift;&quot; at first sub call.</p>
<p>Scalar::Defer The scalar will be built at &quot;my $scalar = shift;&quot; at first sub call.</p>
<p>Class::LazyObject No, I don't write my own class/package.</p>
<p>Object::Realize::Later No, I don't write my own class/package.</p>
<p>Class::Cache There are lazy parameters too.</p>
<p>Object::Trampoline This is nearly the same idea.</p>
<p>Objects::Collection::Object Object created at call of method isa.</p> <h2>AUTHOR</h2>
<p>Steffen Winkler</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007 - 2020, Steffen Winkler &quot;&lt;steffenw at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
