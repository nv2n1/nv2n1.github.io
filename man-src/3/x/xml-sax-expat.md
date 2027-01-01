---
title: "XML::SAX::Expat(3)"
name: "xml-sax-expat"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xml-sax-expat/"
description: "XML::SAX::Expat – SAX2 Driver for Expat (XML::Parser)"
---

<p>XML::SAX::Expat – SAX2 Driver for Expat (XML::Parser)</p> <h2>SYNOPSIS</h2>
<pre><code>  use XML::SAX::Expat;
  use XML::SAX::MyFooHandler;
  my $h = XML::SAX::MyFooHandler-&gt;new;
  my $p = XML::SAX::Expat-&gt;new(Handler =&gt; $h);
  $p-&gt;parse_file('/path/to/foo.xml');</code></pre><h2>DESCRIPTION</h2>
<p>This is an implementation of a SAX2 driver sitting on top of Expat (XML::Parser) which Ken MacLeod posted to perl-xml and which I have updated.</p>
<p>It is still incomplete, though most of the basic SAX2 events should be available. The SAX2 spec is currently available from &lt;http://perl-xml.sourceforge.net/perl-sax/&gt;.</p>
<p>A more friendly URL as well as a PODification of the spec are in the works.</p> <h2>METHODS</h2>
<p>The methods defined in this class correspond to those listed in the PerlSAX2 specification, available above.</p> <h2>FEATURES AND CAVEATS</h2>
<dl> 
<dt>supported_features</dt> 
<dd>Returns:  <pre>  * http://xml.org/sax/features/external-general-entities
  * http://xml.org/sax/features/external-parameter-entities
  * [ Features supported by ancestors ]
    </pre> <p>Turning one of the first two on also turns the other on (this maps to the XML::Parser ParseParamEnts option). This may be fixed in the future, so don't rely on this behaviour.</p> </dd>
</dl> <h2>MISSING PARTS</h2>
<p>XML::Parser has no listed callbacks for the following events, which are therefore not presently generated (ways may be found in the future):</p>

<pre>  * ignorable_whitespace
  * skipped_entity
  * start_entity / end_entity
  * resolve_entity
</pre>
<p>Ways of signalling them are welcome. In addition to those, set_document_locator is not yet called.</p> <h2>TODO</h2>
<pre>  - reuse Ken's tests and add more
</pre> <h2>AUTHOR</h2>
<p>Robin Berjon; stolen from Ken Macleod, ken@bitsko.slc.ut.us, and with suggestions and feedback from perl-xml. Currently maintained by Bjoern Hoehrmann, &lt;http://bjoern.hoehrmann.de/&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2001-2008 Robin Berjon. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>XML::Parser::PerlSAX</p>
