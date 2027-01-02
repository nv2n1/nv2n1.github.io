---
title: "timew-ranges(7)"
name: "timew-ranges"
section: "7"
letter: "t"
url: "/docs/linux/man/7-timew-ranges/"
description: "timew-ranges – date and time ranges supported by Timewarrior"
---

<p>timew-ranges – date and time ranges supported by Timewarrior</p>  <h2>DESCRIPTION</h2>
<p>An interval defines a block of time that is tracked. The syntax for specifying an interval is flexible, and may be one of:</p>
 <pre>[from] &lt;date&gt;
[from] &lt;date&gt; to/- &lt;date&gt;
[from] &lt;date&gt; for &lt;duration&gt;
&lt;duration&gt; before/after &lt;date&gt;
&lt;duration&gt; ago
[for] &lt;duration&gt;</pre> <p>Examples are:</p>
 <pre>from 9:00
from 9am - 11am
from 9:00:00 to 11:00
from 9:00 for 2h
2h after 9am
2h before 11:00
2h ago
for 2h</pre> <p>An interval is called 'closed' if there is both a start date and an end date, and 'open' if there is no end date.</p>
<p>There is also a number of useful hints for common ranges.</p> <h2>SEE ALSO</h2>
<p><b>timew-hints</b>(7)</p>
