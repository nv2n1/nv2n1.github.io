---
title: "Test::Data::Hash(3)"
name: "test-data-hash"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-data-hash/"
description: "Test::Data::Hash – test functions for hash variables"
---

<p>Test::Data::Hash -- test functions for hash variables</p> <h2>SYNOPSIS</h2>
<pre><code>        use Test::Data qw(Hash);</code></pre><h2>DESCRIPTION</h2>
<p>This modules provides a collection of test utilities for hash variables. Load the module through Test::Data.</p> <h3>Functions</h3>
<dl> 
<dt>exists_ok( KEY, HASH [, NAME] )</dt> 
<dd>Ok if the value for KEY in HASH exists. The function does not create KEY in HASH.</dd> 
<dt>not_exists_ok( KEY, HASH [, NAME] )</dt> 
<dd>Ok if the value for KEY in HASH does not exist. The function does not create KEY in HASH.</dd> 
<dt>hash_value_defined_ok( KEY, HASH [, NAME] )</dt> 
<dd>Ok if the value for KEY in HASH is defined. The function does not create KEY in HASH.</dd> 
<dt>hash_value_undef_ok( KEY, HASH [, NAME] )</dt> 
<dd>Ok if the value for KEY in HASH is undefined. The function does not create KEY in HASH.</dd> 
<dt>hash_value_true_ok( KEY, HASH [, NAME] )</dt> 
<dd>Ok if the value for KEY in HASH is true. The function does not create KEY in HASH.</dd> 
<dt>hash_value_false_ok( KEY, HASH [, NAME] )</dt> 
<dd>Ok if the value for KEY in HASH is false. The function does not create KEY in HASH.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Test::Data, Test::Data::Array, Test::Data::Function, Test::Data::Scalar, Test::Builder</p> <h2>SOURCE AVAILABILITY</h2>
<p>This source is in Github:</p>

<pre>        https://github.com/briandfoy/test-data
</pre> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2002-2025, brian d foy &lt;briandfoy@pobox.com&gt;. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
