---
title: "mtext_ftime(3)"
name: "mtext_ftime"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtext_ftime/"
description: "mtext_ftime –"
---

<p>mtext_ftime –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mtext_ftime (MText * mt, const char * format, const struct tm * tm, MLocale * locale)</code></pre><h2>DESCRIPTION</h2>
<p>Format date and time. The <b>mtext_ftime()</b> function formats the broken-down time <b>tm</b> according to the format specification <b>format</b> and append the result to the M-text <b>mt</b>. The formating is done according to the locale <b>locale</b> (if not NULL) or the current locale (LC_TIME).</p>
<p>The meaning of the arguments <b>tm</b> and <b>format</b> are the same as those of strftime().</p> <h2>SEE ALSO</h2>
<p>strftime().</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
