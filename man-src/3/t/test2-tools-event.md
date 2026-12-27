---
title: "Test2::Tools::Event(3)"
name: "test2-tools-event"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-tools-event/"
description: "Test2::Tools::Event – Tools for generating test events."
---

<p>Test2::Tools::Event – Tools for generating test events.</p> <h2>DESCRIPTION</h2>
<p>This module provides tools for generating events quickly by bypassing the context/hub. This is particularly useful when testing other Test2 packages.</p> <h2>EXPORTS</h2>
<dl> 
<dt>$e = gen_event($TYPE)</dt> 
 
<dt>$e = gen_event($TYPE, %FIELDS)</dt> 
 
<dt>$e = gen_event 'Ok';</dt> 
 
<dt>$e = gen_event Ok =&gt; ( ... )</dt> 
 
<dt>$e = gen_event '+Test2::Event::Ok' =&gt; ( ... )</dt> 
<dd>This will produce an event of the specified type. $TYPE is assumed to be shorthand for &quot;Test2::Event::$TYPE&quot;, you can prefix $TYPE with a '+' to drop the assumption. <p>An Test2::Util::Trace will be generated using caller(0) and will be put in the 'trace' field of your new event, unless you specified your own 'trace' field.</p> </dd>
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
