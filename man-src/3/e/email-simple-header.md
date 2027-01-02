---
title: "Email::Simple::Header(3)"
name: "email-simple-header"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-simple-header/"
description: "Email::Simple::Header – the header of an Email::Simple message"
---

<p>Email::Simple::Header – the header of an Email::Simple message</p> <h2>VERSION</h2>
<p>version 2.218</p> <h2>SYNOPSIS</h2>
<pre><code>  my $email = Email::Simple-&gt;new($text);
  my $header = $email-&gt;header_obj;
  print $header-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>This method implements the headers of an Email::Simple object. It is a very minimal interface, and is mostly for private consumption at the moment.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $header = Email::Simple::Header-&gt;new($head, \%arg);
</pre>
<p>$head is a string containing a valid email header, or a reference to such a string. If a reference is passed in, don't expect that it won't be altered.</p>
<p>Valid arguments are:</p>

<pre>  crlf - the header's newline; defaults to CRLF
</pre> <h3>as_string</h3>
<pre>  my $string = $header-&gt;as_string(\%arg);
</pre>
<p>This returns a stringified version of the header.</p> <h3>header_names</h3>
<p>This method returns a list of the unique header names found in this header, in no particular order.</p> <h3>header_raw_pairs</h3>
<pre>  my @pairs = $header-&gt;header_raw_pairs;
  my $first_name  = $pairs[0];
  my $first_value = $pairs[1];
</pre>
<p>This method returns a list of all the field/value pairs in the header, in the order that they appear in the header. (Remember: don't try assigning that to a hash. Some fields may appear more than once!)</p> <h3>header_pairs</h3>
<p>header_pairs is another name for header_raw_pairs, which was the original name for the method and which you'll see most often. In general, though, it's better to be explicit and use header_raw_pairs. (In Email::MIME, header_str_pairs exists for letting the library do the header decoding for you.)</p> <h3>header_raw</h3>
<pre>  my $first_value = $header-&gt;header_raw($field);
  my $nth_value   = $header-&gt;header_raw($field, $index);
  my @all_values  = $header-&gt;header_raw($field);
</pre>
<p>This method returns the value or values of the given header field. If the named field does not appear in the header, this method returns false.</p> <h3>header</h3>
<p>This method just calls &quot;header_raw&quot;. It's the older name for &quot;header_raw&quot;, but it can be a problem because Email::MIME, a subclass of Email::Simple, makes &quot;header&quot; return the header's decoded value.</p> <h3>header_raw_set</h3>
<pre>  $header-&gt;header_raw_set($field =&gt; @values);
</pre>
<p>This method updates the value of the given header. Existing headers have their values set in place. Additional headers are added at the end. If no values are given to set, the header will be removed from to the message entirely.</p> <h3>header_set</h3>
<p>header_set is another name for header_raw_set, which was the original name for the method and which you'll see most often. In general, though, it's better to be explicit and use header_raw_set. (In Email::MIME, header_str_set exists for letting the library do the header encoding for you.)</p> <h3>header_raw_prepend</h3>
<pre>  $header-&gt;header_raw_prepend($field =&gt; $value);
</pre>
<p>This method adds a new instance of the name field as the first field in the header.</p> <h3>header_rename</h3>
<pre>  $header-&gt;header_rename($field, $new_name, $nth);
</pre>
<p>This renames the named field to the new name. If $nth is given, only the <i>n</i>th instance of the field will be renamed. It is fatal to rename an instance that does not exist. The first instance of a header is the 0th.</p>
<p>If $nth is omitted, all instances of the header are renamed.</p>
<p>When picking headers to rename, $field is matched case insensitively. So, given this header:</p>

<pre>    happythoughts: yes
    HappyThoughts: so many
    hapPyThouGhts: forever
</pre>
<p>Then this code...</p>

<pre>    $header-&gt;rename_header('happythoughts', 'Delights');
</pre>
<p>...will result in this:</p>

<pre>    Delights: yes
    Delights: so many
    Delights: forever
</pre>
<p>Headers may be rewrapped as a result of renaming.</p> <h3>crlf</h3>
<p>This method returns the newline string used in the header.</p> <h2>AUTHORS</h2>
<ul> <li>Simon Cozens</li> <li>Casey West</li> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Simon Cozens.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
