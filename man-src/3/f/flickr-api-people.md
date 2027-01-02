---
title: "Flickr::API::People(3)"
name: "flickr-api-people"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flickr-api-people/"
description: "Flickr::API::People – Perl interface to the Flickr API's flickr.people.* methods."
---

<p>Flickr::API::People – Perl interface to the Flickr API's flickr.people.* methods.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Flickr::API::People;
  my $api = Flickr::API::People-&gt;new({'consumer_key' =&gt; 'your_api_key'});</code></pre><p>or</p><pre><code>  my $api = Flickr::API::People-&gt;import_storable_config($config_file);</code></pre><h2>DESCRIPTION</h2>
<p>This object encapsulates the flickr people methods.</p>
<p>&quot;Flickr::API::People&quot; is a subclass of Flickr::API, so you can access Flickr's people information easily.</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>findByEmail()</dt> 
<dd>Populates user info with that found for the given email</dd> 
<dt>findByUsername()</dt> 
<dd>Populates user info with that found for the given username</dd> 
<dt>perms()</dt> 
<dd>Returns the permission returned by checking this supplied token</dd> 
<dt>&quot;perms_caller&quot;</dt> 
<dd>Returns the username for which the permission applies</dd> 
<dt>&quot;perms_token&quot;</dt> 
<dd>Returns the token for which the permission applies</dd> 
<dt>&quot;perms_nsid&quot;</dt> 
<dd>Returns the nsid for which the permission applies</dd> 
<dt>nsid()</dt> 
<dd>Returns the nsid of the supplied mail or username</dd> 
<dt>username()</dt> 
<dd>Returns the username of the supplied mail or username</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2015-2016, Louis B. Moore</p>
<p>This program is released under the Artistic License 2.0 by The Perl Foundation.</p>
<p>Original version was Copyright (C) 2005 Nuno Nunes, &quot;&lt;nfmnunes@cpan.org&gt;&quot; This version is much changed and built on the Flickr::API as it appears in 2015. Many thanks to Nuno Nunes for getting this ball rolling.</p> <h2>SEE ALSO</h2>
<p>Flickr::API. Flickr &lt;http://www.flickr.com/&gt;, &lt;http://www.flickr.com/services/api/&gt; &lt;https://github.com/iamcal/perl-Flickr-API&gt;</p>
