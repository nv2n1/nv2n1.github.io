---
title: "Template::Plugin::View(3)"
name: "template-plugin-view"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-view/"
description: "Template::Plugin::View – Plugin to create views (Template::View)"
---

<p>Template::Plugin::View – Plugin to create views (Template::View)</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE view(
            prefix = 'splash/'          # template prefix/suffix
            suffix = '.tt2'
            bgcol  = '#ffffff'          # and any other variables you
            style  = 'Fancy HTML'       # care to define as view metadata,
            items  = [ foo, bar.baz ]   # including complex data and
            foo    = bar ? baz : x.y.z  # expressions
    %]
    [% view.title %]                    # access view metadata
    [% view.header(title = 'Foo!') %]   # view "methods" process blocks or
    [% view.footer %]                   # templates with prefix/suffix added</code></pre><h2>DESCRIPTION</h2>
<p>This plugin module creates Template::View objects. Views are an experimental feature and are subject to change in the near future. In the mean time, please consult Template::View for further info.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin, Template::View, Template::Manual::Views</p>
