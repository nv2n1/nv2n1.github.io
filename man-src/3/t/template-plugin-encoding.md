---
title: "Template::Plugin::encoding(3)"
name: "template-plugin-encoding"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-encoding/"
description: "Tempate::Plugin::encoding – Template plugin to specify encoding"
---

<p>Tempate::Plugin::encoding – Template plugin to specify encoding</p> <h2>SYNOPSIS</h2>
<pre><code>  [% USE encoding 'euc-jp' -%]
  &lt;?xml version="1.0" encoding="[% encoding %]"?&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Template::Plugin::encoding is a Template plugin to declare the encoding of template files. This plugin doesn't actually do anything but Template::Provider::Encoding scans the usage of this module to find the encoding of templates. As a bonus, you can use &quot;encoding&quot; variable in the template to specify file encoding, which might be useful for XML or HTML meta tag.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Provider::Encoding</p>
