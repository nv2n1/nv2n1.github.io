---
title: "WWW::Mechanize::FormFiller::Value::Interactive(3)"
name: "www-mechanize-formfiller-value-interactive"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-formfiller-value-interactive/"
description: "WWW::Mechanize::FormFiller::Value::Interactive – Ask the user to fill out a HTML form field"
---

<p>WWW::Mechanize::FormFiller::Value::Interactive – Ask the user to fill out a HTML form field</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Mechanize::FormFiller;
  use WWW::Mechanize::FormFiller::Value::Interactive;
  my $f = WWW::Mechanize::FormFiller-&gt;new();
  # Ask the user for the "login"
  my $login = WWW::Mechanize::FormFiller::Value::Interactive-&gt;new( 'login' );
  $f-&gt;add_value( login =&gt; $login );
  # Alternatively take the following shorthand, which adds the
  # field to the list as well :
  # "Ask the user for the password"
  my $password = $f-&gt;add_filler( password =&gt; 'Interactive' );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to write a value read from STDIN into a HTML field.</p>
<dl> 
<dt>new NAME</dt> 
<dd>Creates a new value which will correspond to the HTML field &quot;NAME&quot;.</dd> 
<dt>name [NEWNAME]</dt> 
<dd>Gets and sets the name of the HTML field this value corresponds to.</dd> 
<dt>value FIELD</dt> 
<dd>Returns the value to put into the HTML field. The value will be read from STDIN. The name of the HTML field to be read and the current value will be printed to STDOUT. An empty string will use the given default. There currently is no way to enter an empty string if there is a different default string.</dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h3>COPYRIGHT AND LICENSE</h3>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (C) 2002,2003 Max Maischein</p> <h2>AUTHOR</h2>
<p>Max Maischein, &lt;corion@cpan.org&gt;</p>
<p>Please contact me if you find bugs or otherwise improve the module. More tests are also very welcome !</p> <h2>SEE ALSO</h2>
<p>WWW::Mechanize, WWW::Mechanize::Shell, WWW::Mechanize::FormFiller, WWW::Mechanize::FormFiller::Value::Value, WWW::Mechanize::FormFiller::Value::Default, WWW::Mechanize::FormFiller::Value::Random, WWW::Mechanize::FormFiller::Value::Fixed</p>
