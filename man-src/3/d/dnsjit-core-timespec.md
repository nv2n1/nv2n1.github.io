---
title: "dnsjit.core.timespec(3)"
name: "dnsjit-core-timespec"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dnsjit-core-timespec/"
description: "dnsjit.core.receiver – Non-system depended time specification structure definition"
---

<p>dnsjit.core.receiver – Non-system depended time specification structure definition</p> <h2>SYNOPSIS</h2>
<pre><code>typedef struct core_timespec {
int64_t sec;
int64_t nsec;
} core_timespec_t;</code></pre><h3>C</h3><pre><code>#include "core/timespec.h"</code></pre><h3>Lua</h3><pre><code>require("dnsjit.core.timespec_h")</code></pre><h3>Lua functions</h3><pre><code>local ts = require("dnsjit.core.timespec"):max_init()</code></pre><h2>DESCRIPTION</h2>
<p>Mainly used in C modules for a system independent time specification structure that can be passed to Lua.</p> <h3>Functions</h3>
<dl> 
<dt><b>Timespec:max_init</b>()</dt> 
<dd>Return a new structure with both <i>sec</i> and <i>nsec</i> set to 2LL ^ 62, the maximum positive values according to Lua.</dd>
</dl> <h2>AUTHORS and CONTRIBUTORS</h2>
<p>Jerry Lundström (DNS-OARC), Tomáš Křížek (CZ.NIC), Petr Špaček (ISC)</p>
<p>Maintained by DNS-OARC</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnsjit/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
