---
title: "Domain::PublicSuffix(3)"
name: "domain-publicsuffix"
section: "3"
letter: "d"
url: "/docs/linux/man/3-domain-publicsuffix/"
description: "Domain::PublicSuffix – Parse a domain down to root"
---

<p>Domain::PublicSuffix – Parse a domain down to root</p> <h2>SYNOPSIS</h2>
<pre><code> use Domain::PublicSuffix;
 my $suffix = Domain::PublicSuffix-&gt;new({
   'data_file' =&gt; '/tmp/effective_tld_names.dat'
 });
 my $root = $suffix-&gt;get_root_domain('www.google.com');
 # $root now contains "google.com"
 $root = $suffix-&gt;get_root_domain('www.google.co.uk');
 # $root now contains google.co.uk
 my $suf = $suffix-&gt;suffix();
 # $suf now contains co.uk
 my $tld = $suffix-&gt;tld();
 # $tld now contains uk</code></pre><h2>DESCRIPTION</h2>
<p>This module utilizes the &quot;effective_tld_names.dat&quot; provided by Mozilla as a way to effectively reduce a fully qualified domain name down to the absolute root. The Mozilla PublicSuffix file is an open source, fully documented format that shows absolute root TLDs, primarily for Mozilla's browser products to be able to determine how far a cookie's security boundaries go.</p>
<p>This module will attempt to search etc directories in /usr/share/publicsuffix, /usr, /usr/local, and /opt/local for the effective_tld_names.dat file. If a file is not found, a default file is loaded from Domain::PublicSuffix::Default, which is current at the time of the module's release. You can override the data file path by giving the <b>new()</b> method a 'data_file' argument.</p>
<p>When creating a new PublicSuffix object, the module will load the data file as specified, and use the internal structure to parse each domain sent to the get_root_domain method. To re-parse the file, you must destroy and create a new object, or execute the _parse_data_file method directly, though that is not recommended.</p> <h2>PUBLIC ACCESSORS</h2>
<dl> 
<dt><b>error()</b></dt> 
<dd>On unsuccessful parse, contains a human-readable error string.</dd> 
<dt><b>suffix()</b></dt> 
<dd>Returns the effective tld of the last parsed domain. For the domain 'google.co.uk', this would return 'co.uk'.</dd> 
<dt><b>tld()</b></dt> 
<dd>Returns the true DNS tld of the last parsed domain. For the domain 'google.co.uk', this would return 'uk'.</dd>
</dl> <h2>PUBLIC METHODS</h2>
<dl> 
<dt>new(\%arguments)</dt> 
<dd>Instantiate a PublicSuffix object. It is best to instantiate an object and continue calling get_root_domain instead of continually recreating the object, as the data file is read and parsed on instantiation. <p>Can take a hashref of arguments:</p> </dd>
</dl> <dl> 
<dt>data_file</dt> 
<dd>A fully qualified path, to override the effective_tld_names.dat file.</dd> 
<dt>use_default</dt> 
<dd>Use the provided publicsuffix file, do not search for any other files.</dd> 
<dt>domain_allow_underscore</dt> 
<dd>A flag to indicate that underscores should be allowed in hostnames (contra to the RFCs). Default: undef.</dd> 
<dt>allow_unlisted_tld</dt> 
<dd>A flag to indicate that unlisted TLDs should be passed through. This follows the spec as listed on publicsuffix.org, but is not how this module works by default, or before 0.16. Default: undef</dd>
</dl> 
<dl> 
<dt>get_root_domain( $domain )</dt> 
<dd>Given a fully qualified domain name, return the parsed root domain name. Returns undefined if an error occurs parsing the given domain, and fills the error accessor with a human-readable error string.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>GitHub <p>&lt;http://www.github.com/nmelnick/Domain-PublicSuffix&gt;</p> </li> <li>Current List: <p>&lt;http://mxr.mozilla.org/mozilla-central/source/netwerk/dns/effective_tld_names.dat?raw=1&gt; [mxr.mozilla.org]</p> </li> <li>Mozilla Documentation: <p>&lt;http://wiki.mozilla.org/Gecko:TLD_Service&gt;</p> </li> <li>Public Info Site: <p>&lt;http://publicsuffix.org/&gt;</p> </li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-domain-publicsuffix at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Domain-PublicSuffix&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Domain::PublicSuffix
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Domain-PublicSuffix&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Domain-PublicSuffix&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Domain-PublicSuffix&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Domain-PublicSuffix&gt;</p> </li>
</ul> <h2>CONTRIBUTORS</h2>
<p>dkg: Daniel Kahn Gillmor</p>
<p>gavinc: Gavin Carr</p>
<p>jwieland: Jason Wieland</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008-2020 Nicholas Melnick, &quot;nick at abstractwankery.com&quot;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
