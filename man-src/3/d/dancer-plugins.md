---
title: "Dancer::Plugins(3)"
name: "dancer-plugins"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-plugins/"
description: "Dancer::Plugins – interesting plugins to add to Dancer's capabilities"
---

<p>Dancer::Plugins – interesting plugins to add to Dancer's capabilities</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>DESCRIPTION</h2>
<p>Dancer aims to keep the core as small as possible, but there are a growing number of useful plugins to add helpful features.</p>
<p>This document provides a quick summary of some recommended plugins.</p> <h2>PLUGINS</h2>
<dl> 
<dt>Dancer::Plugin::Database</dt> 
<dd>Provides easy database access via DBI, reading the DB connection details from your app's config file, and taking care of ensuring the connection is still valid and reconnecting if not (useful in persistent environments). Just calling the &quot;database&quot; keyword gives you a connected and working database handle. It also provides some helpful keywords to make inserting/updating data as simple as it should be.</dd> 
<dt>Dancer::Plugin::DBIC</dt> 
<dd>Provides easy access to DBIx::Class database virtualization.</dd> 
<dt>Dancer::Plugin::Auth::RBAC</dt> 
<dd>Dancer Authentication, Security and Role-Based Access Control Framework.</dd> 
<dt>Dancer::Plugin::Email</dt> 
<dd>Provides easy email-sending powered by Email::Send - simply call the &quot;email&quot; keyword. Email sending settings can be taken from your app's config.</dd> 
<dt>Dancer::Plugin::SMS</dt> 
<dd>Send SMS text messages to mobile phones from your Dancer app, using any service supported by SMS::Send.</dd> 
<dt>Dancer::Plugin::Ajax</dt> 
<dd>Provides easy way to add Ajax route handlers.</dd> 
<dt>Dancer::Plugin::REST</dt> 
<dd>Makes writing RESTful web services easy.</dd> 
<dt>Dancer::Plugin::SiteMap</dt> 
<dd>Automatically provides site maps (as an HTML page, or as an XML sitemap ready for Google) based on the routes your app defines.</dd> 
<dt>Dancer::Plugin::Params::Normalization</dt> 
<dd>Provides different ways of normalizing parameter names</dd> 
<dt>Dancer::Plugin::SimpleCRUD</dt> 
<dd>Provides easy CRUD (create, read, update, delete) facilities, automatically creating routes to display, add, edit and delete data from a database table.</dd> 
<dt>Dancer::Plugin::WebSocket</dt> 
<dd>Supports building apps using Web Sockets for bi-directional, full-duplex communications over a long-lived socket connection.</dd> 
<dt>Dancer::Plugin::Memcached</dt> 
<dd>Cache page responses or individual items of data with memcached for performance.</dd> 
<dt>Dancer::Plugin::MobileDevice</dt> 
<dd>Quickly determine whether the client is a mobile browser, in order to offer a simplified layout, or otherwise customise features.</dd> 
<dt>Dancer::Plugin::NYTProf</dt> 
<dd>Provides dead-simple profiling of your app using Devel::NYTProf - enables profiling for each request individually, serves up a list of profiling runs, and generates &amp; sends the HTML reports produced by &quot;nytprofhtml&quot;.</dd> 
<dt>Dancer::Plugin::Bcrypt</dt> 
<dd>Provides simple effective password hashing and validation using Bcrypt.</dd> 
<dt>Dancer::Plugin::Cache::CHI</dt> 
<dd>Provides caching for generated pages and/or arbitrary data. Uses CHI, so is backend-agnostic - caching can be done in memory, to files, using Memcache, in a database, or any other method for which there is a CHI::Driver module.</dd> 
<dt>Dancer::Plugin::Thumbnail</dt> 
<dd>Easy thumbnail generation using GD.</dd> 
<dt>Dancer::Plugin::Captcha::SecurityImage</dt> 
<dd>Easy CAPTCHA image generation and validation, using GD.</dd> 
<dt>Dancer::Plugin::Facebook</dt> 
<dd>Easily work with Facebook's Graph API from your Perl Dancer app. Uses Facebook::Graph.</dd> 
<dt>Dancer::Plugin::Redis</dt> 
<dd>Easy Redis database connections, based upon Dancer::Plugin::Database.</dd> 
<dt>Dancer::Plugin::XML::RSS</dt> 
<dd>Easy XML RSS creation and consumption.</dd>
</dl>
<p>More plugins are appearing on CPAN all the time - just search for &quot;Dancer::Plugin&quot; to see what may have been released since this document was last updated!</p> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
