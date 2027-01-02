---
title: "Time::y2038::Everywhere(3)"
name: "time-y2038-everywhere"
section: "3"
letter: "t"
url: "/docs/linux/man/3-time-y2038-everywhere/"
description: "Time::y2038::Everywhere – Use Time::y2038's gmtime and localtime everywhere."
---

<p>Time::y2038::Everywhere – Use Time::y2038's gmtime and localtime everywhere.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Time::y2038::Everywhere;
    # All uses of localtime() and gmtime() in the whole program
    # are now using Time::y2038's</code></pre><h2>DESCRIPTION</h2>
<p>Time::y2038::Everywhere replaces <b>localtime()</b> and <b>gmtime()</b> with its own functions everywhere. This ensures not just that your code is 2038 safe, but that any modules you use are, too.</p> <h2>NOTES</h2>
<p>May also override Time::Local::timelocal and Time::Local::timegm in the future.</p> <h2>SEE ALSO</h2>
<p>Time::y2038</p>
