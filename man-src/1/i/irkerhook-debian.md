---
title: "irkerhook-debian(1)"
name: "irkerhook-debian"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irkerhook-debian/"
description: "irkerhook-debian – A simple wrapper for generating irker notifications"
---

<p>irkerhook-debian – A simple wrapper for generating irker notifications</p> <h2>SYNOPSIS</h2>
<pre><code>irkerhook-debian message</code></pre><h2>DESCRIPTION</h2>
<p>Irkerhook-debian is a simple wrapper around irk for providing notifications from service startup or monitoring scripts.</p>
<p>A symlink to the irkerhook-debian script should be added to the service.</p>
<p>The behaviour of the script can be configured for each service via a /etc/default/&lt;symlink name&gt; file.</p>
<p>The script recognises 2 configuration options:</p>
<p><b>IRC_CHANNELS</b></p>
<p>A list of channels to post the notification to.</p>
<p><b>IRK_ENABLED</b></p>
<p>Set IRK_ENABLED to &quot;true&quot; to enable notifications. For other values, notifications will be disabled.</p> <h2>SEE ALSO</h2>
<p><i>irk</i>(1), <i>irkerhook</i>(1)</p> <h2>AUTHORS</h2>
<pre>This manual page was written by Neil Muller &lt;drnlmuller+debian@gmail.com&gt;.</pre> <h2>LICENSE</h2>
<pre>This package is licensed under the BSD 2 clause license.
You can find the full text of the license in
/usr/share/doc/irker/copyright.</pre>
