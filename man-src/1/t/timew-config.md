---
title: "timew-config(1)"
name: "timew-config"
section: "1"
letter: "t"
url: "/docs/linux/man/1-timew-config/"
description: "timew-config – get and set Timewarrior configuration"
---

<p>timew-config – get and set Timewarrior configuration</p> <h2>SYNOPSIS</h2>
<pre><code>timew config [&lt;name&gt; {&lt;value&gt;|''}]</code></pre><h2>DESCRIPTION</h2>
<p>Allows setting and removing configuration values, as an alternative to directly editing your <i>timewarrior.cfg</i> file.</p> <h2>EXAMPLES</h2>
<p>For example:</p>
 <pre>$ timew config verbose yes
$ timew config verbose ''
$ timew config verbose</pre> <p>The first command sets 'verbose' to 'yes'. The second sets it to a blank value which overrides the default value. The third example deletes the 'verbose' setting.</p>
<p>When modifying configuration in this way, interactive confirmation will be sought. To override this confirmation, use the ':yes' hint, which means you intend to answer 'yes' to the confirmation questions:</p>
 <pre>$ timew config verbose '' :yes</pre> <p>If no arguments are provided, all configuration settings are shown:</p>
 <pre>$ timew config
verbose = yes
...</pre> <h2>SEE ALSO</h2>
<p><b>timew-hints</b>(7), <b>timew-show</b>(1)</p>
