---
title: "Sys::Info::Constants(3)"
name: "sys-info-constants"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-info-constants/"
description: "Sys::Info::Constants – Constants for Sys::Info"
---

<p>Sys::Info::Constants</p> <h2>VERSION</h2>
<p>version 0.7810</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sys::Info::Constants qw( :device_cpu );
    printf "CPU Load: %s\n", $cpu-&gt;load(DCPU_LOAD_LAST_01);</code></pre><h2>DESCRIPTION</h2>
<p>This module defines all the constants used inside &quot;Sys::Info&quot; and it's subclasses.</p> <h2>NAME</h2>
<p>Sys::Info::Constants - Constants for Sys::Info</p> <h2>CONSTANTS</h2>
<p>Every constant can be imported individually or via import keys:</p>

<pre>    Import Key      Constant
    ------------    -----------------
    :device_cpu     DCPU_LOAD_LAST_01
                    DCPU_LOAD_LAST_05
                    DCPU_LOAD_LAST_10
                    DCPU_LOAD
    :windows_reg    WIN_REG_HW_KEY
                    WIN_REG_CPU_KEY
                    WIN_REG_CDKEY
                    WIN_REG_OCDKEY
    :windows_wmi    WIN_WMI_DATE_TMPL
    :windows_etc    WIN_B24_DIGITS
                    WIN_USER_INFO_LEVEL
    :date           DATE_WEEKDAYS
                    DATE_MONTHS
                    DATE_MKTIME_YDAY
                    DATE_MKTIME_ISDST
    :general        OSID
</pre> <h3>OSID</h3>
<p>The Operating System name used inside all &quot;Sys::Info&quot; modules.</p> <h2>SEE ALSO</h2>
<p>Sys::Info.</p> <h2>AUTHOR</h2>
<p>Burak Gursoy</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
