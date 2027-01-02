---
title: "WebService::CIA::Source::DBM(3)"
name: "webservice-cia-source-dbm"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-cia-source-dbm/"
description: "WebService::CIA::Source::DBM – An interface to a DBM copy of the CIA World Factbook"
---

<p>WebService::CIA::Source::DBM – An interface to a DBM copy of the CIA World Factbook</p> <h2>SYNOPSIS</h2>
<pre><code>  use WebService::CIA::Source::DBM;
  my $source = WebService::CIA::Source::DBM-&gt;new({
                                                   DBM  =&gt; 'factbook.dbm',
                                                   Mode =&gt; 'read'
                                                 });</code></pre><h2>DESCRIPTION</h2>
<p>WebService::CIA::Source::DBM is an interface to a pre-compiled DBM copy of the CIA World Factbook.</p>
<p>The module can also be used to make the DBM file, taking data from WebService::CIA::Parser (or WebService::CIA::Source::Web) and inserting it into a DBM.</p>
<p>A script to do this - webservice-cia-makedbm.pl - should be included in this module's distribution.</p> <h2>METHODS</h2>
<p>Apart from &quot;new&quot;, these methods are normally accessed via a WebService::CIA object.</p>
<dl> 
<dt>&quot;new(\%opts)&quot;</dt> 
<dd>This method creates a new WebService::CIA::Source::DBM object. It takes a hashref of options. Valid keys are &quot;DBM&quot; and &quot;Mode&quot;. <p>DBM is mandatory and should be the location of the DBM file to be used.</p> <p>Mode is optional and can be either &quot;read&quot; or &quot;readwrite&quot;. It defaults to &quot;read&quot;.</p> </dd> 
<dt>&quot;value($country_code, $field)&quot;</dt> 
<dd>Retrieve a value from the DBM. <p>$country_code should be the FIPS 10-4 country code as defined in &lt;https://www.cia.gov/library/publications/the-world-factbook/appendix/appendix-d.html&gt;.</p> <p>$field should be the name of the field whose value you want to retrieve, as defined in &lt;https://www.cia.gov/library/publications/the-world-factbook/docs/notesanddefs.html&gt;. (WebService::CIA::Parser also creates four extra fields: &quot;URL&quot;, &quot;URL - Print&quot;, &quot;URL - Flag&quot;, and &quot;URL - Map&quot; which are the URLs of the country's Factbook page, the printable version of that page, a GIF map of the country, and a GIF flag of the country respectively.)</p> </dd> 
<dt>&quot;all($country_code)&quot;</dt> 
<dd>Returns a hashref of field-value pairs for $country_code or an empty hashref if $country_code isn't in the DBM.</dd> 
<dt>&quot;set($country_code, $data)&quot;</dt> 
<dd>Insert or update data in the DBM. <p>$country_code should be as described above.</p> <p>$data is a hashref of the data to store (as Field =&gt; Value).</p> <p>&quot;set&quot; <b>overwrites</b> any data already in the DBM under $country_code.</p> </dd> 
<dt>&quot;dbm()&quot;</dt> 
<dd>Returns a reference to the DBM file in use.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ian Malpass (ian-cpan@indecorous.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2007, Ian Malpass</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The CIA World Factbook's copyright information page (&lt;https://www.cia.gov/library/publications/the-world-factbook/docs/contributor_copyright.html&gt;) states:</p>

<pre>  The Factbook is in the public domain. Accordingly, it may be copied
  freely without permission of the Central Intelligence Agency (CIA).
</pre> <h2>SEE ALSO</h2>
<p>WebService::CIA, WebService::CIA::Parser, WebService::CIA::Source::Web</p>
