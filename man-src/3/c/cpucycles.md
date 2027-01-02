---
title: "cpucycles(3)"
name: "cpucycles"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpucycles/"
description: "cpucycles – Link with -lcpucycles."
---

<h3>NAME</h3>
<p>cpucycles - count CPU cycles</p> <h3>SYNOPSIS</h3>
<dl> 
 
<dd> <pre>#include &lt;cpucycles.h&gt;
long long count = cpucycles();
long long persecond = cpucycles_persecond();
const char *implementation = cpucycles_implementation();
const char *version = cpucycles_version();
    </pre> </dd>
</dl>
<p>Link with -lcpucycles. Old systems may also need -lrt.</p> <h3>DESCRIPTION</h3>
<p>cpucycles() returns an estimate for the number of CPU cycles that have occurred since an unspecified time in the past (perhaps system boot, perhaps program startup).</p>
<p>Accessing true cycle counters can be difficult on some CPUs and operating systems. cpucycles() does its best to produce accurate results, but selects a low-precision counter if the only other option is failure.</p>
<p>cpucycles_persecond() returns an estimate for the number of CPU cycles per second. This estimate comes from /etc/cpucyclespersecond if that file exists, otherwise from various OS mechanisms, otherwise from the cpucyclespersecond environment variable if that is set, otherwise 2399987654.</p>
<p>cpucycles_implementation() returns the name of the counter in use: e.g., &quot;amd64-perfpmc&quot;.</p>
<p>cpucycles_version() returns the libcpucycles version number as a string: e.g., &quot;20260625&quot;. Results of cpucycles_implementation() should be interpreted relative to cpucycles_version().</p>
<p>cpucycles is actually a function pointer. The first call to cpucycles() or cpucycles_persecond() or cpucycles_implementation() selects one of the available counters and updates the cpucycles pointer accordingly. Subsequent calls to cpucycles() are thread-safe.</p> <h3>SEE ALSO</h3>
<p><b><a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a></b>(2), <b><a href="/docs/linux/man/2-clock_gettime/">clock_gettime</a></b>(2)</p>
