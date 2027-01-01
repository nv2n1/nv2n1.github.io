---
title: "Moose::Manual::Exceptions(3)"
name: "moose-manual-exceptions"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-manual-exceptions/"
description: "Moose::Manual::Exceptions – Moose's exceptions"
---

<p>Moose::Manual::Exceptions – Moose's exceptions</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>EXCEPTIONS IN MOOSE</h2>
<p>Moose will throw an exception for all error conditions. This applies both to code in the Moose core <i>as well</i> as to all code generated when a class is made immutable. All exceptions are subclasses of the &quot;Moose::Exception&quot; class.</p>
<p>Each type of error has its own unique subclass, and many subclasses have additional attributes to provide more information about the error's context, such as what classes or roles were involved.</p> <h2>EXCEPTION STRINGIFICATION</h2>
<p>By default, Moose exceptions remove Moose internals from the stack trace. If you set the &quot;MOOSE_FULL_EXCEPTION&quot; environment variable to a true value, then the Moose internals will be included in the trace.</p> <h2>HANDLING MOOSE EXCEPTIONS</h2>
<p>Because Moose's exceptions use the standard &quot;die&quot; mechanism, you are free to catch and handle errors however you like. You could use an &quot;eval&quot; block to catch Moose exceptions. However, the Moose team strongly recommends using Try::Tiny instead. Please refer to Try::Tiny's documentation for a discussion of how &quot;eval&quot; is dangerous.</p>
<p>The following example demonstrates how to catch and inspect a Moose::Exception. For the sake of simplicity, we will cause a very simple error. The &quot;extends&quot; keywords expects a list of superclass names. If we pass no superclass names, Moose will throw an instance of Moose::Exception::ExtendsMissingArgs.</p> <h3>Catching with Try::Tiny</h3>
<pre>    use warnings;
    use strict;
    use Try::Tiny;
    try {
        package Example::Exception;
        use Moose;
        extends;    # &lt;-- error!
    }
    catch {
        # $_ contains the instance of the exception thrown by the above try
        # block, but $_ may get clobbered, so we should copy its value to
        # another variable.
        my $e = $_;
        # Exception objects are not ubiquitous in Perl, so we must check
        # whether $e is blessed. We also need to ensure that $e is actually
        # the kind of exception we were expecting.
        if ( blessed $e
            &amp;&amp; $e-&gt;isa('Moose::Exception::ExtendsMissingArgs') ) {
            my $class_name = $e-&gt;class_name;
            warn &quot;You forgot to specify a superclass for $class_name, silly!&quot;;
        }
        # It's either another type of an object or not an object at all.
        else {
            warn &quot;$e\n&quot;;
        }
    };
</pre> <h3>Example of catching ValidationFailedForTypeConstraint</h3>
<pre>    use warnings;
    use strict;
    use Try::Tiny;
    {
        package Person;
        use Moose;
        use Moose::Util::TypeConstraints;
        subtype 'NameStr',
            as 'Str',
            where { $_ =~ /^[a-zA-Z]+$/; };
        has age =&gt; (
            is       =&gt; 'ro',
            isa      =&gt; 'Int',
            required =&gt; 1
        );
        has name =&gt; (
            is       =&gt; 'ro',
            isa      =&gt; 'NameStr',
            required =&gt; 1
        );
    }
    my $person;
    while ( !$person ) {
        try {
            print 'Enter your age : ';
            my $age = &lt;STDIN&gt;;
            chomp $age;
            print 'Enter your name : ';
            my $name = &lt;STDIN&gt;;
            chomp $name;
            $person = Person-&gt;new(
                age  =&gt; $age,
                name =&gt; $name
            );
            my $person_name = $person-&gt;name;
            my $person_age  = $person-&gt;age;
            print &quot;$person_name is $person_age years old\n&quot;;
        }
        catch {
            my $e = $_;
            if (
                blessed $e
                &amp;&amp; $e-&gt;isa(
                    'Moose::Exception::ValidationFailedForTypeConstraint')
                ) {
                my $attribute_name = $e-&gt;attribute-&gt;name;
                my $type_name      = $e-&gt;type-&gt;name;
                my $value          = $e-&gt;value;
                warn
                    &quot;You entered $value for $attribute_name, which is not a $type_name!&quot;;
            }
            else {
                warn &quot;$e\n&quot;;
            }
        };
    }
</pre> <h3>Example of catching AttributeIsRequired</h3>
<pre>    use warnings;
    use strict;
    use Try::Tiny;
    {
        package Example::RequiredAttribute;
        use Moose;
        has required_attribute =&gt; (
            is       =&gt; 'ro',
            isa      =&gt; 'Int',
            required =&gt; 1
        );
    }
    try {
        # we're not passing required_attribute, so it'll throw an exception
        my $object = Example::RequiredAttribute-&gt;new();
    }
    catch {
        my $e = $_;
        if ( blessed $e &amp;&amp; $e-&gt;isa('Moose::Exception::AttributeIsRequired') )
        {
            warn $e-&gt;message, &quot;\n&quot;;
        }
        else {
            warn &quot;$e\n&quot;;
        }
    };
</pre> <h2>MOOSE EXCEPTION CLASSES</h2>
<p>All the exception classes are listed in Moose::Manual::Exceptions::Manifest.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
