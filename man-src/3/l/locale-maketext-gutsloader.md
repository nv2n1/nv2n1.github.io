---
title: "Locale::Maketext::GutsLoader(3)"
name: "locale-maketext-gutsloader"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-gutsloader/"
description: "Locale::Maketext::GutsLoader – Deprecated module to load Locale::Maketext utf8 code"
---

<p>Locale::Maketext::GutsLoader – Deprecated module to load Locale::Maketext utf8 code</p> <h2>SYNOPSIS</h2>
<pre><code>  # Do this instead please
  use Locale::Maketext</code></pre><h2>DESCRIPTION</h2>
<p>Previously Locale::Maketext::Guts performed some magic to load Locale::Maketext when utf8 was unavailable. The subs this module provided were merged back into Locale::Maketext.</p>
