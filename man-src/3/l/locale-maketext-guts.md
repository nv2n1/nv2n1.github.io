---
title: "Locale::Maketext::Guts(3)"
name: "locale-maketext-guts"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-maketext-guts/"
description: "Locale::Maketext::Guts – Deprecated module to load Locale::Maketext utf8 code"
---

<p>Locale::Maketext::Guts – Deprecated module to load Locale::Maketext utf8 code</p> <h2>SYNOPSIS</h2>
<pre><code>  # Do this instead please
  use Locale::Maketext</code></pre><h2>DESCRIPTION</h2>
<p>Previously Local::Maketext::GutsLoader performed some magic to load Locale::Maketext when utf8 was unavailable. The subs this module provided were merged back into Locale::Maketext</p>
