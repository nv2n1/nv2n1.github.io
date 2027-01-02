---
title: "App::Yath::Script::V0(3)"
name: "app-yath-script-v0"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-script-v0/"
description: "App::Yath::Script::V0 – Test/validation version of the yath script handler"
---

<p>App::Yath::Script::V0 – Test/validation version of the yath script handler</p> <h2>DESCRIPTION</h2>
<p>This is the V0 script handler, intended for validating the yath script itself rather than running real tests. It echoes non-option arguments prefixed by &quot;BEGIN:&quot; or &quot;RUNTIME:&quot; depending on the phase in which they are processed.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--begin ARG</dt> 
<dd>Add an argument to be processed (echoed) during the BEGIN phase. Can be specified multiple times.</dd>
</dl> <h2>EXAMPLE</h2>
<pre>    $ yath --begin hello --begin world foo bar
    BEGIN: hello
    BEGIN: world
    RUNTIME: foo
    RUNTIME: bar
</pre> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at &lt;http://github.com/Test-More/Test2-Harness/&gt;.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt;</p>
