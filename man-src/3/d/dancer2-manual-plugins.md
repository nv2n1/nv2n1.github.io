---
title: "Dancer2::Manual::Plugins(3)"
name: "dancer2-manual-plugins"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer2-manual-plugins/"
description: "Dancer2::Plugins – A curated list of recommended Dancer2 plugins"
---

<p>Dancer2::Plugins – A curated list of recommended Dancer2 plugins</p> <h2>VERSION</h2>
<p>version 2.1.0</p> <h2>DESCRIPTION</h2>
<p>Dancer2 aims to keep the core as small as possible, but there are a growing number of useful plugins to add helpful features.</p>
<p>This document provides a quick summary of some recommended plugins.</p> <h3>Plugins</h3>
<dl> 
<dt>Dancer2::Plugin::Adapter</dt> 
<dd>Wrap any simple class as a service for Dancer2.</dd> 
<dt>Dancer2::Plugin::Ajax</dt> 
<dd>Provides easy way to add Ajax route handlers.</dd> 
<dt>Dancer2::Plugin::Auth::Tiny</dt> 
<dd>Provides an extremely simple way of requiring that a user be logged in before allowing access to certain routes.</dd> 
<dt>Dancer2::Plugin::BrowserDetect</dt> 
<dd>Provides an easy to have info of the browser. keyword within your Dancer application.</dd> 
<dt>Dancer2::Plugin::Cache::CHI</dt> 
<dd>Provides caching for generated pages and/or arbitrary data. Uses CHI, so is backend-agnostic - caching can be done in memory, to files, using Memcache, in a database, or any other method for which there is a CHI::Driver module.</dd> 
<dt>Dancer2::Plugin::Database</dt> 
<dd>Provides easy database access via DBI, reading the DB connection details from your app's config file, and taking care of ensuring the connection is still valid and reconnecting if not (useful in persistent environments). Just calling the &quot;database&quot; keyword gives you a connected and working database handle. It also provides some helpful keywords to make inserting/updating data as simple as it should be.</dd> 
<dt>Dancer2::Plugin::DBIC</dt> 
<dd>Provides easy access to DBIx::Class database virtualization.</dd> 
<dt>Dancer2::Plugin::Deferred</dt> 
<dd>Provides a method for deferring a one-time message across a redirect. It is similar to &quot;flash&quot; messages, but without the race conditions that can result from multiple tabs in a browser or from AJAX requests.</dd> 
<dt>Dancer2::Plugin::Emailesque</dt> 
<dd>Provides easy email-sending powered by Email::Send - simply call the &quot;email&quot; keyword. Email sending settings can be taken from your app's config.</dd> 
<dt>Dancer2::Plugin::Feed</dt> 
<dd>Provides an easy way to generate RSS or Atom feed.</dd> 
<dt>Dancer2::Plugin::Paginator</dt> 
<dd>Dancer2 plugin for Paginator::Lite.</dd> 
<dt>Dancer2::Plugin::Queue</dt> 
<dd>Provides a generic interface to a message queue.</dd> 
<dt>Dancer2::Plugin::Queue::MongoDB</dt> 
<dd>A Dancer2::Plugin::Queue using MongoDBx::Queue.</dd> 
<dt>Dancer2::Plugin::REST</dt> 
<dd>Makes writing RESTful web services easy.</dd> 
<dt>Dancer2::Plugin::RoutePodCoverage</dt> 
<dd>Plugin to verify pod coverage in our app routes.</dd> 
<dt>Dancer2::Plugin::Syntax::GetPost</dt> 
<dd>Provides very simple syntactic sugar to define a handler for GET and POST requests.</dd>
</dl> <h3>Session Engines</h3>
<dl> 
<dt>Dancer2::Session::Cookie</dt> 
<dd>A session factory for Dancer2 that stores session state within a browser cookie.</dd>
</dl>
<p>More plugins are appearing on CPAN all the time - just search for &quot;Dancer2::Plugin&quot; to see what may have been released since this document was last updated!</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2026 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
