---
title: "Test2::Util::Sig(3)"
name: "test2-util-sig"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-sig/"
description: "Test2::Util::Sig – Signal tools used by Test2 and friends."
---

<p>Test2::Util::Sig – Signal tools used by Test2 and friends.</p> <h2>DESCRIPTION</h2>
<p>Collection of signal tools used by Test2 and friends.</p> <h2>EXPORTS</h2>
<p>All exports are optional. You must specify subs to import.</p>
<dl> 
<dt>($ok, $err) = try_sig_mask { ... }</dt> 
<dd>Complete an action with several signals masked, they will be unmasked at the end allowing any signals that were intercepted to get handled. <p>This is primarily used when you need to make several actions atomic (against some signals anyway).</p> <p>Signals that are intercepted:</p> </dd>
</dl> <dl> 
<dt>SIGINT</dt> 
 
<dt>SIGALRM</dt> 
 
<dt>SIGHUP</dt> 
 
<dt>SIGTERM</dt> 
 
<dt>SIGUSR1</dt> 
 
<dt>SIGUSR2</dt> 

</dl>  <h2>SOURCE</h2>
<p>The source code repository for Test2 can be found at &lt;https://github.com/Test-More/test-more/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 
 
<dt>Kent Fredric &lt;kentnl@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist@cpan.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;https://dev.perl.org/licenses/&gt;</p>
