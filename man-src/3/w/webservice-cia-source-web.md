---
title: "WebService::CIA::Source::Web(3)"
name: "webservice-cia-source-web"
section: "3"
letter: "w"
url: "/docs/linux/man/3-webservice-cia-source-web/"
description: "WebService::CIA::Source::Web – An interface to the online CIA World Factbook"
---

<p>WebService::CIA::Source::Web – An interface to the online CIA World Factbook</p> <h2>SYNOPSIS</h2>
<pre><code>  use WebService::CIA::Source::Web;
  my $source = WebService::CIA::Source::DBM-&gt;new();</code></pre><h2>DESCRIPTION</h2>
<p>WebService::CIA::Source::Web is an interface to the live, online version of the CIA World Factbook.</p>
<p>It's a very slow way of doing things, but requires no pre-compiled DBM. It's more likely to be useful for proving concepts or testing.</p> <h2>METHODS</h2>
<p>Apart from &quot;new&quot;, these methods are normally accessed via a WebService::CIA object.</p>
<dl> 
<dt>&quot;new( \%opts )&quot;</dt> 
<dd> <pre>    my $source = WebService::CIA::Source::Web-&gt;new();
    $source = WebService::CIA::Source::Web-&gt;new( { user_agent =&gt; $ua } );
    </pre> <p>This method creates a new WebService::CIA::Source::Web object. It takes an optional hashref of arguments.</p> </dd>
</dl> <dl> 
<dt>&quot;user_agent&quot;</dt> 
<dd>A user agent object to use. This must implement the same user interface as &quot;LWP::UserAgent&quot; (or, at least, a &quot;get()&quot; method).</dd>
</dl> 
<dl> 
<dt>&quot;value($country_code, $field)&quot;</dt> 
<dd>Retrieve a value from the web. <p>$country_code should be the FIPS 10-4 country code as defined in &lt;https://www.cia.gov/library/publications/the-world-factbook/appendix/appendix-d.html&gt;.</p> <p>$field should be the name of the field whose value you want to retrieve, as defined in &lt;https://www.cia.gov/library/publications/the-world-factbook/docs/notesanddefs.html&gt;. (WebService::CIA::Parser also creates four extra fields: &quot;URL&quot;, &quot;URL - Print&quot;, &quot;URL - Flag&quot;, and &quot;URL - Map&quot; which are the URLs of the country's Factbook page, the printable version of that page, a GIF map of the country, and a GIF flag of the country respectively.)</p> <p>&quot;value&quot; will return &quot;undef&quot; if the country or field cannot be found, or if there is an error GETing the page. This isn't ideal, but I can't think of the best way around it right now.</p> </dd> 
<dt>&quot;all($country_code)&quot;</dt> 
<dd>Returns a hashref of field-value pairs for $country_code or an empty hashref if $country_code isn't available from the Factbook.</dd> 
<dt>&quot;get($country_code)&quot;</dt> 
<dd>Retrieve and cache the data for a country. <p>Returns 1 if successful, 0 if not.</p> </dd> 
<dt>&quot;cached($country_code)&quot;</dt> 
<dd>Get/set the country code whose data is cached.</dd> 
<dt>&quot;cache($hashref)&quot;</dt> 
<dd>Get/set a hashref of data for the current country.</dd> 
<dt>&quot;parser()&quot;</dt> 
<dd>Returns a reference to the WebService::CIA::Parser object being used.</dd> 
<dt>&quot;ua( $userAgent )&quot;</dt> 
<dd>Returns a reference to the user agent object being used. By default this is an &quot;LWP::UserAgent&quot; object, but you can pass a different object in if you wish.</dd> 
<dt>&quot;last_response()&quot;</dt> 
<dd>Returns the &quot;HTTP::Response&quot; object from the last request.</dd>
</dl> <h2>CACHING</h2>
<p>In order to make some small improvement in efficiency, WebService::CIA::Source::Web keeps a copy of the data for the last country downloaded in memory.</p> <h2>TO DO</h2>
<dl> 
<dt>File system based caching of pages.</dt> 
 
<dt>User-definable stack of cached countries, rather than just one.</dt> 
 
<dt>Caching of last-modified headers; conditional GET.</dt> 

</dl> <h2>AUTHOR</h2>
<p>Ian Malpass (ian-cpan@indecorous.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003-2007, Ian Malpass</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The CIA World Factbook's copyright information page (&lt;https://www.cia.gov/library/publications/the-world-factbook/docs/contributor_copyright.html&gt;) states:</p>

<pre>  The Factbook is in the public domain. Accordingly, it may be copied
  freely without permission of the Central Intelligence Agency (CIA).
</pre> <h2>SEE ALSO</h2>
<p>WebService::CIA, WebService::CIA::Parser, WebService::CIA::Source::DBM</p>
