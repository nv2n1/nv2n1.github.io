---
title: "WWW::Mechanize::FormFiller::Value::Fixed(3)"
name: "www-mechanize-formfiller-value-fixed"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-formfiller-value-fixed/"
description: "WWW::Mechanize::FormFiller::Value::Fixed – Fill a fixed value into an HTML form field"
---

<p>WWW::Mechanize::FormFiller::Value::Fixed – Fill a fixed value into an HTML form field</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Mechanize::FormFiller;
  use WWW::Mechanize::FormFiller::Value::Fixed;
  my $f = WWW::Mechanize::FormFiller-&gt;new();
  # Create a fixed value for the HTML field "login"
  my $fixed = WWW::Mechanize::FormFiller::Value::Fixed-&gt;new( login =&gt; "Corion" );
  $f-&gt;add_value( login =&gt; $fixed );
  # Alternatively take the following shorthand, which adds the
  # field to the list as well :
  my $password = $f-&gt;add_filler( password =&gt; Fixed =&gt; "secret" );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to write a fixed value into a HTML field.</p>
<dl> 
<dt>new NAME, VALUE</dt> 
<dd>Creates a new value which will correspond to the HTML field &quot;NAME&quot;. The &quot;VALUE&quot; is the value to be written into the HTML field.</dd> 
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
