---
title: "JSON::XS::Boolean(3)"
name: "json-xs-boolean"
section: "3"
letter: "j"
url: "/docs/linux/man/3-json-xs-boolean/"
description: "JSON::XS::Boolean – dummy module providing JSON::XS::Boolean"
---

<p>JSON::XS::Boolean – dummy module providing JSON::XS::Boolean</p> <h2>SYNOPSIS</h2>
<pre><code> # do not "use" yourself</code></pre><h2>DESCRIPTION</h2>
<p>This module exists only to provide overload resolution for Storable and similar modules. It's only needed for compatibility with data serialised (by other modules such as Storable) that was decoded by JSON::XS versions before 3.0.</p>
<p>Since 3.0, JSON::PP::Boolean has replaced it. Support for JSON::XS::Boolean will be removed in a future release.</p> <h2>AUTHOR</h2>
<pre> Marc Lehmann &lt;schmorp@schmorp.de&gt;
 http://home.schmorp.de/
</pre>
