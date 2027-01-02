---
title: "WWW::Mechanize::FormFiller::Value(3)"
name: "www-mechanize-formfiller-value"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-mechanize-formfiller-value/"
description: "WWW::Mechanize::FormFiller::Value – Base class for HTML form values"
---

<p>WWW::Mechanize::FormFiller::Value – Base class for HTML form values</p>  <h2>DESCRIPTION</h2>
<p>This class is the base class for different values - it defines the interface implemented by the subclasses.</p>
<dl> 
<dt>new NAME</dt> 
<dd>Creates a new value which will correspond to the HTML field &quot;NAME&quot;.</dd> 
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
<p>WWW::Mechanize, WWW::Mechanize::Shell, WWW::Mechanize::FormFiller, WWW::Mechanize::FormFiller::Value::Fixed, WWW::Mechanize::FormFiller::Value::Default, WWW::Mechanize::FormFiller::Value::Random, WWW::Mechanize::FormFiller::Value::Interactive</p>
