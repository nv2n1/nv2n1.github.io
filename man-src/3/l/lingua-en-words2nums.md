---
title: "Lingua::EN::Words2Nums(3)"
name: "lingua-en-words2nums"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-en-words2nums/"
description: "Lingua::EN::Words2Nums – convert English text to numbers"
---

<p>Lingua::EN::Words2Nums – convert English text to numbers</p> <h2>SYNOPSIS</h2>
<pre><code> use Lingua::EN::Words2Nums;
 $num=words2nums("two thousand and one");
 $num=words2nums("twenty-second");
 $num=words2nums("15 billion, 6 million, and ninteen");</code></pre><h2>DESCRIPTION</h2>
<p>This module converts English text into numbers. It supports both ordinal and cardinal numbers, negative numbers, and very large numbers.</p>
<p>The main subroutine, which is exported by default, is <b>words2nums()</b>. This subroutine, when fed a string, will attempt to convert it into a number. If it succeeds, the number will be returned. If it fails, it returns undef.</p> <h2>VARIABLES</h2>
<p>There are a number of variables that can be used to tweak the behavior of this module. For example, debugging can be be enabled by setting $Lingua::EN::Words2Nums::debug=1</p>
<dl> 
<dt>$Lingua::EN::Words2Nums::debug</dt> 
<dd>Default: 0. If set to a true value, outputs on standard error some useful messages if parsing fails for some reason.</dd> 
<dt>$Lingua::EN::Words2Nums::billion</dt> 
<dd>Default: 10 ** 9. This is the number that will be returned for &quot;one billion&quot;. It defaults to the American version; the English will want to set it to 10 ** 12. Setting this number automatically changes all the larger numbers (trillion, quadrillion, etc) to match.</dd>
</dl> <h2>NOTES</h2>
<p>It does not understand decimals or fractions, yet.</p>
<p>Scores are supported, eg: &quot;four score and ten&quot;. So are dozens. So is a baker's dozen. And a gross.</p>
<p>Various mispellings of numbers are understood.</p>
<p>While it handles googol correctly, googolplex is too large to fit in perl's standard scalar type, and &quot;inf&quot; will be returned.</p> <h2>AUTHOR</h2>
<p>Copyright 2001-2003 Joey Hess &lt;joey@kitenet.net&gt;</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
