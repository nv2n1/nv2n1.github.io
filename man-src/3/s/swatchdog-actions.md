---
title: "Swatchdog::Actions(3)"
name: "swatchdog-actions"
section: "3"
letter: "s"
url: "/docs/linux/man/3-swatchdog-actions/"
description: "Swatchdog::Actions – actions for swatchdog(1)"
---

<p>Swatchdog::Actions – actions for swatchdog(1)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Swatchdog::Actions
  ring_bell(RINGS =&gt; $number_of_times_to_ring,
            DELAY =&gt; $delay_in_seconds,
            WHEN =&gt; $time_window);
  echo(MESSAGE =&gt; 'some text', MODES =&gt; @modes);
  exec(COMMAND =&gt; $command_string,
       WHEN =&gt; $time_window);</code></pre> <h2>AUTHOR</h2>
<p>E. Todd Atkins - Todd.Atkins@StanfordAlumni.ORG</p> <h2>SEE ALSO</h2>
<p><b>swatchdog</b>(1), <b>Term::ANSIColor</b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
