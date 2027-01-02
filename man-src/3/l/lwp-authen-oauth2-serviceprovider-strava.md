---
title: "LWP::Authen::OAuth2::ServiceProvider::Strava(3)"
name: "lwp-authen-oauth2-serviceprovider-strava"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lwp-authen-oauth2-serviceprovider-strava/"
description: "LWP::Authen::OAuth2::ServiceProvider::Strava – Access Strava API v3 OAuth2 APIs"
---

<p>LWP::Authen::OAuth2::ServiceProvider::Strava – Access Strava using OAuth2</p> <h2>VERSION</h2>
<p>version 0.20</p> <h2>SYNOPSIS</h2>
<p>See &lt;http://strava.github.io/api/&gt; for Strava's own documentation. Strava's documentation is very detailed, so that is the best place to find detailed and up to date info about.</p><h2>NAME</h2>
<p>LWP::Authen::OAuth2::ServiceProvider::Strava - Access Strava API v3 OAuth2 APIs</p> <h2>VERSION</h2>
<p>Version 0.02</p> <h2>REGISTERING</h2>
<p>Before you can use OAuth 2 with Strava you need to register yourself as a client. For that, go to &lt;https://www.strava.com/settings/api&gt; and register your application. You'll need to set &quot;redirect_uri&quot; with them, which will need to be an &quot;https://...&quot; URL under your control. (Though you can set 127.0.0.1 if you are using this in a script).</p>
<p>All the standard LWP::Useragent methods are available, but it will also take a Request Object if you need something more. (LWP::Authen:OAuth2 contains all the relevant doco).</p> <h2>AUTHOR</h2>
<p>Leon Wright, &quot;&lt;techman@cpan.org&gt;&quot;</p> <h2>AUTHORS</h2>
<ul> <li>Ben Tilly, &lt;btilly at gmail.com&gt;</li> <li>Thomas Klausner &lt;domm@plix.at&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 - 2022 by Ben Tilly, Rent.com, Thomas Klausner.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
