---
title: "Text::MeCab::Node(3)"
name: "text-mecab-node"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-mecab-node/"
description: "Text::MeCab::Node – MeCab Node Object"
---

<p>Text::MeCab::Node – MeCab Node Object</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::MeCab;
  my $mecab = Text::MeCab-&gt;new();
  my $node  = $mecab-&gt;parse($text);
  $node-&gt;id;
  $node-&gt;surface;
  $node-&gt;length;
  $node-&gt;rlength;
  $node-&gt;feature;
  $node-&gt;next;
  $node-&gt;prev;
  $node-&gt;rcattr;
  $node-&gt;lcattr;
  $node-&gt;stat;
  $node-&gt;isbest;
  $node-&gt;alpha;
  $node-&gt;beta;
  $node-&gt;prob;
  $node-&gt;wcost;
  $node-&gt;cost;
  $node-&gt;format($mecab);</code></pre><h2>DESCRIPTION</h2>
<p>Text::MeCab::Node encapsulates the mecab node structure returned by parsing some text.</p> <h2>METHODS</h2> <h3>format($mecab)</h3>
<p>Given a mecab instance, formats the node as specified by the option arguments (e.g. --node-format)</p> <h2>SEE ALSO</h2>
<p>Text::MeCab</p>
