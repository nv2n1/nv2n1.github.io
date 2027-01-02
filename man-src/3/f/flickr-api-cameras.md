---
title: "Flickr::API::Cameras(3)"
name: "flickr-api-cameras"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flickr-api-cameras/"
description: "Flickr::API::Cameras – An interface to the flickr.cameras.* methods."
---

<p>Flickr::API::Cameras – An interface to the flickr.cameras.* methods.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Flickr::API::Cameras;
  my $api = Flickr::API::Cameras-&gt;new({'consumer_key' =&gt; 'your_api_key'});</code></pre><p>or</p><pre><code>  my $api = Flickr::API::Cameras-&gt;import_storable_config($config_file);
  my @brands = $api-&gt;brands_list();
  my %brands = $api-&gt;brands_hash();
  my $cameras = $api-&gt;get_cameras($brands[1]);</code></pre><h2>DESCRIPTION</h2>
<p>This object encapsulates the flickr cameras methods.</p>
<p>&quot;Flickr::API::Cameras&quot; is a subclass of Flickr::API, so you can access Flickr's camera information easily.</p> <h2>SUBROUTINES/METHODS</h2>
<dl> 
<dt>&quot;brands_list&quot;</dt> 
<dd>Returns an array of camera brands from Flickr's API.</dd> 
<dt>&quot;brands_hash&quot;</dt> 
<dd>Returns a hash of camera brands from Flickr's API.</dd> 
<dt>&quot;get_cameras&quot;</dt> 
<dd>Returns a hash reference to the descriptions of the cameras for a particular brand.</dd>
</dl> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (C) 2015, Louis B. Moore</p>
<p>This program is released under the Artistic License 2.0 by The Perl Foundation.</p> <h2>SEE ALSO</h2>
<p>Flickr::API. Flickr &lt;http://www.flickr.com/&gt;, &lt;http://www.flickr.com/services/api/&gt; &lt;https://github.com/iamcal/perl-Flickr-API&gt;</p>
