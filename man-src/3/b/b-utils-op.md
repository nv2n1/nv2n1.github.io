---
title: "B::Utils::OP(3)"
name: "b-utils-op"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-utils-op/"
description: "B::Utils::OP – op related utility functions for perl"
---

<p>B::Utils::OP – op related utility functions for perl</p> <h2>VERSION</h2>
<p>version 0.27</p> <h2>SYNOPSIS</h2>
<pre><code>  use B::Utils::OP qw(parent_op return_op);
  sub foo {
    my $pop = parent_op(0);
    my $rop = return_op(0);
  }</code></pre><h2>DESCRIPTION</h2>
<pre>  sub foo {
    dothis(1);
    find_things();
    return;
  }
</pre>
<p>has the following optree:</p>

<pre> d  &lt;1&gt; leavesub[1 ref] K/REFC,1 -&gt;(end)
 -     &lt;@&gt; lineseq KP -&gt;d
 1        &lt;;&gt; nextstate(main -371 bah.pl:8) v/2 -&gt;2
 5        &lt;1&gt; entersub[t2] vKS/TARG,3 -&gt;6
 -           &lt;1&gt; ex-list K -&gt;5
 2              &lt;0&gt; pushmark s -&gt;3
 3              &lt;$&gt; const[IV 1] sM -&gt;4
 -              &lt;1&gt; ex-rv2cv sK/3 -&gt;-
 4                 &lt;#&gt; gv[*dothis] s -&gt;5
 6        &lt;;&gt; nextstate(main -371 bah.pl:9) v/2 -&gt;7
 9        &lt;1&gt; entersub[t4] vKS/TARG,3 -&gt;a
 -           &lt;1&gt; ex-list K -&gt;9
 7              &lt;0&gt; pushmark s -&gt;8
 -              &lt;1&gt; ex-rv2cv sK/3 -&gt;-
 8                 &lt;#&gt; gv[*find_things] s/EARLYCV -&gt;9
 a        &lt;;&gt; nextstate(main -371 bah.pl:10) v/2 -&gt;b
 c        &lt;@&gt; return K -&gt;d
 b           &lt;0&gt; pushmark s -&gt;c
</pre>
<p>The &quot;find_things&quot; in &quot;foo&quot; is called in the &quot;entersub&quot; in #9. If you call &quot;parent_op&quot; function with level 0, you get the &quot;nextstate&quot; op that is before the entersub, which is #6. And &quot;return_op&quot; gives you the next op that the caller is returning to, in this case, the &quot;nextstate&quot; in #a.</p> <h3>EXPORTED PERL FUNCTIONS</h3>
<dl> 
<dt>parent_op($lv)</dt> 
<dd>In runtime, returns the B::OP object whose next is the &quot;entersub&quot; of the current context up level $lv</dd> 
<dt>return_op($lv)</dt> 
<dd>In runtime, returns the B::OP object that the current context is returning to at level $lv</dd>
</dl> <h3>B::CV METHODS</h3>
<dl> 
<dt>$cv-&gt;NEW_with_start($root, $start)</dt> 
<dd>Clone the $cv but with different $root and $start</dd>
</dl> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008 by Chia-liang Kao</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
