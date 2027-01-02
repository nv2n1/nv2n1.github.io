---
title: "re::engine::RE2(3)"
name: "re-engine-re2"
section: "3"
letter: "r"
url: "/docs/linux/man/3-re-engine-re2/"
description: "re::engine::RE2 – RE2 regex engine"
---

<p>re::engine::RE2 – RE2 regex engine</p> <h2>SYNOPSIS</h2>
<pre><code>    use re::engine::RE2;
    if ("Hello, world" =~ /Hello, (world)/) {
        print "Greetings, $1!";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module replaces perl's regex engine in a given lexical scope with RE2.</p>
<p>RE2 is a primarily DFA based regexp engine from Google that is very fast at matching large amounts of text. However it does not support look behind and some other Perl regular expression features. See RE2's website &lt;http://code.google.com/p/re2&gt; for more information.</p>
<p>Fallback to normal Perl regexp is implemented by this module. If RE2 is unable to compile a regexp it will use Perl instead, therefore features not implemented by RE2 don't suddenly stop working, they will just use Perl's regexp implementation.</p> <h2>METHODS</h2>
<p>To access extra functionality of RE2 methods can be called on a compiled regular expression (i.e. a &quot;qr//&quot;).</p>
<ul> <li>&quot;possible_match_range([length = 10])&quot; <p>Returns an array of two strings: where the expression will start matching and just after where it will finish matching. See RE2's documentation on PossibleMatchRange for further details.</p> <p>Example:</p>  <pre>    my($min, $max) = qr/^(a|b)/-&gt;possible_match_range;
    is $min, 'a';
    is $max, 'c';'
    </pre> </li> <li>named_captures() <p>Returns a hash of the name captures and index.</p> <p>Example:</p>  <pre>    my $named_captures = qr/(?P&lt;a&gt;\w+) (?P&lt;d&gt;\w+)/-&gt;named_captures;
    is $named_captures-&gt;{a}, 1;
    is $named_captures-&gt;{d}, 2;
    </pre> </li> <li>number_of_capture_groups() <p>Return number of capture groups</p> <p>Example:</p>  <pre>    my $captures = qr/(Hello), (world)/-&gt;number_of_capture_groups;
    is $captures, 2;
    </pre> </li>
</ul> <h2>PRAGMA OPTIONS</h2>
<p>Various options can be set by providing options to the &quot;use&quot; line. These will be pragma scoped.</p>
<ul> <li>&quot;-max_mem =&gt; 1&lt;&lt;24&quot; <p>Configure RE2's memory limit.</p> </li> <li>&quot;-strict =&gt; 1&quot; <p>Be strict, i.e. don't allow regexps that are not supported by RE2.</p> </li> <li>&quot;-longest_match =&gt; 1&quot; <p>Match on the longest match in alternations. For example with this option set matching &quot;abc&quot; against &quot;(a|abc)&quot; will match &quot;abc&quot;, without depending on order.</p> </li> <li>&quot;-never_nl =&gt; 1&quot; <p>Never match a newline (&quot;\n&quot;) even if the provided regexp contains it.</p> </li>
</ul> <h2>PERFORMANCE</h2>
<p>Performance is really the primary reason for using RE2, so here's some benchmarks. Like any benchmark take them with a pinch of salt.</p> <h3>Simple matching</h3>
<pre>  my $foo = &quot;foo bar baz&quot;;
  $foo =~ /foo/;
  $foo =~ /foox/;
</pre>
<p>On this very simple match RE2 is actually slower:</p>

<pre>           Rate  re2   re
  re2  674634/s   -- -76%
  re  2765739/s 310%   --
</pre> <h3>URL matching</h3>
<p>Matching &quot;m{([a-zA-Z][a-zA-Z0-9]*)://([^ /]+)(/[^ ]*)?|([^ @]+)@([^ @]+)}&quot; against a several KB file:</p>

<pre>        Rate    re   re2
  re  35.2/s    --  -99%
  re2 2511/s 7037%    --
</pre> <h3>Many alternatives</h3>
<p>Matching a string against a regexp with 17,576 alternatives (&quot;aaa .. zzz&quot;).</p>
<p>This uses trie matching on Perl (obviously RE2 does similar by default).</p>

<pre>  $ perl misc/altern.pl
          Rate   re  re2
  re   52631/s   -- -91%
  re2 554938/s 954%   --
</pre> <h2>NOTES</h2>
<ul> <li>No support for &quot;m//x&quot; <p>The &quot;/x&quot; modifier is not supported. (There's no particular reason for this, just RE2 itself doesn't support it). Fallback to Perl regexp will happen automatically if &quot;//x&quot; is used.</p> </li> <li>&quot;re2/dfa.cc:447: DFA out of memory: prog size xxx mem yyy&quot; <p>If you attempt to compile a really large regular expression you may get this error. RE2 has an internal limit on memory consumption for the DFA state tables. By default this is 8 MiB.</p> <p>If you need to increase this size then use the max_mem parameter:</p>  <pre>  use re::engine::RE2 -max_mem =&gt; 8&lt;&lt;23; # 64MiB
    </pre> </li> <li>How do I tell if RE2 will be used? <p>See if your regexp is matching quickly or slowly ;).</p> <p>Alternatively normal OO concepts apply and you may examine the object returned by &quot;qr//&quot;:</p>  <pre>  use re::engine::RE2;
  ok qr/foo/-&gt;isa(&quot;re::engine::RE2&quot;);
  # Perl Regexp used instead
  ok not qr/(?&lt;=foo)bar/-&gt;isa(&quot;re::engine::RE2&quot;);
    </pre> <p>If you wish to force RE2, use the &quot;-strict&quot; option.</p> </li>
</ul> <h2>BUGS</h2>
<p>Known issues:</p>
<ul> <li>Unicode handling <p>Currently the Unicode handling of re::engine::RE2 does not fully match Perl's behaviour.</p> <p>The UTF-8 flag of the regexp currently determines how the string is matched. This is obviously broken, so will be fixed at some point.</p> </li> <li>Final newline matching differs to Perl  <pre>  &quot;\n&quot; =~ /$/
    </pre> <p>The above is true in Perl, false in RE2. To work around the issue you can write &quot;\n?\z&quot; when you mean Perl's &quot;$&quot;.</p> </li>
</ul>
<p>Please report bugs or provide patches at &lt;https://github.com/dgl/re-engine-RE2&gt;.</p> <h2>AUTHORS</h2>
<p>David Leadbeater &lt;dgl[at]dgl[dot]cx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2010 David Leadbeater.</p>
<p>Based on re::engine::PCRE:</p>
<p>Copyright 2007 Ævar Arnfjörð Bjarmason.</p>
<p>The original version was copyright 2006 Audrey Tang &lt;cpan@audreyt.org&gt; and Yves Orton.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>(However the bundled copy of RE2 has a different copyright owner and is under a BSD-like license, see <i>re2/LICENSE</i>.)</p>
