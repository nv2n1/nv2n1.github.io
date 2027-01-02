---
title: "POE::Filter::Ident(3)"
name: "poe-filter-ident"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poe-filter-ident/"
description: "POE::Filter::Ident – A POE-based parser for the Ident protocol."
---

<p>POE::Filter::Ident -- A POE-based parser for the Ident protocol.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $filter = POE::Filter::Ident-&gt;new();
    my @events = @{$filter-&gt;get( [ @lines ] )};</code></pre><h2>DESCRIPTION</h2>
<p>POE::Filter::Ident takes lines of raw Ident input and turns them into weird little data structures, suitable for feeding to POE::Component::Client::Ident::Agent. They look like this:</p>

<pre>    { name =&gt; 'event name', args =&gt; [ some info about the event ] }
</pre> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Creates a new POE::Filter::Ident object. Takes no arguments.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>&quot;get&quot;</dt> 
<dd>Takes an array reference full of lines of raw Ident text. Returns an array reference of processed, pasteurized events.</dd> 
<dt>&quot;put&quot;</dt> 
<dd>There is no &quot;put&quot; method. That would be kinda silly for this filter, don't you think?</dd> 
<dt>&quot;debug&quot;</dt> 
<dd>Pass true/false value to enable/disable debugging information.</dd>
</dl> <h2>AUTHOR</h2>
<p>Dennis &quot;fimmtiu&quot; Taylor, &lt;dennis@funkplanet.com&gt;.</p>
<p>Hacked for Ident by Chris &quot;BinGOs&quot; Williams &lt;chris@Bingosnet.co.uk&gt;</p>
<p>Code for parsing the the Ident messages from Net::Ident by Jan-Pieter Cornet.</p> <h2>LICENSE</h2>
<p>Copyright © Chris Williams, Dennis Taylor and Jan-Pieter Cornet.</p>
<p>This module may be used, modified, and distributed under the same terms as Perl itself. Please see the license that came with your Perl distribution for details.</p> <h2>SEE ALSO</h2>
<p>Net::Ident</p>
