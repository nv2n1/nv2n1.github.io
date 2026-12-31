---

title: "detect_digi_driver(3)"
name: "detect_digi_driver"
section: "3"
letter: "d"
url: "/docs/linux/man/3-detect_digi_driver/"
description: "detect_digi_driver – Detects whether the specified digital sound device is available. Allegro game programming library."
---

<p>detect_digi_driver – Detects whether the specified digital sound device is available. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int detect_digi_driver(int driver_id);</code></pre><h2>DESCRIPTION</h2>
<p>Detects whether the specified digital sound device is available. This function must be called _before_ install_sound().</p> <h2>RETURN VALUE</h2>
<p>Returns the maximum number of voices that the driver can provide, or zero if the hardware is not present.</p>
 <h2>SEE ALSO</h2>
<p><b>install_sound</b>(3alleg4), <b>reserve_voices</b>(3alleg4)</p>
