---
title: "Mastodon::Entity::Attachment(3)"
name: "mastodon-entity-attachment"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-entity-attachment/"
description: "Mastodon::Entity::Attachment – A Mastodon media attachment"
---

<p>Mastodon::Entity::Attachment – A Mastodon media attachment</p> <h2>DESCRIPTION</h2>
<p>This object should not be manually created. It is intended to be generated from the data received from a Mastodon server using the coercions in Mastodon::Types.</p>
<p>For current information, see the Mastodon API documentation &lt;https://github.com/tootsuite/documentation/blob/master/Using-the-API/API.md#attachment&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>ID of the attachment.</dd> 
<dt><b>type</b></dt> 
<dd>One of: &quot;image&quot;, &quot;video&quot;, &quot;gifv&quot;.</dd> 
<dt><b>url</b></dt> 
<dd>URL of the locally hosted version of the image.</dd> 
<dt><b>remote_url</b></dt> 
<dd>For remote images, the remote URL of the original image.</dd> 
<dt><b>preview_url</b></dt> 
<dd>URL of the preview image</dd> 
<dt><b>text_url</b></dt> 
<dd>Shorter URL for the image, for insertion into text (only present on local images).</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
