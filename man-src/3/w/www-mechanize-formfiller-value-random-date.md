---
title: "WWW::Mechanize::FormFiller::Value::Random::Date(3)"
name: "www-mechanize-formfiller-value-random-date"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-formfiller-value-random-date/"
description: "WWW::Mechanize::FormFiller::Value::Random::Date – Fill a timestamp into an HTML form field"
---

<p>WWW::Mechanize::FormFiller::Value::Random::Date – Fill a timestamp into an HTML form field</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Mechanize::FormFiller;
  use WWW::Mechanize::FormFiller::Value::Random::Date;
  my $f = WWW::Mechanize::FormFiller-&gt;new();
  # Create a random value for the HTML field "born"
  my $born = WWW::Mechanize::FormFiller::Value::Random::Date-&gt;new(
    born =&gt; string =&gt; '%Y%m%d', min =&gt; '20000101', max =&gt; '20373112' );
  $f-&gt;add_value( born =&gt; $born );
  # Alternatively take the following shorthand, which adds the
  # field to the list as well :
  # If there is no password, put a random one out of the list there
  my $last_here = $f-&gt;add_filler( last_here =&gt; Random::Date =&gt; string =&gt; '%H%M%S', min =&gt; '000000', max =&gt; 'now');</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a way to write a randomly chosen value into a HTML field.</p>
<dl> 
<dt>new NAME, %ARGS</dt> 
<dd>Creates a new value which will correspond to the HTML field &quot;NAME&quot;. The allowed %ARGS are  <pre>  string =&gt; POSIX strftime string
  min    =&gt; minimum time stamp (inclusive)
  max    =&gt; maximum time stamp (exclusive)
    </pre> <p>The &quot;min&quot; and &quot;max&quot; time stamps must be in the same format as the &quot;string&quot; supplies.</p> <p><b>WARNING</b></p> <p>The algorithm to implement &quot;min&quot; and &quot;max&quot; barriers is very simplicistic - it tries as many random values as necessary to meet the two criteria. This means that your script may enter an infinite loop if the criteria can never be attained or are too little apart.</p> </dd> 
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
<p>Data::Random, WWW::Mechanize, WWW::Mechanize::Shell, WWW::Mechanize::FormFiller, WWW::Mechanize::FormFiller::Value::Value, WWW::Mechanize::FormFiller::Value::Default, WWW::Mechanize::FormFiller::Value::Fixed, WWW::Mechanize::FormFiller::Value::Interactive</p>
