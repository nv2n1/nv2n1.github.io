---
title: "timew-fill(1)"
name: "timew-fill"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-fill/"
description: "timew-fill – adjust intervals to fill in surrounding gaps"
---

<p>timew-fill – adjust intervals to fill in surrounding gaps</p> <h2>SYNOPSIS</h2>
<pre><code>timew fill &lt;id&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The 'fill' command is used to adjust any interval to fill in surrounding gaps.</p>
<p>Filling the first or latest interval will result only in a forward-fill or backward-fill respectively, i.e. the fill command will not create an open interval.</p>
<p>The same effect can be achieved with the 'modify range' command in combination with the ':fill' hint.</p> <h2>EXAMPLES</h2>
<p>For example, assuming the following intervals:</p>
 <pre>$ timew summary
Wk  Date       Day ID Tags    Start      End    Time   Total
--- ---------- --- -- ---- -------- -------- ------- -------
W32 2025-08-10 Sun @3 FOO   8:00:00  9:00:00 1:00:00
                   @2 BAR  10:00:00 11:00:00 1:00:00
                   @1 BAZ  12:00:00 13:00:00 1:00:00 3:00:00
                                                     -------
                                                     3:00:00</pre> <p>Then having selected '@2' as the interval you wish to fill:</p>
 <pre>$ timew fill @2
Backfilled @2 to 2025-08-10T09:00:00
Filled @2 to 2025-08-10T12:00:00</pre> <p>This will extend the start and end of the selected interval to the adjacent ones:</p>
 <pre>$ timew summary
Wk  Date       Day ID Tags    Start      End    Time   Total
--- ---------- --- -- ---- -------- -------- ------- -------
W32 2025-08-10 Sun @3 FOO   8:00:00  9:00:00 1:00:00
                   @2 BAR   9:00:00 12:00:00 3:00:00
                   @1 BAZ  12:00:00 13:00:00 1:00:00 5:00:00
                                                     -------
                                                     5:00:00</pre> <h2>SEE ALSO</h2>
<p><b>timew-modify</b>(1), <b>timew-hints</b>(7)</p>
