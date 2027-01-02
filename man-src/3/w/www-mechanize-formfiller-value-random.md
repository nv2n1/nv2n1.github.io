---
title: "WWW::Mechanize::FormFiller::Value::Random(3)"
name: "www-mechanize-formfiller-value-random"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-formfiller-value-random/"
description: "WWW::Mechanize::FormFiller::Value::Random – Randomly fill out a HTML form field"
---

<p>WWW::Mechanize::FormFiller::Value::Random – Randomly fill out a HTML form field</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Mechanize::FormFiller;
  use WWW::Mechanize::FormFiller::Value::Random;
  my $f = WWW::Mechanize::FormFiller-&gt;new();
  # Create a random value for the HTML field "login"
  my $login = WWW::Mechanize::FormFiller::Value::Random-&gt;new( login =&gt; "root","administrator","corion" );
  $f-&gt;add_value( login =&gt; $login );
  # Alternatively take the following shorthand, which adds the
  # field to the list as well :
  # If there is no password, put a random one out of the list there
  my $password = $f-&gt;add_filler( password =&gt; Random =&gt; "foo","bar","baz" );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to write a randomly chosen value into a HTML field.</p>
<dl> 
<dt>new NAME, LIST</dt> 
<dd>Creates a new value which will correspond to the HTML field &quot;NAME&quot;. The &quot;LIST&quot; is a list of items one of which will be returned for each call to &quot;value()&quot;. There is no persistence of these values. For items that can only take a finite set of elements, a random element out of that list is taken by default.</dd> 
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
<p>WWW::Mechanize, WWW::Mechanize::Shell, WWW::Mechanize::FormFiller, WWW::Mechanize::FormFiller::Value::Value, WWW::Mechanize::FormFiller::Value::Default, WWW::Mechanize::FormFiller::Value::Fixed, WWW::Mechanize::FormFiller::Value::Interactive</p>
