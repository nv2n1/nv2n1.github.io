---
title: "Net::DPAP::Client::Album(3)"
name: "net-dpap-client-album"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dpap-client-album/"
description: "Net::DPAP::Client::Album – Remote DPAP album"
---

<p>Net::DPAP::Client::Album – Remote DPAP album</p> <h2>DESCRIPTION</h2>
<p>This module represents a remote iPhoto shared album.</p> <h2>METHODS</h2> <h3>count</h3>
<p>The returns the number of images in the album.</p> <h3>id</h3>
<p>This returns the internal iPhoto ID for the album. You probably don't need to worry about this.</p> <h3>images</h3>
<p>This returns an arrayref of Net::DPAP::Client::Image objects, representing the images in the album.</p> <h3>name</h3>
<p>This returns the name of the album. Note that if you are sharing individual albums, iPhoto tends to share all the images in the collection in an album named &quot;Photo album&quot;, as well as in the individual albums. So you may see photos twice in that case.</p> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;acme@astray.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004, Leon Brocard</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
