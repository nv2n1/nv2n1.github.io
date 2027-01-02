---
title: "Mastodon::Entity::Account(3)"
name: "mastodon-entity-account"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mastodon-entity-account/"
description: "Mastodon::Entity::Account – A Mastodon user account"
---

<p>Mastodon::Entity::Account – A Mastodon user account</p> <h2>DESCRIPTION</h2>
<p>This object should not be manually created. It is intended to be generated from the data received from a Mastodon server using the coercions in Mastodon::Types.</p>
<p>For current information, see the Mastodon API documentation &lt;https://github.com/tootsuite/documentation/blob/master/Using-the-API/API.md#account&gt;</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>The ID of the account</dd> 
<dt><b>username</b></dt> 
<dd>The username of the account</dd> 
<dt><b>acct</b></dt> 
<dd>Equals &quot;username&quot; for local users, includes @domain for remote ones</dd> 
<dt><b>display_name</b></dt> 
<dd>The account's display name</dd> 
<dt><b>locked</b></dt> 
<dd>Boolean for when the account cannot be followed without waiting for approval first</dd> 
<dt><b>created_at</b></dt> 
<dd>The time the account was created</dd> 
<dt><b>followers_count</b></dt> 
<dd>The number of followers for the account</dd> 
<dt><b>following_count</b></dt> 
<dd>The number of accounts the given account is following</dd> 
<dt><b>statuses_count</b></dt> 
<dd>The number of statuses the account has made</dd> 
<dt><b>note</b></dt> 
<dd>Biography of user</dd> 
<dt><b>url</b></dt> 
<dd>URL of the user's profile page (can be remote)</dd> 
<dt><b>avatar</b></dt> 
<dd>URL to the avatar image</dd> 
<dt><b>avatar_static</b></dt> 
<dd>URL to the avatar static image (gif)</dd> 
<dt><b>header</b></dt> 
<dd>URL to the header image</dd> 
<dt><b>header_static</b></dt> 
<dd>URL to the header static image (gif)</dd>
</dl> <h2>METHODS</h2>
<p>This class provides the following convenience methods. They act as a shortcut, passing the appropriate identifier of the current object as the first argument to the corresponding methods in Mastodon::Client.</p>
<dl> 
<dt><b>fetch</b></dt> 
<dd>A shortcut to &quot;get_account&quot;.</dd> 
<dt><b>followers</b></dt> 
<dd>A shortcut to &quot;followers&quot;.</dd> 
<dt><b>following</b></dt> 
<dd>A shortcut to &quot;following&quot;.</dd> 
<dt><b>statuses</b></dt> 
<dd>A shortcut to &quot;statuses&quot;.</dd> 
<dt><b>follow</b></dt> 
<dd>A shortcut to &quot;follow&quot;.</dd> 
<dt><b>unfollow</b></dt> 
<dd>A shortcut to &quot;unfollow&quot;.</dd> 
<dt><b>remote_follow</b></dt> 
<dd>A shortcut to &quot;remote_follow&quot;.</dd> 
<dt><b>report</b></dt> 
<dd>A shortcut to &quot;report&quot;.</dd> 
<dt><b>block</b></dt> 
<dd>A shortcut to &quot;block&quot;.</dd> 
<dt><b>unblock</b></dt> 
<dd>A shortcut to &quot;unblock&quot;.</dd> 
<dt><b>mute</b></dt> 
<dd>A shortcut to &quot;mute&quot;.</dd> 
<dt><b>unmute</b></dt> 
<dd>A shortcut to &quot;unmute&quot;.</dd> 
<dt><b>relationship</b></dt> 
<dd>A shortcut to &quot;relationships&quot;.</dd> 
<dt><b>authorize</b></dt> 
<dd>A shortcut to &quot;authorize_follow&quot;.</dd> 
<dt><b>reject</b></dt> 
<dd>A shortcut to &quot;reject_follow&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<dl> 
<dt>•</dt> 
<dd>José Joaquín Atria &lt;jjatria@cpan.org&gt;</dd>
</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by José Joaquín Atria.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
