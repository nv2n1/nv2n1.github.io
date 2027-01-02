---
title: "Mastodon::Entity::Results(3)"
name: "mastodon-entity-results"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-entity-results/"
description: "Mastodon::Entity::Results – A Mastodon search result"
---

<p>Mastodon::Entity::Results – A Mastodon search result</p> <h2>DESCRIPTION</h2>
<p>This object should not be manually created. It is intended to be generated from the data received from a Mastodon server using the coercions in Mastodon::Types.</p>
<p>For current information, see the Mastodon API documentation &lt;https://github.com/tootsuite/documentation/blob/master/Using-the-API/API.md#results&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>accounts</b></dt> 
<dd>An array of matched Mastodon::Entity::Account objects.</dd> 
<dt><b>statuses</b></dt> 
<dd>An array of matchhed Mastodon::Entity::Status objects.</dd> 
<dt><b>hashtags</b></dt> 
<dd>An array of matched hashtags, as strings.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
