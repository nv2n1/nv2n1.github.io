---
title: "Flickr::API::Upload(3)"
name: "flickr-api-upload"
section: "3"
letter: "f"
url: "/docs/linux/man/3-flickr-api-upload/"
description: "Flickr::API::Upload – An upload via the Flickr API"
---

<p>Flickr::API::Upload – An upload via the Flickr API</p> <h2>SYNOPSIS</h2>
<h3>Using the OAuth form:</h3><pre><code>  use Flickr::API;
  use Flickr::API::Upload;
  my $api = Flickr::API-&gt;import_storable_config($config_file);
  my $response = Flickr::API-&gt;upload({
               'photo'       =&gt; 'path/to/photo,
                'async'       =&gt; 0,
                'title'       =&gt; 'My vacation picture',
                'description' =&gt; 'Here I am, riding a horse',
  });</code></pre><h2>DESCRIPTION</h2>
<p>This modules does most of the work for the upload method in Flickr::API.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2016, Louis B. Moore &lt;lbmoore@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Flickr::API. Net::OAuth,</p>
