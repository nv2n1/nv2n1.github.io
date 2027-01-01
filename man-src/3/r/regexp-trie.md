---
title: "Regexp::Trie(3)"
name: "regexp-trie"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-trie/"
description: "Regexp::Trie – builds trie-ized regexp"
---

<p>Regexp::Trie – builds trie-ized regexp</p> <h2>SYNOPSIS</h2>
<pre><code>  use Regexp::Trie;
  my $rt = Regexp::Trie-&gt;new;
  for (qw/foobar fooxar foozap fooza/){
    $rt-&gt;add($_);
  }
  print $rt-&gt;regexp, "\n" # (?-xism:foo(?:bar|xar|zap?))</code></pre><h2>DESCRIPTION</h2>
<p>This module is a faster but simpler version of Regexp::Assemble or Regexp::Optimizer. It builds a trie-ized regexp as above.</p>
<p>This module is faster than Regexp::Assemble but you can only add literals. &quot;a+b&quot; is treated as &quot;a\+b&quot;, not &quot;more than one a's followed by b&quot;.</p>
<p>I wrote this module because I needed something faster than Regexp::Assemble and Regexp::Optimizer. If you need more minute control, use those instead.</p> <h2>TIPS</h2>
<p>See t/dict2rx.pl to find how to convert a big dictionary into a single regexp that can be later loaded as:</p>

<pre>  my $rx = do 'dict.rx';
</pre> <h3>EXPORT</h3>
<p>None.</p> <h2>SEE ALSO</h2>
<p>Regexp::Optimizer, Regexp::Assemble, Regex::PreSuf</p> <h2>AUTHOR</h2>
<p>Dan Kogai, &lt;dankogai@dan.co.jp&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2006 by Dan Kogai</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.8 or, at your option, any later version of Perl 5 you may have available.</p>
