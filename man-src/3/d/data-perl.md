---
title: "Data::Perl(3)"
name: "data-perl"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl/"
description: "Data::Perl – Base classes wrapping fundamental Perl data types."
---

<p>Data::Perl – Base classes wrapping fundamental Perl data types.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl;
  my $array = array(1,2,3, qw/a b c/);
  $array-&gt;count; # 6
  my @elements = $array-&gt;grep(sub {/b/}); # (b)
  my $hash = hash(a =&gt; 1, b =&gt; 2);
  $hash-&gt;keys; # ('a', 'b');
  my $number = number(5);
  $number-&gt;add(10); # 15
  my $string = string("foo\n");
  $string-&gt;chomp; # return 1, chomps string
  my $counter = counter();
  $counter-&gt;inc; # counter is now 1
  my $sub = code(sub { 'foo' });
  $sub-&gt;execute; # returns 'foo'
  $foo</code></pre><h2>DESCRIPTION</h2>
<p>Data::Perl is a collection of classes that wrap fundamental data types that exist in Perl. These classes and methods as they exist today are an attempt to mirror functionality provided by Moose's Native Traits. One important thing to note is all classes currently do no validation on constructor input.</p>
<p>Data::Perl is a container class for the following classes:</p>
<ul> <li>Data::Perl::Collection::Hash</li> <li>Data::Perl::Collection::Array</li> <li>Data::Perl::String</li> <li>Data::Perl::Number</li> <li>Data::Perl::Counter</li> <li>Data::Perl::Bool</li> <li>Data::Perl::Code</li>
</ul> <h2>ALPHA API</h2>
<p>The API provided by these modules is as of now considered alpha and undecided. The API <b>WILL</b> change. If you are writing code that you will not touch again for years, do not use this until this warning is removed.</p> <h2>PROVIDED FUNCTIONS</h2>
<p>Data::Perl exports helper constructor functions to interface with the above classes:</p>
<ul> <li><b>hash(key, value, ...)</b> <p>Returns a Data::Perl::Collection::Hash object initialized with the optionally passed in key/value args.</p> </li> <li><b>array(@args)</b> <p>Returns a Data::Perl::Collection::Array object initialized with the optionally passed in values.</p> </li> <li><b>string($arg)</b> <p>Returns a Data::Perl::String object initialized with the optionally passed in scalar arg.</p> </li> <li><b>number($arg)</b> <p>Returns a Data::Perl::Number object initialized with the optionally passed in scalar arg.</p> </li> <li><b>counter($arg)</b> <p>Returns a Data::Perl::Counter object initialized with the optionally passed in scalar arg.</p> </li> <li><b>bool($arg)</b> <p>Returns a Data::Perl::Bool object initialized with the truth value of the passed in scalar arg.</p> </li> <li><b>code($arg)</b> <p>Returns a Data::Perl::Code object initialized with the optionally passed in scalar coderef as an arg.</p> </li>
</ul> <h2>THANKS</h2>
<p>Much thanks to the Moose team for their work with native traits, for which much of this work is based.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>MooX::HandlesVia</dd>
</dl> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>MAINTAINER</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt; since version 0.002010.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</li> <li>kristof.pap@gmail.com &lt;kristof.pap@gmail.com&gt;</li> <li>Matt Phillips &lt;mattp@cpan.org&gt;</li> <li>Toby Inkster &lt;tobyink@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
