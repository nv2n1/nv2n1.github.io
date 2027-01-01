---
title: "gpm-mouse-test(8)"
name: "gpm-mouse-test"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gpm-mouse-test/"
description: "gpm-mouse-test – a tool for determining mouse type and device it's attached to."
---

<p>gpm-mouse-test – a tool for determining mouse type and device it's attached to.</p> <h2>SYNTAX</h2>
<p><b>gpm-mouse-test</b> [ <i>device</i> ... ]</p> <h2>DESCRIPTION</h2>
<p>This experimental and incomplete application tries to help in detecting which protocol does your mouse speak. It is able to detect MouseMan devices, and to choose between `-t ms' (three-buttons aware) and `-t bare' old two-buttons-only serial mice.</p>
 <h2>BUGS</h2>
<p>I know the application is buggy, but I only own one mouse device. If you are interested in this application, just call me and awake me from my laziness.</p>
 <h3>OPTIONS</h3>
<dl> 
<dt><i>device</i></dt> 
<dd>[ <i>device</i> ... ]</dd>
</dl>
<p>Check this <i>device</i> for a mouse. If no devices are listed, gpm-mouse-test will try all possible devices.</p>
 <h2>AUTHOR</h2>
<p>Alessandro Rubini &lt;rubini@linux.it&gt;</p>
 <h2>FILES</h2>
<pre>/dev/*              The devices used to search for a mouse</pre>
 <h2>SEE ALSO</h2>
<pre>gpm(8)
</pre>
