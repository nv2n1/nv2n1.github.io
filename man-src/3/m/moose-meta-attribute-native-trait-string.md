---
title: "Moose::Meta::Attribute::Native::Trait::String(3)"
name: "moose-meta-attribute-native-trait-string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moose-meta-attribute-native-trait-string/"
description: "Moose::Meta::Attribute::Native::Trait::String – Helper trait for Str attributes"
---

<p>Moose::Meta::Attribute::Native::Trait::String – Helper trait for Str attributes</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyHomePage;
  use Moose;
  has 'text' =&gt; (
      traits  =&gt; ['String'],
      is      =&gt; 'rw',
      isa     =&gt; 'Str',
      default =&gt; q{},
      handles =&gt; {
          add_text     =&gt; 'append',
          replace_text =&gt; 'replace',
      },
  );
  my $page = MyHomePage-&gt;new();
  $page-&gt;add_text("foo");    # same as $page-&gt;text($page-&gt;text . "foo");</code></pre><h2>DESCRIPTION</h2>
<p>This trait provides native delegation methods for strings.</p> <h2>DEFAULT TYPE</h2>
<p>If you don't provide an &quot;isa&quot; value for your attribute, it will default to &quot;Str&quot;.</p> <h2>PROVIDED METHODS</h2>
<ul> <li><b>inc</b> <p>Increments the value stored in this slot using the magical string autoincrement operator. Note that Perl doesn't provide analogous behavior in &quot;--&quot;, so &quot;dec&quot; is not available. This method returns the new value.</p> <p>This method does not accept any arguments.</p> </li> <li><b>append($string)</b> <p>Appends to the string, like &quot;.=&quot;, and returns the new value.</p> <p>This method requires a single argument.</p> </li> <li><b>prepend($string)</b> <p>Prepends to the string and returns the new value.</p> <p>This method requires a single argument.</p> </li> <li><b>replace($pattern, </b><b>$replacement</b><b>)</b> <p>Performs a regexp substitution (&quot;s&quot; in perlop). There is no way to provide the &quot;g&quot; flag, but code references will be accepted for the replacement, causing the regex to be modified with a single &quot;e&quot;. &quot;/smxi&quot; can be applied using the &quot;qr&quot; operator. This method returns the new value.</p> <p>This method requires two arguments.</p> </li> <li><b>match($pattern)</b> <p>Runs the regex against the string and returns the matching value(s).</p> <p>This method requires a single argument.</p> </li> <li><b>chop</b> <p>Just like &quot;chop&quot; in perlfunc. This method returns the chopped character.</p> <p>This method does not accept any arguments.</p> </li> <li><b>chomp</b> <p>Just like &quot;chomp&quot; in perlfunc. This method returns the number of characters removed.</p> <p>This method does not accept any arguments.</p> </li> <li><b>clear</b> <p>Sets the string to the empty string (not the value passed to &quot;default&quot;).</p> <p>This method does not have a defined return value.</p> <p>This method does not accept any arguments.</p> </li> <li><b>length</b> <p>Just like &quot;length&quot; in perlfunc, returns the length of the string.</p> </li> <li><b>substr</b> <p>This acts just like &quot;substr&quot; in perlfunc. When called as a writer, it returns the substring that was replaced, just like the Perl builtin.</p> <p>This method requires at least one argument, and accepts no more than three.</p> </li>
</ul> <h2>BUGS</h2>
<p>See &quot;BUGS&quot; in Moose for details on reporting bugs.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
