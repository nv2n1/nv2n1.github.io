---
title: "WWW::Shorten::generic(3)"
name: "www-shorten-generic"
section: "3"
letter: "w"
url: "/docs/linux/man/3-www-shorten-generic/"
description: "WWW::Shorten::generic – Methods shared across all WWW::Shorten modules"
---

<p>WWW::Shorten::generic – Methods shared across all WWW::Shorten modules</p> <h2>SYNOPSIS</h2>
<pre><code>  use WWW::Shorten 'SomeSubclass';</code></pre><h2>DESCRIPTION</h2>
<p>Contains methods that are shared across all WWW::Shorten implementation modules.</p> <h2>FUNCTIONS</h2> <h3>ua</h3>
<p>Returns the object's LWP::Useragent attribute. Creates a new one if one doesn't already exist.</p>
