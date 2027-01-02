---
title: "Term::ReadLine::Zoid::ISearch(3)"
name: "term-readline-zoid-isearch"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-readline-zoid-isearch/"
description: "Term::ReadLine::Zoid::ISearch – a readline incremental search mode"
---

<p>Term::ReadLine::Zoid::ISearch – a readline incremental search mode</p> <h2>SYNOPSIS</h2>
<pre><code>This class is used as a mode under Term::ReadLine::Zoid, see there for usage details.</code></pre><h2>DESCRIPTION</h2>
<p>This mode is intended as a work alike for the incremental search found in the gnu readline library.</p>
<p>In this mode the string you enter is regarded as a <b>perl regex</b> which is used to do an incremental histroy search.</p>
<p>Pressing '^R' repeatingly will give alternative results.</p>
<p>Special keys like movements or the &quot;return&quot; drop you out of this mode and set the edit line to the last search result.</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg || Pardus [Larus] &lt;pardus@cpan.org&gt;</p>
<p>Copyright (c) 2004 Jaap G Karssenberg. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
