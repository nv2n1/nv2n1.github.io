---
title: "Data::Perl::Role::Counter(3)"
name: "data-perl-role-counter"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-role-counter/"
description: "Data::Perl::Role::Counter – Wrapping class for a simple numeric counter."
---

<p>Data::Perl::Role::Counter – Wrapping class for a simple numeric counter.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/counter/;
  my $c = counter(4);
  $c-&gt;inc;   # $c == 5
  $c-&gt;reset; # $c == 0</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for a simple numeric counter.</p> <h2>PROVIDED METHODS</h2>
<dl> 
<dt><b>new($value)</b></dt> 
<dd>Constructs a new Data::Perl::Collection::Counter object initialized with the passed in value, and returns it.</dd> 
<dt><b>set($value)</b></dt> 
<dd>Sets the counter to the specified value and returns the new value. <p>This method requires a single argument.</p> </dd> 
<dt><b>inc</b></dt> 
 
<dt><b>inc($arg)</b></dt> 
<dd>Increases the attribute value by the amount of the argument, or by 1 if no argument is given. This method returns the new value. <p>This method accepts a single argument.</p> </dd> 
<dt><b>dec</b></dt> 
 
<dt><b>dec($arg)</b></dt> 
<dd>Decreases the attribute value by the amount of the argument, or by 1 if no argument is given. This method returns the new value. <p>This method accepts a single argument.</p> </dd> 
<dt><b>reset</b></dt> 
<dd>Resets the value stored in this slot to its default value, and returns the new value.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>MooX::HandlesVia</li>
</ul> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
