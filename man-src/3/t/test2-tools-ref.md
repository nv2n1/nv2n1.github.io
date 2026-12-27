---
title: "Test2::Tools::Ref(3)"
name: "test2-tools-ref"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-ref/"
description: "Test2::Tools::Ref – Tools for validating references."
---

<p>Test2::Tools::Ref – Tools for validating references.</p> <h2>DESCRIPTION</h2>
<p>This module contains tools that allow you to verify that something is a ref. It also has tools to check if two refs are the same exact ref, or different. None of the functions in this module do deep comparisons.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Test2::Tools::Ref;
    # Ensure something is a ref.
    ref_ok($ref);
    # Check that $ref is a HASH reference
    ref_ok($ref, 'HASH', 'Must be a hash')
    ref_is($refa, $refb, "Same exact reference");
    ref_is_not($refa, $refb, "Not the same exact reference");</code></pre><h2>EXPORTS</h2>
<p>All subs are exported by default.</p>
<dl> 
<dt>ref_ok($thing)</dt> 
 
<dt>ref_ok($thing, $type)</dt> 
 
<dt>ref_ok($thing, $type, $name)</dt> 
<dd>This checks that $thing is a reference. If $type is specified then it will check that $thing is that type of reference.</dd> 
<dt>ref_is($ref1, $ref2, $name)</dt> 
<dd>Verify that two references are the exact same reference.</dd> 
<dt>ref_is_not($ref1, $ref2, $name)</dt> 
<dd>Verify that two references are not the exact same reference.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
