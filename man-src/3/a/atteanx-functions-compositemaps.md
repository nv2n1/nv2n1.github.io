---
title: "AtteanX::Functions::CompositeMaps(3)"
name: "atteanx-functions-compositemaps"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atteanx-functions-compositemaps/"
description: "AtteanX::Functions::CompositeMaps – Functions and aggregates to work with composite maps"
---

<p>AtteanX::Functions::CompositeMaps – Functions and aggregates to work with composite maps</p> <h2>VERSION</h2>
<p>This document describes AtteanX::Functions::CompositeMaps version 0.032</p> <h2>SYNOPSIS</h2>
<pre><code>  use v5.14;
  use Attean;</code></pre><h2>DESCRIPTION</h2>
<p>This is a utility package that defines functions and aggregates to work with composite map datatypes.</p>
<dl> 
<dt>lex_to_map($literal)</dt> 
<dd>Parses $literal as a cdt:Map value and returns a hash of stringified keys and term object values. Use &quot;lex_to_maplist&quot; to get a list of key-value pairs in which the keys are also term objects.</dd> 
<dt>map_to_lex(@terms)</dt> 
 
<dt>mapCreate(@list)</dt> 
 
<dt>is_valid_map_key( $value )</dt> 
<dd>Returns true if $value is a valid map key (is an IRI or a literal), false otherwise.</dd> 
<dt>&quot;mapGet($list, $key)&quot;</dt> 
 
<dt>mapKeys($map)</dt> 
 
<dt>map_key_to_term( @keys )</dt> 
<dd>Converts each argument from the stringified version of map keys used as hash keys to a list of term objects.</dd> 
<dt>lex_to_maplist()</dt> 
<dd>Parses $literal as a cdt:Map value and returns a (flattened) list of key-value pairs of term values.</dd> 
<dt>&quot;mapPut($map, $key, $value)&quot;</dt> 
 
<dt>&quot;mapRemove($map, $key)&quot;</dt> 
 
<dt>mapSize($list)</dt> 
 
<dt>&quot;mapContains($map, $term)&quot;</dt> 
 
<dt>&quot;mapMerge($map1, $map2)&quot;</dt> 
 
<dt>mapCreate_agg_start()</dt> 
 
<dt>&quot;mapCreate_agg_process($thunk, $key, $value)&quot;</dt> 
 
<dt>mapCreate_agg_finalize($thunk)</dt> 
 
<dt>register()</dt> 

</dl> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to through the GitHub web interface at &lt;https://github.com/kasei/attean/issues&gt;.</p>  <h2>AUTHOR</h2>
<p>Gregory Todd Williams &quot;&lt;gwilliams@cpan.org&gt;&quot;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014--2022 Gregory Todd Williams. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
