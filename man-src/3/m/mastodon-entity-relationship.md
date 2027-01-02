---
title: "Mastodon::Entity::Relationship(3)"
name: "mastodon-entity-relationship"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-entity-relationship/"
description: "Mastodon::Entity::Relationship – A Mastodon relationship"
---

<p>Mastodon::Entity::Relationship – A Mastodon relationship</p> <h2>DESCRIPTION</h2>
<p>This object should not be manually created. It is intended to be generated from the data received from a Mastodon server using the coercions in Mastodon::Types.</p>
<p>For current information, see the Mastodon API documentation &lt;https://github.com/tootsuite/documentation/blob/master/Using-the-API/API.md#relationship&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>Target account id.</dd> 
<dt><b>following</b></dt> 
<dd>Whether the user is currently following the account.</dd> 
<dt><b>followed_by</b></dt> 
<dd>Whether the user is currently being followed by the account.</dd> 
<dt><b>blocking</b></dt> 
<dd>Whether the user is currently blocking the account.</dd> 
<dt><b>muting</b></dt> 
<dd>Whether the user is currently muting the account.</dd> 
<dt><b>requested</b></dt> 
<dd>Whether the user has requested to follow the account.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
