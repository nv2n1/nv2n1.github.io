---
title: "WebService::CIA::Source(3)"
name: "webservice-cia-source"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-cia-source/"
description: "WebService::CIA::Source – A base class for WebService::CIA sources"
---

<p>WebService::CIA::Source – A base class for WebService::CIA sources</p> <h2>SYNOPSIS</h2>
<pre><code>  use WebService::CIA::Source;
  my $source = WebService::CIA::Source-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>WebService::CIA::Source is a base class for WebService::CIA sources, such as WebService::CIA::Source::DBM and WebService::CIA::Source::Web.</p>
<p>It could be used as a source in its own right, but it won't get you very far.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new()&quot;</dt> 
<dd>This method creates a new WebService::CIA::Source object. It takes no arguments.</dd> 
<dt>&quot;value($country_code, $field)&quot;</dt> 
<dd>Retrieve a value. Always returns &quot;undef&quot;.</dd> 
<dt>&quot;all($country_code)&quot;</dt> 
<dd>Retrieve all fields and values. Always returns an empty hashref.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ian Malpass (ian-cpan@indecorous.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2007, Ian Malpass</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The CIA World Factbook's copyright information page (&lt;https://www.cia.gov/library/publications/the-world-factbook/docs/contributor_copyright.html&gt;) states:</p>

<pre>  The Factbook is in the public domain. Accordingly, it may be copied
  freely without permission of the Central Intelligence Agency (CIA).
</pre> <h2>SEE ALSO</h2>
<p>WebService::CIA, WebService::CIA::Parser, WebService::CIA::Source::DBM, WebService::CIA::Source::Web</p>
