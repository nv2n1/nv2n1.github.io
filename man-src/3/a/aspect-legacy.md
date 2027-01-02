---
title: "Aspect::Legacy(3)"
name: "aspect-legacy"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-legacy/"
description: "Aspect::Legacy – Legacy Compatibility for Aspect.pm"
---

<p>Aspect::Legacy – Legacy Compatibility for Aspect.pm</p> <h2>DESCRIPTION</h2>
<p><b>Aspect::Legacy</b> implements emulated support for the Aspect module as it existed in various forms prior to the 1.00 release in 2010.</p>
<p>This includes both full legacy support for the original Ran Eilam release series ending in release 0.12, and for code written against the 0.16 to 0.99 development release series.</p>
<p>In it's default usage, it is intended as a drop-in upgrade for any old Aspect-oriented code broken by changes in the second-generation (version 0.90 or later) implementation created during 2010. To upgrade our old code, simple change &quot;use Aspect;&quot; to &quot;use Aspect::Legacy;&quot; and it should continue to function as normal.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
