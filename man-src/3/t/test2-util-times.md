---
title: "Test2::Util::Times(3)"
name: "test2-util-times"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-util-times/"
description: "Test2::Util::Times – Format timing/benchmark information."
---

<p>Test2::Util::Times – Format timing/benchmark information.</p> <h2>DESCRIPTION</h2>
<p>This modules exports tools for rendering timing data at the end of tests.</p> <h2>EXPORTS</h2>
<p>All exports are optional. You must specify subs to import.</p>
<dl> 
<dt>$str = render_bench($start, $end, $user, $system, $cuser, $csystem)</dt> 
 
<dt>$str = render_bench($start, <b>time()</b>, <b>times()</b>)</dt> 
<dd>This will produce a string like one of these (Note these numbers are completely made up). <i>Which string is used depends on the time elapsed.</i>  <pre>    0.12345s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
    11.1234s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
    01m:54.45s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
    18h:22m:54.45s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
    04d:18h:22m:54.45s on wallclock (0.05 usr 0.00 sys + 0.00 cusr 0.00 csys = 0.05 CPU)
    </pre> <p>The first 2 arguments are the $start and $end times in seconds (as returned by time() or Time::HiRes::time()).</p> <p>The last 4 arguments are timing information as returned by the times() function.</p> </dd>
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
