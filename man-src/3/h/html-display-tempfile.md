---
title: "HTML::Display::TempFile(3)"
name: "html-display-tempfile"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-display-tempfile/"
description: "HTML::Display::TempFile – base class to display HTML via a temporary file"
---

<p>HTML::Display::TempFile – base class to display HTML via a temporary file</p> <h2>SYNOPSIS</h2>
<pre><code>  package HTML::Display::External;
  use parent 'HTML::Display::TempFile';
  sub browsercmd {
    # Return the string to pass to system()
    # %s will be replaced by the temp file name
  };</code></pre><h2>AUTHOR</h2>
<p>Copyright (c) 2004-2013 Max Maischein &quot;&lt;corion@cpan.org&gt;&quot;</p> <h2>LICENSE</h2>
<p>This module is released under the same terms as Perl itself.</p>
