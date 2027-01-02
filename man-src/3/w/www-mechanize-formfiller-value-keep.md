---
title: "WWW::Mechanize::FormFiller::Value::Keep(3)"
name: "www-mechanize-formfiller-value-keep"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-formfiller-value-keep/"
description: "WWW::Mechanize::FormFiller::Value::Keep – Leave an HTML field alone"
---

<p>WWW::Mechanize::FormFiller::Value::Keep – Leave an HTML field alone</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Mechanize::FormFiller;
  use WWW::Mechanize::FormFiller::Value::Keep;
  my $f = WWW::Mechanize::FormFiller-&gt;new();
  # Leave the login field untouched
  my $login = WWW::Mechanize::FormFiller::Value::Keep-&gt;new( 'login' );
  $f-&gt;add_value( login =&gt; $login );
  # Alternatively take the following shorthand, which adds the
  # field to the list as well :
  my $sessionid = $f-&gt;add_filler( session =&gt; 'Keep' );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to keep a value in an HTML field.</p>
<dl> 
<dt>new NAME</dt> 
<dd>Creates a new value which will correspond to the HTML field &quot;NAME&quot;.</dd> 
<dt>name [NEWNAME]</dt> 
<dd>Gets and sets the name of the HTML field this value corresponds to.</dd> 
<dt>value FIELD</dt> 
<dd>Returns whatever &quot;FIELD-&quot;<b>value()</b>&gt; returns.</dd>
</dl> <h3>EXPORT</h3>
<p>None by default.</p> <h3>COPYRIGHT AND LICENSE</h3>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Copyright (C) 2002,2003 Max Maischein</p> <h2>AUTHOR</h2>
<p>Max Maischein, &lt;corion@cpan.org&gt;</p>
<p>Please contact me if you find bugs or otherwise improve the module. More tests are also very welcome !</p> <h2>SEE ALSO</h2>
<p>WWW::Mechanize,WWW::Mechanize::Shell, WWW::Mechanize::FormFiller,WWW::Mechanize::FormFiller::Value, WWW::Mechanize::FormFiller::Value::Fixed, WWW::Mechanize::FormFiller::Value::Default, WWW::Mechanize::FormFiller::Value::Random, WWW::Mechanize::FormFiller::Value::Interactive</p>
