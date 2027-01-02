---
title: "unmocked(3)"
name: "unmocked"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unmocked/"
description: "unmocked – use real libraries from within mocked libraries"
---

<p>unmocked – use real libraries from within mocked libraries</p> <h2>SYNOPSIS</h2>
<pre><code>  # Your mocked module needs to use a real library
  package Fake::Fun;
  use unmocked 'URI';</code></pre><h2>DESCRIPTION</h2>
<p>When mocking modules using 'mocked', you are certain that no extra &quot;real&quot; libraries are being loaded. But sometimes you don't want to use real libraries from within your mocked library. This module allows you to load real libraries using your previous include paths.</p> <h2>FUNCTIONS</h2> <h3>import</h3>
<p>With a package name, this function will ensure that the module you specify is loaded from the regular @INC path (that mocked.pm has removed).</p> <h2>AUTHOR</h2>
<p>Luke Closs, &quot;&lt;cpan at 5thplane.com&gt;&quot;</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
