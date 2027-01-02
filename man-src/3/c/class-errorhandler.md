---
title: "Class::ErrorHandler(3)"
name: "class-errorhandler"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-errorhandler/"
description: "Class::ErrorHandler – Base class for error handling"
---

<p>Class::ErrorHandler – Base class for error handling</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use base qw( Class::ErrorHandler );
    sub class_method {
        my $class = shift;
        ...
        return $class-&gt;error("Help!")
            unless $continue;
    }
    sub object_method {
        my $obj = shift;
        ...
        return $obj-&gt;error("I am no more")
            unless $continue;
    }
    package main;
    use Foo;
    Foo-&gt;class_method or die Foo-&gt;errstr;
    my $foo = Foo-&gt;new;
    $foo-&gt;object_method or die $foo-&gt;errstr;</code></pre><h2>DESCRIPTION</h2>
<p><i>Class::ErrorHandler</i> provides an error-handling mechanism that's generic enough to be used as the base class for a variety of OO classes. Subclasses inherit its two error-handling methods, <i>error</i> and <i>errstr</i>, to communicate error messages back to the calling program.</p>
<p>On failure (for whatever reason), a subclass should call <i>error</i> and return to the caller; <i>error</i> itself sets the error message internally, then returns &quot;undef&quot;. This has the effect of the method that failed returning &quot;undef&quot; to the caller. The caller should check for errors by checking for a return value of &quot;undef&quot;, and calling <i>errstr</i> to get the value of the error message on an error.</p>
<p>As demonstrated in the SYNOPSIS, <i>error</i> and <i>errstr</i> work as both class methods and object methods.</p> <h2>USAGE</h2> <h3>Class-&gt;error($message)</h3> <h3>$object-&gt;error($message)</h3>
<p>Sets the error message for either the class <i>Class</i> or the object <i></i><i>$object</i><i></i> to the message <i></i><i>$message</i><i></i>. Returns &quot;undef&quot;.</p> <h3>Class-&gt;errstr</h3> <h3>$object-&gt;errstr</h3>
<p>Accesses the last error message set in the class <i>Class</i> or the object <i></i><i>$object</i><i></i>, respectively, and returns that error message.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>Class::ErrorHandler</i> is Copyright 2004 Benjamin Trott, cpan@stupidfool.org. All rights reserved.</p>
