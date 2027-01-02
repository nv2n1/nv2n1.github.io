---
title: "Mastodon::Entity::Mention(3)"
name: "mastodon-entity-mention"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-entity-mention/"
description: "Mastodon::Entity::Mention – A mention in Mastodon"
---

<p>Mastodon::Entity::Mention – A mention in Mastodon</p> <h2>DESCRIPTION</h2>
<p>This object should not be manually created. It is intended to be generated from the data received from a Mastodon server using the coercions in Mastodon::Types.</p>
<p>For current information, see the Mastodon API documentation &lt;https://github.com/tootsuite/documentation/blob/master/Using-the-API/API.md#mention&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>url</b></dt> 
<dd>URL of user's profile (can be remote).</dd> 
<dt><b>username</b></dt> 
<dd>The &quot;username&quot; of the account.</dd> 
<dt><b>acct</b></dt> 
<dd>Equals &quot;username&quot; for local users, includes @domain for remote ones.</dd> 
<dt><b>id</b></dt> 
<dd>Account ID.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
