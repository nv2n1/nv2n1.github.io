---
title: "AtteanX::Functions::CompositeLists(3)"
name: "atteanx-functions-compositelists"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-functions-compositelists/"
description: "AtteanX::Functions::CompositeLists – Functions and aggregates to work with composite lists"
---

<p>AtteanX::Functions::CompositeLists – Functions and aggregates to work with composite lists</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Functions::CompositeLists version 0.035</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility package that defines functions and aggregates to work with composite list datatypes.</p>
<dl> 
<dt>lex_to_list($literal)</dt> 
 
<dt>list_to_lex(@terms)</dt> 
 
<dt>&quot;stringSplit($string, $pattern)&quot;</dt> 
 
<dt>listCreate(@list)</dt> 
 
<dt>&quot;ctGet($ct, $key)&quot;</dt> 
 
<dt>&quot;listGet($list, $pos)&quot;</dt> 
 
<dt>&quot;listSubseq($list, $pos, $len)&quot;</dt> 
 
<dt>listConcat(@lists)</dt> 
 
<dt>&quot;listReverse($list, $pos)&quot;</dt> 
 
<dt>&quot;listHead($list, $pos)&quot;</dt> 
 
<dt>&quot;listTail($list, $pos)&quot;</dt> 
 
<dt>&quot;listContains($list, $term)&quot;</dt> 
 
<dt>&quot;listContainsTerm($list, $term)&quot;</dt> 
 
<dt>ctSize($ct)</dt> 
 
<dt>listSize($list)</dt> 
 
<dt>&quot;sequence($start, $end)&quot;</dt> 
 
<dt>&quot;zip($list, $list)&quot;</dt> 
 
<dt>listCreate_agg_start()</dt> 
 
<dt>&quot;listCreate_agg_process($thunk, $term)&quot;</dt> 
 
<dt>listCreate_agg_finalize($thunk)</dt> 
 
<dt>list_from_head($head)</dt> 
 
<dt>&quot;rewrite_lexical( $literal, \%bnode_map, $parse_id )&quot;</dt> 
 
<dt>register()</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
