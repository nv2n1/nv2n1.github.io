---
title: "Mastodon::Entity::Notification(3)"
name: "mastodon-entity-notification"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-entity-notification/"
description: "Mastodon::Entity::Notification – A Mastodon notification"
---

<p>Mastodon::Entity::Notification – A Mastodon notification</p> <h2>DESCRIPTION</h2>
<p>This object should not be manually created. It is intended to be generated from the data received from a Mastodon server using the coercions in Mastodon::Types.</p>
<p>For current information, see the Mastodon API documentation &lt;https://github.com/tootsuite/documentation/blob/master/Using-the-API/API.md#notification&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>The notification ID.</dd> 
<dt><b>type</b></dt> 
<dd>One of: &quot;mention&quot;, &quot;reblog&quot;, &quot;favourite&quot;, &quot;follow&quot;.</dd> 
<dt><b>created_at</b></dt> 
<dd>The time the notification was created.</dd> 
<dt><b>account</b></dt> 
<dd>The Account sending the notification to the user as a Mastodon::Entity::Account object.</dd> 
<dt><b>status</b></dt> 
<dd>The Status associated with the notification, if applicable. As a Mastodon::Entity::Status object.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
