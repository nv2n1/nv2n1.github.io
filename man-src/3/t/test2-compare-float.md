---
title: "Test2::Compare::Float(3)"
name: "test2-compare-float"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-compare-float/"
description: "Test2::Compare::Float – Compare two values as numbers with tolerance."
---

<p>Test2::Compare::Float – Compare two values as numbers with tolerance.</p> <h2>DESCRIPTION</h2>
<p>This is used to compare two numbers. You can also check that two numbers are not the same.</p>
<p>This is similar to Test2::Compare::Number, with extra checks to work around floating point representation issues.</p>
<p>The optional 'tolerance' parameter controls how close the two numbers must be to be considered equal. Tolerance defaults to 1e-08.</p>
<p><b>Note</b>: This will fail if the received value is undefined. It must be a number.</p>
<p><b>Note</b>: This will fail if the comparison generates a non-numeric value warning (which will not be shown). This is because it must get a number. The warning is not shown as it will report to a useless line and filename. However, the test diagnostics show both values.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Suite can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Andrew Grangaard &lt;spazm@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
