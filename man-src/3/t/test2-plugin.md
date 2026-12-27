---
title: "Test2::Plugin(3)"
name: "test2-plugin"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-plugin/"
description: "Test2::Plugin – Documentation for plugins"
---

<p>Test2::Plugin – Documentation for plugins</p> <h2>DESCRIPTION</h2>
<p>Plugins are packages that cause behavior changes, or other side-effects for the test file that loads them. They should not export any functions, or provide any tools. Plugins should be distinct units of functionality.</p>
<p>If you wish to combine behavior changes with tools then you should write a Plugin, a Tools module, and a bundle that loads them both.</p> <h2>FAQ</h2>
<dl> 
<dt>Should I subclass Test2::Plugin?</dt> 
<dd>No. Currently this class is empty. Eventually we may want to add behavior, in which case we do not want anyone to already be subclassing it.</dd>
</dl> <h2>HOW DO I WRITE A PLUGIN?</h2>
<p>Writing a plugin is not as simple as writing an Test2::Bundle, or writing Test2::Tools. Plugins alter behavior, or cause desirable side-effects. To accomplish this you typically need a custom import() method that calls one or more functions provided by the Test2::API package.</p>
<p>If you want to write a plugin you should look at existing plugins, as well as the Test2::API and Test2::Hub documentation. There is no formula for a Plugin, they are generally unique, however consistent rules are that they should not load other plugins, or export any functions.</p> <h2>SOURCE</h2>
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
