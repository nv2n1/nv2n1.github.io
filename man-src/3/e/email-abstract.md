---
title: "Email::Abstract(3)"
name: "email-abstract"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-abstract/"
description: "Email::Abstract – unified interface to mail representations"
---

<p>Email::Abstract – unified interface to mail representations</p> <h2>VERSION</h2>
<p>version 3.010</p> <h2>SYNOPSIS</h2>
<pre><code>  my $message = Mail::Message-&gt;read($rfc822)
             || Email::Simple-&gt;new($rfc822)
             || Mail::Internet-&gt;new([split /\n/, $rfc822])
             || ...
             || $rfc822;
  my $email = Email::Abstract-&gt;new($message);
  my $subject = $email-&gt;get_header("Subject");
  $email-&gt;set_header(Subject =&gt; "My new subject");
  my $body = $email-&gt;get_body;
  $rfc822 = $email-&gt;as_string;
  my $mail_message = $email-&gt;cast("Mail::Message");</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Email::Abstract&quot; provides module writers with the ability to write simple, representation-independent mail handling code. For instance, in the cases of &quot;Mail::Thread&quot; or &quot;Mail::ListDetector&quot;, a key part of the code involves reading the headers from a mail object. Where previously one would either have to specify the mail class required, or to build a new object from scratch, &quot;Email::Abstract&quot; can be used to perform certain simple operations on an object regardless of its underlying representation.</p>
<p>&quot;Email::Abstract&quot; currently supports &quot;Mail::Internet&quot;, &quot;MIME::Entity&quot;, &quot;Mail::Message&quot;, &quot;Email::Simple&quot;, &quot;Email::MIME&quot;, and &quot;Courriel&quot;. Other representations are encouraged to create their own &quot;Email::Abstract::*&quot; class by copying &quot;Email::Abstract::EmailSimple&quot;. All modules installed under the &quot;Email::Abstract&quot; hierarchy will be automatically picked up and used.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2>
<p>All of these methods may be called either as object methods or as class methods. When called as class methods, the email object (of any class supported by Email::Abstract) must be prepended to the list of arguments, like so:</p>

<pre>  my $return = Email::Abstract-&gt;method($message, @args);
</pre>
<p>This is provided primarily for backwards compatibility.</p> <h3>new</h3>
<pre>  my $email = Email::Abstract-&gt;new($message);
</pre>
<p>Given a message, either as a string or as an object for which an adapter is installed, this method will return a Email::Abstract object wrapping the message.</p>
<p>If the message is given as a string, it will be used to construct an object, which will then be wrapped.</p> <h3>get_header</h3>
<pre>  my $header  = $email-&gt;get_header($header_name);
  my @headers = $email-&gt;get_header($header_name);
</pre>
<p>This returns the values for the given header. In scalar context, it returns the first value.</p> <h3>set_header</h3>
<pre>  $email-&gt;set_header($header =&gt; @values);
</pre>
<p>This sets the $header header to the given one or more values.</p> <h3>get_body</h3>
<pre>  my $body = $email-&gt;get_body;
</pre>
<p>This returns the body as a string.</p> <h3>set_body</h3>
<pre>  $email-&gt;set_body($string);
</pre>
<p>This changes the body of the email to the given string.</p>
<p><b>WARNING!</b> You probably don't want to call this method, despite what you may think. Email message bodies are complicated, and rely on things like content type, encoding, and various MIME requirements. If you call &quot;set_body&quot; on a message more complicated than a single-part seven-bit plain-text message, you are likely to break something. If you need to do this sort of thing, you should probably use a specific message class from end to end.</p>
<p>This method is left in place for backwards compatibility.</p> <h3>as_string</h3>
<pre>  my $string = $email-&gt;as_string;
</pre>
<p>This returns the whole email as a decoded string.</p> <h3>cast</h3>
<pre>  my $mime_entity = $email-&gt;cast('MIME::Entity');
</pre>
<p>This method will convert a message from one message class to another. It will throw an exception if no adapter for the target class is known, or if the adapter does not provide a &quot;construct&quot; method.</p> <h3>object</h3>
<pre>  my $message = $email-&gt;object;
</pre>
<p>This method returns the message object wrapped by Email::Abstract. If called as a class method, it returns false.</p>
<p>Note that, because strings are converted to message objects before wrapping, this method will return an object when the Email::Abstract was constructed from a string.</p> <h2>AUTHORS</h2>
<ul> <li>Ricardo SIGNES &lt;cpan@semiotic.systems&gt;</li> <li>Simon Cozens &lt;simon@cpan.org&gt;</li> <li>Casey West &lt;casey@geeknest.com&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>William Yardley &lt;pep@veggiechinese.net&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Simon Cozens.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
