---
title: "Test::Data::Scalar(3)"
name: "test-data-scalar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-data-scalar/"
description: "Test::Data::Scalar – test functions for scalar variables"
---

<p>Test::Data::Scalar -- test functions for scalar variables</p> <h2>SYNOPSIS</h2>
<pre><code>        use Test::Data qw(Scalar);</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides a collection of test utilities for scalar variables. Load the module through Test::Data.</p> <h3>Functions</h3>
<dl> 
<dt>blessed_ok( SCALAR )</dt> 
<dd>Ok if the SCALAR is a blessed reference.</dd> 
<dt>defined_ok( SCALAR )</dt> 
<dd>Ok if the SCALAR is defined.</dd> 
<dt>undef_ok( SCALAR )</dt> 
<dd>Ok if the SCALAR is undefined.</dd> 
<dt>dualvar_ok( SCALAR )</dt> 
<dd>Ok if the scalar is a dualvar. <p>How do I test this?</p> </dd> 
<dt>greater_than( SCALAR, BOUND )</dt> 
<dd>Ok if the SCALAR is numerically greater than BOUND.</dd> 
<dt>length_ok( SCALAR, LENGTH )</dt> 
<dd>Ok if the length of SCALAR is LENGTH.</dd> 
<dt>less_than( SCALAR, BOUND )</dt> 
<dd>Ok if the SCALAR is numerically less than BOUND.</dd> 
<dt>maxlength_ok( SCALAR, LENGTH )</dt> 
<dd>Ok is the length of SCALAR is less than or equal to LENGTH.</dd> 
<dt>minlength_ok( SCALAR, LENGTH )</dt> 
<dd>Ok is the length of SCALAR is greater than or equal to LENGTH.</dd> 
<dt>number_ok( SCALAR )</dt> 
<dd>Ok if the SCALAR is a number ( or a string that represents a number ). <p>At the moment, a number is just a string of digits. This needs work.</p> </dd> 
<dt>number_between_ok( SCALAR, LOWER, UPPER )</dt> 
<dd>Ok if the number in SCALAR sorts between the number in LOWER and the number in UPPER, numerically. <p>If you put something that isn't a number into UPPER or LOWER, Perl will try to make it into a number and you may get unexpected results.</p> </dd> 
<dt>string_between_ok( SCALAR, LOWER, UPPER )</dt> 
<dd>Ok if the string in SCALAR sorts between the string in LOWER and the string in UPPER, ASCII-betically.</dd> 
<dt>readonly_ok( SCALAR )</dt> 
<dd>Ok is the SCALAR is read-only.</dd> 
<dt>ref_ok( SCALAR )</dt> 
<dd>Ok if the SCALAR is a reference.</dd> 
<dt>ref_type_ok( REF1, REF2 )</dt> 
<dd>Ok if REF1 is the same reference type as REF2.</dd> 
<dt>strong_ok( SCALAR )</dt> 
<dd>Ok is the SCALAR is not a weak reference.</dd> 
<dt>tainted_ok( SCALAR )</dt> 
<dd>Ok is the SCALAR is tainted. <p>(Tainted values may seem like a not-Ok thing, but remember, when you use taint checking, you want Perl to taint data, so you should have a test to make sure it happens.)</p> </dd> 
<dt>untainted_ok( SCALAR )</dt> 
<dd>Ok if the SCALAR is not tainted.</dd> 
<dt>weak_ok( SCALAR )</dt> 
<dd>Ok if the SCALAR is a weak reference.</dd>
</dl> <h2>TO DO</h2>
<p>* add is_a_filehandle test</p>
<p>* add is_vstring test</p> <h2>SEE ALSO</h2>
<p>Scalar::Util, Test::Data, Test::Data::Array, Test::Data::Function, Test::Data::Hash, Test::Builder</p> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in Github:</p>

<pre>        https://github.com/briandfoy/test-data
</pre> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002-2025, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
