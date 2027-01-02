---
title: "WWW::Mechanize::FormFiller::Value::Callback(3)"
name: "www-mechanize-formfiller-value-callback"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-formfiller-value-callback/"
description: "WWW::Mechanize::FormFiller::Value::Callback – Call Perl code to fill out a HTML form field"
---

<p>WWW::Mechanize::FormFiller::Value::Callback – Call Perl code to fill out a HTML form field</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Mechanize::FormFiller;
  use WWW::Mechanize::FormFiller::Value::Callback;
  my $f = WWW::Mechanize::FormFiller-&gt;new();
  # Create a default value for the HTML field "login"
  # This will put the current login name into the login field
  sub find_login {
    getlogin || getpwuid($&lt;) || "Kilroy";
  };
  my $login = WWW::Mechanize::FormFiller::Value::Callback-&gt;new( login =&gt; \&amp;find_login );
  $f-&gt;add_value( login =&gt; $login );
  # Alternatively take the following shorthand, which adds the
  # field to the list as well :
  # "If there is no password, put a nice number there
  my $password = $f-&gt;add_filler( password =&gt; Callback =&gt; sub { int rand(90) + 10 } );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to write a value returned by Perl code into a HTML field.</p>
<dl> 
<dt>new NAME, CODE</dt> 
<dd>Creates a new value which will correspond to the HTML field &quot;NAME&quot;. The &quot;CODE&quot; is a code reference that will return the value to be written into the HTML field. The code reference will be called with two parameters, the object and the HTML::Form::Input object.</dd> 
<dt>name [NEWNAME]</dt> 
<dd>Gets and sets the name of the HTML field this value corresponds to.</dd> 
<dt>value FIELD</dt> 
<dd>Returns the value to put into the HTML field.</dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h3>COPYRIGHT AND LICENSE</h3>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (C) 2002,2003 Max Maischein</p> <h2>AUTHOR</h2>
<p>Max Maischein, &lt;corion@cpan.org&gt;</p>
<p>Please contact me if you find bugs or otherwise improve the module. More tests are also very welcome !</p> <h2>SEE ALSO</h2>
<p>WWW::Mechanize, WWW::Mechanize::Shell, WWW::Mechanize::FormFiller, WWW::Mechanize::FormFiller::Value::Value, WWW::Mechanize::FormFiller::Value::Default, WWW::Mechanize::FormFiller::Value::Random, WWW::Mechanize::FormFiller::Value::Interactive</p>
