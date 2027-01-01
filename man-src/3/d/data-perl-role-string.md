---
title: "Data::Perl::Role::String(3)"
name: "data-perl-role-string"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-perl-role-string/"
description: "Data::Perl::Role::String – Wrapping class for Perl scalar strings."
---

<p>Data::Perl::Role::String – Wrapping class for Perl scalar strings.</p> <h2>VERSION</h2>
<p>version 0.002011</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Perl qw/string/;
  my $string = string("foo\n");
  $string-&gt;chomp; # returns 1, $string == "foo"</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a wrapper and methods for interacting with scalar strings.</p> <h2>PROVIDED METHODS</h2>
<ul> <li><b>new($value)</b> <p>Constructs a new Data::Perl::String object, optionally initialized to $value if passed in, and returns it.</p> </li> <li><b>inc</b> <p>Increments the value stored in this slot using the magical string autoincrement operator. Note that Perl doesn't provide analogous behavior in &quot;--&quot;, so &quot;dec&quot; is not available. This method returns the new value.</p> <p>This method does not accept any arguments.</p> </li> <li><b>append($string)</b> <p>Appends to the string, like &quot;.=&quot;, and returns the new value.</p> <p>This method requires a single argument.</p> </li> <li><b>prepend($string)</b> <p>Prepends to the string and returns the new value.</p> <p>This method requires a single argument.</p> </li> <li><b>replace($pattern, </b><b>$replacement</b><b>)</b> <p>Performs a regexp substitution (&quot;s&quot; in perlop). There is no way to provide the &quot;g&quot; flag, but code references will be accepted for the replacement, causing the regex to be modified with a single &quot;e&quot;. &quot;/smxi&quot; can be applied using the &quot;qr&quot; operator. This method returns the new value.</p> <p>This method requires two arguments.</p> </li> <li><b>match($pattern)</b> <p>Runs the regex against the string and returns the matching value(s).</p> <p>This method requires a single argument.</p> </li> <li><b>chop</b> <p>Just like &quot;chop&quot; in perlfunc. This method returns the chopped character.</p> <p>This method does not accept any arguments.</p> </li> <li><b>chomp</b> <p>Just like &quot;chomp&quot; in perlfunc. This method returns the number of characters removed.</p> <p>This method does not accept any arguments.</p> </li> <li><b>clear</b> <p>Sets the string to the empty string (not the value passed to &quot;default&quot;).</p> <p>This method does not have a defined return value.</p> <p>This method does not accept any arguments.</p> </li> <li><b>length</b> <p>Just like &quot;length&quot; in perlfunc, returns the length of the string.</p> </li> <li><b>substr</b> <p>This acts just like &quot;substr&quot; in perlfunc. When called as a writer, it returns the substring that was replaced, just like the Perl builtin.</p> <p>This method requires at least one argument, and accepts no more than three.</p> </li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>Data::Perl</li> <li>MooX::HandlesVia</li>
</ul> <h2>AUTHOR</h2>
<p>Matthew Phillips &lt;mattp@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Matthew Phillips &lt;mattp@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
