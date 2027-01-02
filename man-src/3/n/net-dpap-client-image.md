---
title: "Net::DPAP::Client::Image(3)"
name: "net-dpap-client-image"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-dpap-client-image/"
description: "Net::DPAP::Client::Image – Remote DPAP image"
---

<p>Net::DPAP::Client::Image – Remote DPAP image</p> <h2>DESCRIPTION</h2>
<p>This module represents a remote iPhoto shared image.</p> <h2>METHODS</h2> <h3>aspectratio</h3>
<p>This returns the aspect ratio of the image.</p> <h3>creationdate</h3>
<p>This returns the creation date of the image as a UNIX timestamp.</p> <h3>id</h3>
<p>This returns the internal iPhoto ID for the image. You probably don't need to worry about this.</p> <h3>imagefilename</h3>
<p>This returns the filename of the image.</p> <h3>kind</h3>
<p>This returns the kind of file of the image. Currently an incomprehensible number.</p> <h3>name</h3>
<p>This returns the name of the image.</p> <h3>thumbnail_url</h3>
<p>This returns the URL of the image thumbnail.</p> <h3>thumbnail</h3>
<p>This returns the thumbnail binary.</p> <h3>hires_url</h3>
<p>This returns the URL of the image hires.</p> <h3>hires</h3>
<p>This returns the hires binary.</p> <h2>AUTHOR</h2>
<p>Leon Brocard &lt;acme@astray.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2004-6, Leon Brocard</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
