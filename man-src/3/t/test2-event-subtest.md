---
title: "Test2::Event::Subtest(3)"
name: "test2-event-subtest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-event-subtest/"
description: "Test2::Event::Subtest – Event for subtest types"
---

<p>Test2::Event::Subtest – Event for subtest types</p> <h2>DESCRIPTION</h2>
<p>This class represents a subtest. This class is a subclass of Test2::Event::Ok.</p> <h2>ACCESSORS</h2>
<p>This class inherits from Test2::Event::Ok.</p>
<dl> 
<dt>$arrayref = $e-&gt;subevents</dt> 
<dd>Returns the arrayref containing all the events from the subtest</dd> 
<dt>$bool = $e-&gt;buffered</dt> 
<dd>True if the subtest is buffered, that is all subevents render at once. If this is false it means all subevents render as they are produced.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
