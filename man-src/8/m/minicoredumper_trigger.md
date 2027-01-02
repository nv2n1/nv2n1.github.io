---
title: "minicoredumper_trigger(8)"
name: "minicoredumper_trigger"
section: "8"
letter: "m"
url: "/docs/linux/man/8-minicoredumper_trigger/"
description: "minicoredumper_trigger – a tool to trigger dumps for all applications using libminicoredumper(7)."
---

<p>minicoredumper_trigger – a tool to trigger dumps for all applications using <b>libminicoredumper</b>(7).</p> <h2>SYNOPSIS</h2>
<pre><code>minicoredumper_trigger dump-directory dump-scope</code></pre><h2>DESCRIPTION</h2>
<p><b>minicoredumper_trigger dumps data registered with</b> <b>libminicoredumper</b>(7) to the specified absolute path <i>dump-directory</i>. Only data that was registered with a scope value less than or equal to the <i>dump-scope</i> will be dumped.</p> <h2>NOTES</h2>
<p>In order to dump the registered data from applications based on <b>libminicoredumper</b>(7), <b>minicoredumper_trigger</b> must have permissions to read the shared memory managed by <b>minicoredumper_regd</b>(8) and permisssions to read the process memory of the applications. If some of these permissions are missing, <b>minicoredumper_trigger</b> will dump as much as it can.</p> <h2>SEE ALSO</h2>
<p><b>minicoredumper</b>(8), <b>libminicoredumper</b>(7), <b>minicoredumper_regd</b>(8)</p>
<p>The DiaMon Workgroup: &lt;http://www.diamon.org&gt;</p>
