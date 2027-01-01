---
title: "Data::Perl::Role::Code(3)"
name: "data-perl-role-code"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-role-code/"
description: "Data::Perl::Role::Code – Wrapping class for Perl coderefs."
---

<p>Data::Perl::Role::Code – Wrapping class for Perl coderefs.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/code/;
  my $code = code(sub { 'Foo'} );
  $code-&gt;execute(); # returns 'Foo';</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for interacting with Perl coderefs.</p> <h2>PROVIDED METHODS</h2>
<dl> 
<dt><b>new($coderef)</b></dt> 
<dd>Constructs a new Data::Perl::Code object, initialized to $coderef as passed in, and returns it.</dd> 
<dt><b>execute(@args)</b></dt> 
<dd>Calls the coderef with the given args.</dd> 
<dt><b>execute_method(@args)</b></dt> 
<dd>Calls the coderef with the the instance as invocant and given args. <b>This is</b> <b>currently disabled and triggers a die due to implementation details yet to be</b> <b>resolved.</b></dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>MooX::HandlesVia</li>
</ul> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
