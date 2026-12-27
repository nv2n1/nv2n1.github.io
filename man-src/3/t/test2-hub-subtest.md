---
title: "Test2::Hub::Subtest(3)"
name: "test2-hub-subtest"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-hub-subtest/"
description: "Test2::Hub::Subtest – Hub used by subtests"
---

<p>Test2::Hub::Subtest – Hub used by subtests</p> <h2>DESCRIPTION</h2>
<p>Subtests make use of this hub to route events.</p> <h2>TOGGLES</h2>
<dl> 
<dt>$bool = $hub-&gt;manual_skip_all</dt> 
 
<dt>$hub-&gt;set_manual_skip_all($bool)</dt> 
<dd>The default is false. <p>Normally a skip-all plan event will cause a subtest to stop executing. This is accomplished via &quot;last LABEL&quot; to a label inside the subtest code. Most of the time this is perfectly fine. There are times however where this flow control causes bad things to happen.</p> <p>This toggle lets you turn off the abort logic for the hub. When this is toggled to true <b>you</b> are responsible for ensuring no additional events are generated.</p> </dd>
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
