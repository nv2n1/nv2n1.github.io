---
title: "Catalyst::Helper::View::PDF::Reuse(3)"
name: "catalyst-helper-view-pdf-reuse"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-helper-view-pdf-reuse/"
description: "[% class %] – PDF::Reuse View for [% app %]"
---

<p>Catalyst::Helper::View::PDF::Reuse – Helper for PDF::Reuse Views</p> <h2>SYNOPSIS</h2>
<p>To create a PDF::Reuse view in your Catalyst application, enter the following command:</p><pre><code> script/myapp_create.pl view PDF::Reuse PDF::Reuse</code></pre><p>Then in MyApp.pm, add a configuration item for the View::PDF::Reuse include path:</p><pre><code> __PACKAGE__-&gt;config('View::PDF::Reuse' =&gt; {
   INCLUDE_PATH =&gt; __PACKAGE__-&gt;path_to('root','templates')
 });</code></pre><h2>DESCRIPTION</h2>
<p>Helper for PDF::Reuse Views.</p> <h3>METHODS</h3>
<p><i>mk_compclass</i></p> <h2>AUTHOR</h2>
<p>Jon Allen, jj@jonallen.info</p> <h2>SEE ALSO</h2>
<p>Catalyst::View::PDF::Reuse</p>
<p>Penny's Arcade Open Source - &lt;http://www.pennysarcade.co.uk/opensource&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Penny's Arcade Limited, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>NAME</h2>
<p>[% class %] - PDF::Reuse View for [% app %]</p> <h2>DESCRIPTION</h2>
<p>PDF::Reuse View for [% app %].</p> <h2>AUTHOR</h2>
<p>[% author %]</p> <h2>SEE ALSO</h2>
<p>&quot;[% app %]&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
