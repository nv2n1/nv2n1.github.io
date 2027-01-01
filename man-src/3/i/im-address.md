---
title: "IM::Address(3)"
name: "im-address"
section: "3"
letter: "i"
url: "/docs/linux/man/3-im-address/"
description: "IM::Address – RFC822 style address parser"
---

<p>IM::Address – RFC822 style address parser</p> <h2>SYNOPSIS</h2>
<pre><code> use IM::Address;
 $pure_address_portion = &amp;extract_addr($address_with_comment);
 $replaced_address = &amp;replace_addr($original_address_with_comment,
     $pure_notation_of_old_address, $pure_notation_of_new_address);
 ($first, $rest) = &amp;fetch_addr($address_list, $pure_address_flag);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>IM::Address</i> module is a parser for RFC822 style address.</p>
<p>This modules is provided by IM (Internet Message).</p> <h2>EXAMPLES</h2>
<pre> $a = &quot;Motonori Nakamura &lt;motonori\@econ.kyoto-u.ac.jp&gt;&quot;;
 &amp;extract_addr($a) returns &quot;motonori@econ.kyoto-u.ac.jp&quot;.
 $a = &quot;Motonori Nakamura &lt;motonori\@econ.kyoto-u.ac.jp&gt;&quot;;
 $b = &quot;motonori\@econ.kyoto-u.ac.jp&quot;;
 $c = &quot;motonori\@wide.ad.jp&quot;;
 &amp;replace_addr($a, $b, $c) returns &quot;Motonori Nakamura &lt;motonori@wide.ad.jp&gt;&quot;.
 $a = &quot;kazu, nom, motonori&quot;;
 &amp;fetch_addr($a, 0) returns (&quot;kazu&quot;, &quot; nom, motonori&quot;).
</pre> <h2>COPYRIGHT</h2>
<p>IM (Internet Message) is copyrighted by IM developing team. You can redistribute it and/or modify it under the modified BSD license. See the copyright file for more details.</p>
