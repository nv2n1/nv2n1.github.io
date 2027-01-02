---
title: "App::Yath::Script::V1(3)"
name: "app-yath-script-v1"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-script-v1/"
description: "App::Yath::Script::V1 – V1 (Legacy) yath script handler for Test2::Harness"
---

<p>App::Yath::Script::V1 – V1 (Legacy) yath script handler for Test2::Harness</p> <h2>DESCRIPTION</h2>
<p>This is the V1 script handler for Test2::Harness. It is used by App::Yath::Script when a &quot;.yath.rc&quot; file with no version marker (or an explicit &quot;# V1&quot; marker) is found, or when V1 is the highest installed version.</p>
<p>This module contains the logic that was previously embedded directly in the &quot;scripts/yath&quot; script of Test2::Harness.</p> <h2>METHODS</h2>
<dl> 
<dt>$class-&gt;do_begin(%params)</dt> 
<dd>Called during the &quot;BEGIN&quot; phase. Parses configuration files, processes &quot;-D&quot; and &quot;--no-scan-plugins&quot; arguments, sets up @INC, and initializes App::Yath. <p>Parameters:</p> </dd>
</dl> <dl> 
<dt>script =&gt; $path</dt> 
<dd>Path to the executing script.</dd> 
<dt>argv =&gt; \@argv</dt> 
<dd>Original command line arguments.</dd> 
<dt>config =&gt; $path</dt> 
<dd>Path to the &quot;.yath.rc&quot; file, or &quot;undef&quot;.</dd> 
<dt>user_config =&gt; $path</dt> 
<dd>Path to the &quot;.yath.user.rc&quot; file, or &quot;undef&quot;.</dd>
</dl> 
<dl> 
<dt>$exit = $class-&gt;<b>do_runtime()</b></dt> 
<dd>Called after &quot;BEGIN&quot;. Executes the yath command and returns the exit code.</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
