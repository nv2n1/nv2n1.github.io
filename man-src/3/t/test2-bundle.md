---
title: "Test2::Bundle(3)"
name: "test2-bundle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-bundle/"
description: "Test2::Bundle – Documentation for bundles."
---

<p>Test2::Bundle – Documentation for bundles.</p> <h2>DESCRIPTION</h2>
<p>Bundles are collections of Tools and Plugins. Bundles should not provide any tools or behaviors of their own, they should simply combine the tools and behaviors of other packages.</p> <h2>FAQ</h2>
<dl> 
<dt>Should my bundle subclass Test2::Bundle?</dt> 
<dd>No. Currently this class is empty. Eventually we may want to add behavior, in which case we do not want anyone to already be subclassing it.</dd>
</dl> <h2>HOW DO I WRITE A BUNDLE?</h2>
<p>Writing a bundle can be very simple:</p>

<pre>    package Test2::Bundle::MyBundle;
    use strict;
    use warnings;
    use Test2::Plugin::ExitSummary; # Load a plugin
    use Test2::Tools::Basic qw/ok plan done_testing/;
    # Re-export the tools
    our @EXPORTS = qw/ok plan done_testing/;
    use base 'Exporter';
    1;
</pre>
<p>If you want to do anything more complex you should look into Import::Into and Symbol::Move.</p> <h2>SOURCE</h2>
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
