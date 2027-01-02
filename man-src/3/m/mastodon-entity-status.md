---
title: "Mastodon::Entity::Status(3)"
name: "mastodon-entity-status"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-entity-status/"
description: "Mastodon::Entity::Status – A Mastodon status"
---

<p>Mastodon::Entity::Status – A Mastodon status</p> <h2>DESCRIPTION</h2>
<p>This object should not be manually created. It is intended to be generated from the data received from a Mastodon server using the coercions in Mastodon::Types.</p>
<p>For current information, see the Mastodon API documentation &lt;https://github.com/tootsuite/documentation/blob/master/Using-the-API/API.md#status&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>The ID of the status.</dd> 
<dt><b>uri</b></dt> 
<dd>A Fediverse-unique resource ID.</dd> 
<dt><b>url</b></dt> 
<dd>URL to the status page (can be remote).</dd> 
<dt><b>account</b></dt> 
<dd>The Mastodon::Entity::Account which posted the status.</dd> 
<dt><b>in_reply_to_id</b></dt> 
<dd>&quot;undef&quot; or the ID of the status it replies to.</dd> 
<dt><b>in_reply_to_account_id</b></dt> 
<dd>&quot;undef&quot; or the ID of the account it replies to.</dd> 
<dt><b>reblog</b></dt> 
<dd>&quot;undef&quot; or the reblogged Mastodon::Entity::Status.</dd> 
<dt><b>content</b></dt> 
<dd>Body of the status; this will contain HTML (remote HTML already sanitized).</dd> 
<dt><b>created_at</b></dt> 
<dd>The time the status was created as a DateTime object.</dd> 
<dt><b>reblogs_count</b></dt> 
<dd>The number of reblogs for the status.</dd> 
<dt><b>favourites_count</b></dt> 
<dd>The number of favourites for the status.</dd> 
<dt><b>reblogged</b></dt> 
<dd>Whether the authenticated user has reblogged the status.</dd> 
<dt><b>favourited</b></dt> 
<dd>Whether the authenticated user has favourited the status.</dd> 
<dt><b>sensitive</b></dt> 
<dd>Whether media attachments should be hidden by default.</dd> 
<dt><b>spoiler_text</b></dt> 
<dd>If not empty, warning text that should be displayed before the actual content.</dd> 
<dt><b>visibility</b></dt> 
<dd>One of: &quot;public&quot;, &quot;unlisted&quot;, &quot;private&quot;, &quot;direct&quot;.</dd> 
<dt><b>media_attachments</b></dt> 
<dd>An array of Mastodon::Entity::Attachment objects.</dd> 
<dt><b>mentions</b></dt> 
<dd>An array of Mastodon::Entity::Mention objects.</dd> 
<dt><b>tags</b></dt> 
<dd>An array of Mastodon::Entity::Tag objects.</dd> 
<dt><b>application</b></dt> 
<dd>Application from which the status was posted, as a Mastodon::Entity::Application object.</dd>
</dl> <h2>METHODS</h2>
<p>This class provides the following convenience methods. They act as a shortcut, passing the appropriate identifier of the current object as the first argument to the corresponding methods in Mastodon::Client.</p>
<dl> 
<dt><b>fetch</b></dt> 
<dd>A shortcut to &quot;get_status&quot;.</dd> 
<dt><b>fetch_context</b></dt> 
<dd>A shortcut to &quot;get_status_context&quot;.</dd> 
<dt><b>fetch_card</b></dt> 
<dd>A shortcut to &quot;get_status_card&quot;.</dd> 
<dt><b>fetch_reblogs</b></dt> 
<dd>A shortcut to &quot;get_status_reblogs&quot;.</dd> 
<dt><b>fetch_favourites</b></dt> 
<dd>A shortcut to &quot;get_status_favourites&quot;.</dd> 
<dt><b>delete</b></dt> 
<dd>A shortcut to &quot;delete_status&quot;.</dd> 
<dt><b>boost</b></dt> 
<dd>A shortcut to &quot;reblog&quot;.</dd> 
<dt><b>unboost</b></dt> 
<dd>A shortcut to &quot;unreblog&quot;.</dd> 
<dt><b>favourite</b></dt> 
<dd>A shortcut to &quot;favourite&quot;.</dd> 
<dt><b>unfavourite</b></dt> 
<dd>A shortcut to &quot;unfavourite&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
