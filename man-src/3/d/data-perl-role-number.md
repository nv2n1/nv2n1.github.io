---
title: "Data::Perl::Role::Number(3)"
name: "data-perl-role-number"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-role-number/"
description: "Data::Perl::Role::Number – Wrapping class for Perl scalar numbers."
---

<p>Data::Perl::Role::Number – Wrapping class for Perl scalar numbers.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/number/;
  my $num = number(123);
  $num-&gt;add(5); # $num == 128
  $num-&gt;div(2); # $num == 64</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for interacting with scalar strings.</p> <h2>PROVIDED METHODS</h2>
<p>All of these methods modify the attribute's value in place. All methods return the new value.</p>
<dl> 
<dt><b>new($value)</b></dt> 
<dd>Constructs a new Data::Perl::Collection::Number object initialized with the passed in value, and returns it.</dd> 
<dt><b>add($value)</b></dt> 
<dd>Adds the current value of the attribute to $value.</dd> 
<dt><b>sub($value)</b></dt> 
<dd>Subtracts $value from the current value of the attribute.</dd> 
<dt><b>mul($value)</b></dt> 
<dd>Multiplies the current value of the attribute by $value.</dd> 
<dt><b>div($value)</b></dt> 
<dd>Divides the current value of the attribute by $value.</dd> 
<dt><b>mod($value)</b></dt> 
<dd>Returns the current value of the attribute modulo $value.</dd> 
<dt><b>abs</b></dt> 
<dd>Sets the current value of the attribute to its absolute value.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>MooX::HandlesVia</li>
</ul> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
