---
title: "Email::Simple(3)"
name: "email-simple"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-simple/"
description: "Email::Simple – simple parsing of RFC2822 message format and headers"
---

<p>Email::Simple – simple parsing of RFC2822 message format and headers</p> <h2>VERSION</h2>
<p>version 2.218</p> <h2>SYNOPSIS</h2>
<pre><code>  use Email::Simple;
  my $email = Email::Simple-&gt;new($text);
  my $from_header = $email-&gt;header("From");
  my @received = $email-&gt;header("Received");
  $email-&gt;header_set("From", 'Simon Cozens &lt;simon@cpan.org&gt;');
  my $old_body = $email-&gt;body;
  $email-&gt;body_set("Hello world\nSimon");
  print $email-&gt;as_string;</code></pre><p>...or, to create a message from scratch...</p><pre><code>  my $email = Email::Simple-&gt;create(
      header =&gt; [
        From    =&gt; 'casey@geeknest.com',
        To      =&gt; 'drain@example.com',
        Subject =&gt; 'Message in a bottle',
      ],
      body =&gt; '...',
  );
  $email-&gt;header_set( 'X-Content-Container' =&gt; 'bottle/glass' );
  print $email-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>The Email:: namespace was begun as a reaction against the increasing complexity and bugginess of Perl's existing email modules. &quot;Email::*&quot; modules are meant to be simple to use and to maintain, pared to the bone, fast, minimal in their external dependencies, and correct.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  my $email = Email::Simple-&gt;new($message, \%arg);
</pre>
<p>This method parses an email from a scalar containing an RFC2822 formatted message and returns an object. $message may be a reference to a message string, in which case the string will be altered in place. This can result in significant memory savings.</p>
<p>If you want to create a message from scratch, you should use the &quot;create&quot; method.</p>
<p>Valid arguments are:</p>

<pre>  header_class - the class used to create new header objects
                 The named module is not 'require'-ed by Email::Simple!
</pre> <h3>create</h3>
<pre>  my $email = Email::Simple-&gt;create(header =&gt; [ @headers ], body =&gt; '...');
</pre>
<p>This method is a constructor that creates an Email::Simple object from a set of named parameters. The &quot;header&quot; parameter's value is a list reference containing a set of headers to be created. The &quot;body&quot; parameter's value is a scalar value holding the contents of the message body. Line endings in the body will normalized to CRLF.</p>
<p>If no &quot;Date&quot; header is specified, one will be provided for you based on the &quot;gmtime&quot; of the local machine. This is because the &quot;Date&quot; field is a required header and is a pain in the neck to create manually for every message. The &quot;From&quot; field is also a required header, but it is <i>not</i> provided for you.</p> <h3>header_obj</h3>
<pre>  my $header = $email-&gt;header_obj;
</pre>
<p>This method returns the object representing the email's header. For the interface for this object, see Email::Simple::Header.</p> <h3>header_obj_set</h3>
<pre>  $email-&gt;header_obj_set($new_header_obj);
</pre>
<p>This method substitutes the given new header object for the email's existing header object.</p> <h3>header</h3>
<pre>  my @values = $email-&gt;header($header_name);
  my $first  = $email-&gt;header($header_name);
  my $value  = $email-&gt;header($header_name, $index);
</pre>
<p>In list context, this returns every value for the named header. In scalar context, it returns the <i>first</i> value for the named header. If second parameter is specified then instead <i>first</i> value it returns value at position $index (negative $index is from the end).</p> <h3>header_set</h3>
<pre>    $email-&gt;header_set($field, $line1, $line2, ...);
</pre>
<p>Sets the header to contain the given data. If you pass multiple lines in, you get multiple headers, and order is retained. If no values are given to set, the header will be removed from to the message entirely.</p> <h3>header_raw</h3>
<p>This is another name (and the preferred one) for &quot;header&quot;.</p> <h3>header_raw_set</h3>
<p>This is another name (and the preferred one) for &quot;header_set&quot;.</p> <h3>header_raw_prepend</h3>
<pre>  $email-&gt;header_raw_prepend($field =&gt; $value);
</pre>
<p>This method adds a new instance of the name field as the first field in the header.</p> <h3>header_names</h3>
<pre>    my @header_names = $email-&gt;header_names;
</pre>
<p>This method returns the list of header names currently in the email object. These names can be passed to the &quot;header&quot; method one-at-a-time to get header values. You are guaranteed to get a set of headers that are unique. You are not guaranteed to get the headers in any order at all.</p>
<p>For backwards compatibility, this method can also be called as <b>headers</b>.</p> <h3>header_pairs</h3>
<pre>  my @headers = $email-&gt;header_pairs;
</pre>
<p>This method returns a list of pairs describing the contents of the header. Every other value, starting with and including zeroth, is a header name and the value following it is the header value.</p> <h3>header_raw_pairs</h3>
<p>This is another name (and the preferred one) for &quot;header_pairs&quot;.</p> <h3>body</h3>
<p>Returns the body text of the mail.</p> <h3>body_set</h3>
<p>Sets the body text of the mail.</p> <h3>as_string</h3>
<p>Returns the mail as a string, reconstructing the headers.</p> <h3>crlf</h3>
<p>This method returns the type of newline used in the email. It is an accessor only.</p> <h3>default_header_class</h3>
<p>This returns the class used, by default, for header objects, and is provided for subclassing. The default default is Email::Simple::Header.</p> <h2>CAVEATS</h2>
<p>Email::Simple handles only RFC2822 formatted messages. This means you cannot expect it to cope well as the only parser between you and the outside world, say for example when writing a mail filter for invocation from a .forward file (for this we recommend you use Email::Filter anyway).</p> <h2>AUTHORS</h2>
<ul> <li>Simon Cozens</li> <li>Casey West</li> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Brian Cassidy &lt;bricas@cpan.org&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Michael Stevens &lt;mstevens@etla.org&gt;</li> <li>Pali &lt;pali@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Ronald F. Guilmette &lt;rfg@tristatelogic.com&gt;</li> <li>William Yardley &lt;pep@veggiechinese.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2003 by Simon Cozens.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
