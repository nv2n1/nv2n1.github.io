---
title: "Text::Password::Pronounceable(3)"
name: "text-password-pronounceable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-password-pronounceable/"
description: "Text::Password::Pronounceable – Generate pronounceable passwords"
---

<p>Text::Password::Pronounceable – Generate pronounceable passwords</p> <h2>SYNOPSIS</h2>
<pre><code>  # Generate a pronounceable password that is between 6 and 10 characters.
  Text::Password::Pronounceable-&gt;generate(6, 10);
  # Ditto
  my $pp = Text::Password::Pronounceable-&gt;new(6, 10);
  $pp-&gt;generate;</code></pre><h2>DESCRIPTION</h2>
<p>This module generates pronuceable passwords, based the the English digraphs by D Edwards.</p> <h3>METHODS</h3>
<dl> 
<dt><b>new</b></dt> 
<dd> <pre>  $pp = Text::Password::Pronounceable-&gt;new($min, $max);
  $pp = Text::Password::Pronounceable-&gt;new($len);
    </pre> <p>Construct a password factory with length limits of $min and $max. Or create a password factory with fixed length if only one argument is provided.</p> </dd> 
<dt><b>generate</b></dt> 
<dd> <pre>  $pp-&gt;generate;
  $pp-&gt;generate($len);
  $pp-&gt;generate($min, $max);
  Text::Password::Pronounceable-&gt;generate($len);
  Text::Password::Pronounceable-&gt;generate($min, $max);
    </pre> <p>Generate password. If used as an instance method, arguments override the factory settings.</p> </dd>
</dl> <h2>HISTORY</h2>
<p>This code derived from mpw.pl, a bit of code with a sordid history.</p>
<ul> <li>CPAN module by Chia-liang Kao 9/11/2006.</li> <li>Perl cleaned up a bit by Jesse Vincent 1/14/2001.</li> <li>Converted to perl from C by Marc Horowitz, 1/20/2000.</li> <li>Converted to C from Multics PL/I by Bill Sommerfeld, 4/21/86.</li> <li>Original PL/I version provided by Jerry Saltzer.</li>
</ul> <h2>LICENSE</h2>
<p>Copyright 2006 by Best Practical Solutions, LLC.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
