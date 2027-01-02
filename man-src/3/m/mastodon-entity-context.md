---
title: "Mastodon::Entity::Context(3)"
name: "mastodon-entity-context"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-entity-context/"
description: "Mastodon::Entity::Context – The context of a Mastodon status"
---

<p>Mastodon::Entity::Context – The context of a Mastodon status</p> <h2>DESCRIPTION</h2>
<p>This object should not be manually created. It is intended to be generated from the data received from a Mastodon server using the coercions in Mastodon::Types.</p>
<p>For current information, see the Mastodon API documentation &lt;https://github.com/tootsuite/documentation/blob/master/Using-the-API/API.md#context&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>ancestors</b></dt> 
<dd>The ancestors of the status in the conversation, as a list of Mastodon::Entity::Status objects.</dd> 
<dt><b>descendants</b></dt> 
<dd>The descendants of the status in the conversation, as a list of Mastodon::Entity::Status objects.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
