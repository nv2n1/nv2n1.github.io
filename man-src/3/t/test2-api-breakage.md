---
title: "Test2::API::Breakage(3)"
name: "test2-api-breakage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-api-breakage/"
description: "Test2::API::Breakage – What breaks at what version"
---

<p>Test2::API::Breakage – What breaks at what version</p> <h2>DESCRIPTION</h2>
<p>This module provides lists of modules that are broken, or have been broken in the past, when upgrading Test::Builder to use Test2.</p> <h2>FUNCTIONS</h2>
<p>These can be imported, or called as methods on the class.</p>
<dl> 
<dt>%mod_ver = <b>upgrade_suggested()</b></dt> 
 
<dt>%mod_ver = Test2::API::Breakage-&gt;<b>upgrade_suggested()</b></dt> 
<dd>This returns key/value pairs. The key is the module name, the value is the version number. If the installed version of the module is at or below the specified one then an upgrade would be a good idea, but not strictly necessary.</dd> 
<dt>%mod_ver = <b>upgrade_required()</b></dt> 
 
<dt>%mod_ver = Test2::API::Breakage-&gt;<b>upgrade_required()</b></dt> 
<dd>This returns key/value pairs. The key is the module name, the value is the version number. If the installed version of the module is at or below the specified one then an upgrade is required for the module to work properly.</dd> 
<dt>%mod_ver = <b>known_broken()</b></dt> 
 
<dt>%mod_ver = Test2::API::Breakage-&gt;<b>known_broken()</b></dt> 
<dd>This returns key/value pairs. The key is the module name, the value is the version number. If the installed version of the module is at or below the specified one then the module will not work. A newer version may work, but is not tested or verified.</dd>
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
