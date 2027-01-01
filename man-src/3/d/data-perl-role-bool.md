---
title: "Data::Perl::Role::Bool(3)"
name: "data-perl-role-bool"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-role-bool/"
description: "Data::Perl::Role::Bool – Wrapping class for boolean values."
---

<p>Data::Perl::Role::Bool – Wrapping class for boolean values.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/bool/;
  my $bool = bool(0);
  $bool-&gt;toggle; # 1
  $bool-&gt;unset; # 0</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for interacting with boolean values.</p> <h2>PROVIDED METHODS</h2>
<p>None of these methods accept arguments.</p>
<dl> 
<dt><b>new($value)</b></dt> 
<dd>Constructs a new Data::Perl::Collection::Bool object initialized with the passed in value, and returns it.</dd> 
<dt><b>set</b></dt> 
<dd>Sets the value to 1 and returns 1.</dd> 
<dt><b>unset</b></dt> 
<dd>Set the value to 0 and returns 0.</dd> 
<dt><b>toggle</b></dt> 
<dd>Toggles the value. If it's true, set to false, and vice versa. <p>Returns the new value.</p> </dd> 
<dt><b>not</b></dt> 
<dd>Equivalent of 'not $value'.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>MooX::HandlesVia</li>
</ul> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
