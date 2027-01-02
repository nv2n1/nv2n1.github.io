---
title: "Mastodon::Entity::Instance(3)"
name: "mastodon-entity-instance"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-entity-instance/"
description: "Mastodon::Entity::Instance – A Mastodon instance"
---

<p>Mastodon::Entity::Instance – A Mastodon instance</p> <h2>DESCRIPTION</h2>
<p>This object should not be manually created. It is intended to be generated from the data received from a Mastodon server using the coercions in Mastodon::Types.</p>
<p>For current information, see the Mastodon API documentation &lt;https://github.com/tootsuite/documentation/blob/master/Using-the-API/API.md#instance&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>uri</b></dt> 
<dd>URI of the current instance.</dd> 
<dt><b>title</b></dt> 
<dd>The instance's title.</dd> 
<dt><b>description</b></dt> 
<dd>A description for the instance.</dd> 
<dt><b>email</b></dt> 
<dd>An email address which can be used to contact the instance administrator.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
