---
title: "Pod::PseudoPod(3)"
name: "pod-pseudopod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pseudopod/"
description: "Pod::PseudoPod – A framework for parsing PseudoPod"
---

<p>Pod::PseudoPod – A framework for parsing PseudoPod</p> <h2>SYNOPSIS</h2>
<pre><code>  use strict;
  package SomePseudoPodFormatter;
  use base qw(Pod::PseudoPod);
  sub handle_text {
    my($self, $text) = @_;
    ...
  }
  sub start_head1 {
    my($self, $flags) = @_;
    ...
  }
  sub end_head1 {
    my($self) = @_;
   ...
  }
  ...and start_*/end_* methods for whatever other events you
  want to catch.</code></pre><h2>DESCRIPTION</h2>
<p>PseudoPod is an extended set of Pod tags used for book manuscripts. Standard Pod doesn't have all the markup options you need to mark up files for publishing production. PseudoPod adds a few extra tags for footnotes, tables, sidebars, etc.</p>
<p>This class adds parsing support for the PseudoPod tags. It also overrides Pod::Simple's &quot;_handle_element_start&quot;, &quot;_handle_text&quot;, and &quot;_handle_element_end&quot; methods so that parser events are turned into method calls.</p>
<p>In general, you'll only want to use this module as the base class for a PseudoPod formatter/processor.</p> <h2>SEE ALSO</h2>
<p>Pod::Simple, Pod::PseudoPod::HTML, Pod::PseudoPod::Tutorial</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2009 Allison Randal.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of the license can be found in the LICENSE file included with this module.</p>
<p>This library is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Allison Randal &lt;allison@perl.org&gt;</p>
