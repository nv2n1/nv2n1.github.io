---
title: "Time::tm(3)"
name: "time-tm"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-tm/"
description: "Time::tm – internal object used by Time::gmtime and Time::localtime"
---

<p>Time::tm – internal object used by Time::gmtime and Time::localtime</p> <h2>SYNOPSIS</h2>
<pre><code>Don't use this module directly.</code></pre><h2>DESCRIPTION</h2>
<p>This module is used internally as a base class by Time::localtime And Time::gmtime functions. It creates a Time::tm struct object which is addressable just like's C's tm structure from <i>time.h</i>; namely with sec, min, hour, mday, mon, year, wday, yday, and isdst.</p>
<p>This class is an internal interface only.</p> <h2>AUTHOR</h2>
<p>Tom Christiansen</p>
