---
title: "Test2::Manual::Anatomy::API(3)"
name: "test2-manual-anatomy-api"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-manual-anatomy-api/"
description: "Test2::Manual::Anatomy::API – Internals documentation for the API."
---

<p>Test2::Manual::Anatomy::API – Internals documentation for the API.</p> <h2>DESCRIPTION</h2>
<p>This document covers some of the internals of Test2::API.</p> <h2>IMPLEMENTATION DETAILS</h2> <h3>Test2::API</h3>
<p>Test2::API provides a functional interface to any test2 global state. This API should be preserved regardless of internal details of how and where the global state is stored.</p>
<p>This module itself does not store any state (with a few minor exceptions) but instead relies on Test2::API::Instance to store state. This module is really intended to be the layer between the consumer and the implementation details. Ideally the implementation details can change any way they like, and this module can be updated to use the new details without breaking anything.</p> <h3>Test2::API::Instance</h3>
<p>Test2::API::Instance is where the global state is actually managed. This is an implementation detail, and should not be relied upon. It is entirely possible that Test2::API::Instance could be removed completely, or changed in incompatible ways. Really these details are free to change so long as Test2::API is not broken.</p>
<p>Test2::API::Instance is fairly well documented, so no additionally documentation is needed for this manual page.</p> <h2>SEE ALSO</h2>
<p>Test2::Manual - Primary index of the manual.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Manual can be found at <i>https://github.com/Test-More/test-more/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
