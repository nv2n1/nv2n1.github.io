---
title: "ubertooth-afh(1)"
name: "ubertooth-afh"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-afh/"
description: "ubertooth-afh – passive detection of AFH channel map"
---

<p>ubertooth-afh – passive detection of AFH channel map</p> <h2>SYNOPSIS</h2>
<pre><code>ubertooth-afh -u &lt;uap&gt; -l &lt;lap&gt; [-r] [-m &lt;seconds&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Classic Bluetooth piconets commonly make use of Adaptive Frequency Hopping (AFH) to avoid interference with other signals in 2.4 GHz. This tool attempts to determine the AFH map being used for a given piconet identified by UAP and LAP.</p>
<p>At a minimum you must provide UAP and LAP. See <b>ubertooth-rx</b>(1) for a method for sniffing these over the air and details on where else to find them. By default the tool will only print the AFH map when it is updated. By providing the <b>-r</b> flag, the AFH map will be printed out in binary form once per second.</p> <h2>OPTIONS</h2> <ul> <li><b>-l &lt;LAP&gt;</b> : LAP of target piconet (3 bytes / 6 hex digits)</li> <li><b>-u &lt;UAP&gt;</b> : UAP of target piconet (1 byte / 2 hex digits)</li> <li><b>-m &lt;int&gt;</b> : threshold for channel removal (default: 5)</li> <li><b>-r</b> : print AFH channel map once every second (default: print on update)</li>
</ul> <p>Other options:</p> <ul> <li><b>-t &lt;seconds&gt;</b> : timeout for initial AFH map detection (not required)</li> <li><b>-e &lt;0-4&gt;</b> : maximum access code errors (default: 2, range: 0-4)</li> <li><b>-V</b> : print version information</li> <li><b>-U &lt;0-7&gt;</b> : set ubertooth device to use</li>
</ul> <h2>SEE ALSO</h2>
<p><b>ubertooth-rx</b>(1): a tool for finding UAP and LAP</p>
<p><b>ubertooth</b>(7): overview of Project Ubertooth</p> <h2>AUTHOR</h2>
<p>This manual page was written by Mike Ryan.</p> <h2>COPYRIGHT</h2>
<p><b>ubertooth-afh</b>(1) is Copyright (c) 2015-2017. This tool is released under the GPLv2. Refer to <b>COPYING</b> for further details.</p>
