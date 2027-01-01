---
title: "Data::Util::Error(3)"
name: "data-util-error"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-util-error/"
description: "Data::Util::Error – Deals with class-specific error handlers in Data::Util"
---

<p>Data::Util::Error – Deals with class-specific error handlers in Data::Util</p> <h2>SYNOPSIS</h2>
<pre><code>        package Foo;
        use Data::Util::Error sub{ Foo::InvalidArgument-&gt;throw_error(@_) };
        use Data::Util qw(:validate);
        sub f{
                my $x_ref = array_ref shift; # Foo::InvalidArgument is thrown if invalid
                # ...
        }</code></pre><h2>Functions</h2>
<dl> 
<dt>Data::Util::Error-&gt;<b>fail_handler()</b></dt> 
 
<dt>Data::Util::Error-&gt;fail_handler($handler)</dt> 
 
<dt>Data::Util::Error::croak(@args)</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Data::Util.</p>
