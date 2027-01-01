---
title: "Data::Dumper::Concise(3)"
name: "data-dumper-concise"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-dumper-concise/"
description: "Data::Dumper::Concise – Less indentation and newlines plus sub deparsing"
---

<p>Data::Dumper::Concise – Less indentation and newlines plus sub deparsing</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Dumper::Concise;
  warn Dumper($var);</code></pre><p>is equivalent to:</p><pre><code>  use Data::Dumper;
  {
    local $Data::Dumper::Terse = 1;
    local $Data::Dumper::Indent = 1;
    local $Data::Dumper::Useqq = 1;
    local $Data::Dumper::Deparse = 1;
    local $Data::Dumper::Quotekeys = 0;
    local $Data::Dumper::Sortkeys = 1;
    local $Data::Dumper::Trailingcomma = 1;
    warn Dumper($var);
  }</code></pre><p>So for the structure:</p><pre><code>  { foo =&gt; "bar\nbaz", quux =&gt; sub { "fleem" } };</code></pre><p>Data::Dumper::Concise will give you:</p><pre><code>  {
    foo =&gt; "bar\nbaz",
    quux =&gt; sub {
        use warnings;
        use strict 'refs';
        'fleem';
    },
  }</code></pre><p>instead of the default Data::Dumper output:</p><pre><code>  $VAR1 = {
   'quux' =&gt; sub { "DUMMY" },
   'foo' =&gt; 'bar
  baz'
  };
(note the tab indentation, oh joy ...)
(The trailing comma on the last element of an array or hash is enabled by a new feature in Data::Dumper version 2.159, which was first released in Perl 5.24. Using Data::Dumper::Concise with an older version of Data::Dumper will still work, but you won't get those commas.)</code></pre><p>If you need to get the underlying Dumper object just call "DumperObject".</p><p>Also try out "DumperF" which takes a "CodeRef" as the first argument to format the output. For example:</p><pre><code>  use Data::Dumper::Concise;
  warn DumperF { "result: $_[0] result2: $_[1]" } $foo, $bar;</code></pre><p>Which is the same as:</p><pre><code>  warn 'result: ' . Dumper($foo) . ' result2: ' . Dumper($bar);</code></pre><h2>DESCRIPTION</h2>
<p>This module always exports a single function, Dumper, which can be called with an array of values to dump those values.</p>
<p>It exists, fundamentally, as a convenient way to reproduce a set of Dumper options that we've found ourselves using across large numbers of applications, primarily for debugging output.</p>
<p>The principle guiding theme is &quot;all the concision you can get while still having a useful dump and not doing anything cleverer than setting Data::Dumper options&quot; - it's been pointed out to us that Data::Dump::Streamer can produce shorter output with less lines of code. We know. This is simpler and we've never seen it segfault. But for complex/weird structures, it generally rocks. You should use it as well, when Concise is underkill. We do.</p>
<p>Why is deparsing on when the aim is concision? Because you often want to know what subroutine refs you have when debugging and because if you were planning to eval this back in you probably wanted to remove subrefs first and add them back in a custom way anyway. Note that this -does- force using the pure perl Dumper rather than the XS one, but I've never in my life seen Data::Dumper show up in a profile so &quot;who cares?&quot;.</p> <h2>BUT BUT BUT ...</h2>
<p>Yes, we know. Consider this module in the ::Tiny spirit and feel free to write a Data::Dumper::Concise::ButWithExtraTwiddlyBits if it makes you happy. Then tell us so we can add it to the see also section.</p> <h2>SUGARY SYNTAX</h2>
<p>This package also provides:</p>
<p>Data::Dumper::Concise::Sugar - provides Dwarn and DwarnS convenience functions</p>
<p>Devel::Dwarn - shorter form for Data::Dumper::Concise::Sugar</p> <h2>SEE ALSO</h2>
<p>We use for some purposes, and dearly love, the following alternatives:</p>
<p>Data::Dump - prettiness oriented but not amazingly configurable</p>
<p>Data::Dump::Streamer - brilliant. beautiful. insane. extensive. excessive. try it.</p>
<p>JSON::XS - no, really. If it's just plain data, JSON is a great option.</p> <h2>AUTHOR</h2>
<p>mst - Matt S. Trout &lt;mst@shadowcat.co.uk&gt;</p> <h2>CONTRIBUTORS</h2>
<p>frew - Arthur Axel &quot;fREW&quot; Schmidt &lt;frioux@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2010 the Data::Dumper::Concise &quot;AUTHOR&quot; and &quot;CONTRIBUTORS&quot; as listed above.</p> <h2>LICENSE</h2>
<p>This library is free software and may be distributed under the same terms as perl itself.</p>
