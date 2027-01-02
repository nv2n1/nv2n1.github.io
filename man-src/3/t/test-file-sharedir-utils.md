---
title: "Test::File::ShareDir::Utils(3)"
name: "test-file-sharedir-utils"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-file-sharedir-utils/"
description: "Test::File::ShareDir::Utils – Simple utilities for File::ShareDir testing"
---

<p>Test::File::ShareDir::Utils – Simple utilities for File::ShareDir testing</p> <h2>VERSION</h2>
<p>version 1.001002</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::File::ShareDir::Utils qw( extract_dashes );
  my $hash = extract_dashes('dists', $oldhash );</code></pre><h2>EXPORTABLE FUNCTIONS</h2> <h3>extract_dashes</h3>
<p>A utility that helps transform:</p>

<pre>  -opt_a =&gt; bar
  -opt_b =&gt; baz
  NameA  =&gt; NameAValue
  NameB  =&gt; NameBValue
</pre>
<p>Into</p>

<pre>  opt_a =&gt; bar
  opt_b =&gt; baz
  modules =&gt; {
    NameA =&gt; NameAValue
    NameB =&gt; NameBValue
  }
</pre>
<p>This is a useful approach used all over import and functional style interfaces due to explicit configuration being needed only on rare occasions.</p> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentnl@cpan.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
