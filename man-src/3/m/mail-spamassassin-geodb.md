---
title: "Mail::SpamAssassin::GeoDB(3)"
name: "mail-spamassassin-geodb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-spamassassin-geodb/"
description: "Mail::SpamAssassin::GeoDB – unified interface for geoip modules"
---

<p>Mail::SpamAssassin::GeoDB – unified interface for geoip modules</p>
<p>Plugins need to signal SA main package the modules they want loaded, supported modules are &quot;GeoIP2&quot;, &quot;Geo::IP&quot;, &quot;IP::Country::DB_File&quot; and &quot;IP::Country::Fast&quot;.</p>
<p>package Mail::SpamAssassin::Plugin::MyPlugin; sub new { <br/> ... <br/> $self-&gt;{main}-&gt;{geodb_wanted}-&gt;{country} = 1; <br/> $self-&gt;{main}-&gt;{geodb_wanted}-&gt;{isp} = 1; )</p>
<p>(internal stuff still subject to change)</p>
