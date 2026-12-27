---
title: "Test2::Compare::Meta(3)"
name: "test2-compare-meta"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-meta/"
description: "Test2::Compare::Meta – Check library for meta-checks"
---

<p>Test2::Compare::Meta – Check library for meta-checks</p> <h2>DESCRIPTION</h2>
<p>Sometimes in a deep comparison you want to run extra checks against an item down the chain. This library allows you to write a check that verifies several attributes of an item.</p> <h2>DEFINED CHECKS</h2>
<dl> 
<dt>blessed</dt> 
<dd>Lets you check that an item is blessed, and that it is blessed into the expected class.</dd> 
<dt>reftype</dt> 
<dd>Lets you check the reftype of the item.</dd> 
<dt>isa</dt> 
<dd>Lets you check if the item is an instance of the expected class.</dd> 
<dt>this</dt> 
<dd>Lets you check the item itself.</dd> 
<dt>size</dt> 
<dd>Lets you check the size of the item. For an arrayref this is the number of elements. For a hashref this is the number of keys. For everything else this is undef.</dd>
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
