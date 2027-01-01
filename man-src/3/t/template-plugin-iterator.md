---
title: "Template::Plugin::Iterator(3)"
name: "template-plugin-iterator"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-iterator/"
description: "Template::Plugin::Iterator – Plugin to create iterators (Template::Iterator)"
---

<p>Template::Plugin::Iterator – Plugin to create iterators (Template::Iterator)</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE iterator(list, args) %]
    [% FOREACH item = iterator %]
       [% '&lt;ul&gt;' IF iterator.first %]
       &lt;li&gt;[% item %]
       [% '&lt;/ul&gt;' IF iterator.last %]
    [% END %]</code></pre><h2>DESCRIPTION</h2>
<p>The iterator plugin provides a way to create a Template::Iterator object to iterate over a data set. An iterator is implicitly automatically by the FOREACH directive. This plugin allows the iterator to be explicitly created with a given name.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, Template::Iterator</p>
