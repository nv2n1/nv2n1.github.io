---
title: "WebService::CIA(3)"
name: "webservice-cia"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-cia/"
description: "WebService::CIA – Get information from the CIA World Factbook."
---

<p>WebService::CIA – Get information from the CIA World Factbook.</p> <h2>SYNOPSIS</h2>
<pre><code>  use WebService::CIA;
  use WebService::CIA::Source::DBM;
  use WebService::CIA::Source::Web;
  # Get data from a pre-compiled DBM file
  my $source = WebService::CIA::Source::DBM-&gt;new({ DBM =&gt; "factbook.dbm" });
  my $cia = WebService::CIA-&gt;new({ Source =&gt; $source });
  $fact = $cia-&gt;get("uk", "Population");
  print $fact;
  # Get data direct from the CIA World Factbook
  my $source = WebService::CIA::Source::Web-&gt;new();
  my $cia = WebService::CIA-&gt;new({ Source =&gt; $source });
  $fact = $cia-&gt;get("uk", "Population");
  print $fact;</code></pre><h2>DESCRIPTION</h2>
<p>A module which gets information from the CIA World Factbook.</p> <h2>Crypt::SSLeay</h2>
<p>The most recent version of the CIA World Factbook uses HTTPS to access its web pages. As such, WebService::CIA requires Crypt::SSLeay which suffers from the usual cryptographic export restriction mumbo jumbo. Sorry about that.</p>
<p>Users of ActiveState's ActivePerl should see &lt;http://aspn.activestate.com/ASPN/Downloads/ActivePerl/PPM/Repository&gt; for instructions on downloading a PPM of Crypt::SSLeay.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new(\%opts)&quot;</dt> 
<dd>Creates a new WebService::CIA object. Takes a hashref, which must contain a &quot;Source&quot; key whose value is a WebService::CIA::Storage object.</dd> 
<dt>&quot;get($country_code, $field)&quot;</dt> 
<dd>This method retrieves information from the store. <p>It takes two arguments: a country code (as defined in FIPS 10-4 on &lt;https://www.cia.gov/library/publications/the-world-factbook/appendix/appendix-d.html&gt;, e.g. &quot;uk&quot;, &quot;us&quot;) and a field name (as defined in &lt;https://www.cia.gov/library/publications/the-world-factbook/docs/notesanddefs.html&gt;, e.g. &quot;Population&quot;, &quot;Agriculture - products&quot;). (WebService::CIA::Parser also creates four extra fields: &quot;URL&quot;, &quot;URL - Print&quot;, &quot;URL - Flag&quot;, and &quot;URL - Map&quot; which are the URLs of the country's Factbook page, the printable version of that page, a GIF map of the country, and a GIF flag of the country respectively.)</p> <p>The field name is very case and punctuation sensitive.</p> <p>It returns the value of the field, or &quot;undef&quot; if the field or country isn't in the store.</p> <p>Note that when using WebService::CIA::Store::Web, &quot;get&quot; will also return &quot;undef&quot; if there is an error getting the page.</p> </dd> 
<dt>&quot;get_hashref(\@countries, \@fields)&quot;</dt> 
<dd>This method takes two arguments: an arrayref of country codes and an arrayref of field names. <p>It returns a hashref of the form</p>  <pre>  {
   'country1' =&gt; {
                  'field1' =&gt; 'value',
                  'field2' =&gt; 'value'
                 },
   'country2' =&gt; {
                  'field1' =&gt; 'value',
                  'field2' =&gt; 'value'
                 }
  }
    </pre> </dd> 
<dt>&quot;get_all_hashref(\@countries)&quot;</dt> 
<dd>Get all the fields available for countries. <p>It takes one argument, an arrayref of country codes.</p> <p>It returns a hashref similar to the one from &quot;get_hashref&quot; above, containing all the fields available for each country.</p> </dd> 
<dt>&quot;source()&quot;</dt> 
<dd>Get a reference to the WebService::CIA::Source object in use.</dd>
</dl> <h2>CONFIGURATION VARIABLES</h2>
<dl> 
<dt>$WebService::CIA::base_url</dt> 
<dd>Sets the base URL for the Factbook (currently &quot;https://www.cia.gov/library/publications/the-world-factbook/&quot;). If the Factbook changes location, this can be changed to point to the new location (assuming the relative structure of the Factbook is unchanged).</dd>
</dl> <h2>AUTHOR</h2>
<p>Ian Malpass (ian-cpan@indecorous.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2007, Ian Malpass</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The CIA World Factbook's copyright information page (&lt;https://www.cia.gov/library/publications/the-world-factbook/docs/contributor_copyright.html&gt;) states:</p>

<pre>  The Factbook is in the public domain. Accordingly, it may be copied
  freely without permission of the Central Intelligence Agency (CIA).
</pre> <h2>SEE ALSO</h2>
<p>WebService::CIA::Parser, WebService::CIA::Source::DBM, WebService::CIA::Source::Web</p>
