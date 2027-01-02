---
title: "Class::Tiny::Chained(3)"
name: "class-tiny-chained"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-tiny-chained/"
description: "Class::Tiny::Chained – Minimalist class construction, with chained attributes"
---

<p>Class::Tiny::Chained – Minimalist class construction, with chained attributes</p> <h2>SYNOPSIS</h2>
<p>In Person.pm:</p><pre><code> package Person;
 
 use Class::Tiny::Chained qw( name );
 
 1;</code></pre><p>In Employee.pm:</p><pre><code> package Employee;
 use parent 'Person';
 
 use Class::Tiny::Chained qw( ssn ), {
   timestamp =&gt; sub { time }    # attribute with default
 };
 
 1;</code></pre><p>In example.pl:</p><pre><code> use Employee;
 
 my $obj = Employee-&gt;new( name =&gt; "Larry", ssn =&gt; "111-22-3333" );
 
 # attribute setters are chainable
 my $obj = Employee-&gt;new-&gt;name("Fred")-&gt;ssn("444-55-6666");
 my $ts = $obj-&gt;name("Bob")-&gt;timestamp;</code></pre><h2>DESCRIPTION</h2>
<p>Class::Tiny::Chained is a wrapper around Class::Tiny which makes the generated attribute accessors chainable; that is, when setting an attribute value, the object is returned so that further methods can be called.</p> <h2>BUGS</h2>
<p>Report any issues on the public bugtracker.</p> <h2>AUTHOR</h2>
<p>Dan Book &lt;dbook@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by Dan Book.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre> <h2>SEE ALSO</h2>
<p>Object::Tap, MooX::ChainedAttributes</p>
