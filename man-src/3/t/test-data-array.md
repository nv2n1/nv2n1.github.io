---
title: "Test::Data::Array(3)"
name: "test-data-array"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-data-array/"
description: "Test::Data::Array – test functions for array variables"
---

<p>Test::Data::Array -- test functions for array variables</p> <h2>SYNOPSIS</h2>
<pre><code>use Test::Data qw(Array);</code></pre><h2>DESCRIPTION</h2> <h3>Functions</h3>
<dl> 
<dt>array_any_ok( ITEM, ARRAY [, NAME] )</dt> 
<dd>Ok if any element of ARRAY is ITEM.</dd> 
<dt>array_none_ok( ITEM, ARRAY [, NAME] )</dt> 
<dd>Ok if no element of ARRAY is ITEM.</dd> 
<dt>array_once_ok( ITEM, ARRAY [, NAME] )</dt> 
<dd>Ok if only one element of ARRAY is ITEM.</dd> 
<dt>array_multiple_ok( ITEM, ARRAY [, NAME] )</dt> 
<dd>Ok if more than one element of ARRAY is ITEM.</dd> 
<dt>array_max_ok( NUMBER, ARRAY [, NAME] )</dt> 
<dd>Ok if all elements of ARRAY are numerically less than or equal to NUMBER.</dd> 
<dt>array_min_ok( NUMBER, ARRAY [, NAME] )</dt> 
<dd>Ok if all elements of ARRAY are numerically greater than or equal to NUMBER.</dd> 
<dt>array_maxstr_ok( ITEM, ARRAY [, NAME] )</dt> 
<dd>Ok if all elements of ARRAY are asciibetically less than or equal to MAX.</dd> 
<dt>array_minstr_ok( ITEM, ARRAY [, NAME] )</dt> 
<dd>Ok if all elements of ARRAY are asciibetically greater than or equal to MAX.</dd> 
<dt>array_sum_ok( SUM, ARRAY [, NAME] )</dt> 
<dd>Ok if the numerical sum of ARRAY is SUM.</dd> 
<dt>array_empty_ok( ARRAY [, NAME] )</dt> 
<dd>Ok if the array contains no elements.</dd> 
<dt>array_length_ok( ARRAY, LENGTH [, NAME] )</dt> 
<dd>Ok if the array contains LENGTH number of elements.</dd> 
<dt>array_sortedstr_ascending_ok( ARRAY, [, NAME] )</dt> 
<dd>Ok if each succeeding element is asciibetically greater than or equal to the one before.</dd> 
<dt>array_sortedstr_descending_ok( ARRAY, [, NAME] )</dt> 
<dd>Ok if each succeeding element is asciibetically less than or equal to the one before.</dd> 
<dt>array_sorted_ascending_ok( ARRAY, [, NAME] )</dt> 
<dd>Ok if each succeeding element is numerically greater than or equal to the one before.</dd> 
<dt>array_sorted_descending_ok( ARRAY, [, NAME] )</dt> 
<dd>Ok if each succeeding element is numerically less than or equal to the one before.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Test::Data, Test::Data::Scalar, Test::Data::Function, Test::Data::Hash, Test::Builder</p> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in Github:</p>

<pre>        https://github.com/briandfoy/test-data
</pre> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002-2025, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
