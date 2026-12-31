---
title: "amoverview(8)"
name: "amoverview"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amoverview/"
description: "amoverview – display file systems processed by Amanda over time"
---

<p>amoverview – display file systems processed by Amanda over time</p> <h2>SYNOPSIS</h2>
<pre><code>amoverview [--hostwidth width] [--diskwidth width] [--skipmissed] [--last] [--num0] [--togo0] [--verbose] [--config ] config</code></pre><h2>DESCRIPTION</h2>
<p><b>Amoverview</b> displays a chart showing hosts and file systems processed by Amanda along with the backup level performed each day.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><b>--config</b> <i>config</i></p>
<p>Use configuration <i>config</i>.</p>
<p><b>--hostwidth</b> <i>width</i></p>
<p>Set <b>host</b> field column width to <i>width</i> characters instead of 8.</p>
<p><b>--diskwidth</b> <i>width</i></p>
<p>Set <b>disk</b> field column width to <i>width</i> characters instead of 20.</p>
<p><b>--skipmissed</b></p>
<p>Compacts the output by only printing stats for the days Amanda actually ran.</p>
<p><b>--last</b></p>
<p>Outputs the last status of each disk at the start. Useful for long tapecycles and/or sparse reports.</p>
<p><b>--num0</b></p>
<p>Outputs the number of level 0 dumps for each disk.</p>
<p><b>--togo0</b></p>
<p>Outputs the number of runs until the last level 0 dump is overwritten.</p>
<p><b>--verbose</b></p>
<p><b>Amoverview</b> can take a long while on large systems. This option reports intermediate steps while it is working.</p> <h2>RESULTS</h2>
<p><b>amoverview</b> is a summary of the output of &quot; <b>amadmin &lt;config&gt; find</b> &quot;. When the last column of <b>amadmin find</b> contains anything other than &quot;OK&quot;, amoverview translates this into &quot;E&quot; for that day.</p>
<p>A number indicates the level of backup and it succeeded. An &quot;E&quot; indicates an error for that day. You get an &quot;E&quot; for all errors, like failed to connect, datatimeout, computer crashed, etc, but also for failing to write to tape.</p>
<p>You can have an &quot;E&quot; followed by a number if a filesystem ran into end-of-tape once (gives an &quot;E&quot;, and later that day, you flush it to a second tape (a number: the level, indicating success). If the flush failed too, you get a double &quot;EE&quot; for that day.</p>
<p>You can also have a double code if you have two tapes in the changer and Amanda failed to write to tape the first time because it hit end of tape (resulting in &quot;E0&quot;, for a full, &quot;E1&quot; for an incremental etc.) or twice with error (&quot;EE&quot;), and may a successful flush afterwards giving maybe &quot;EE0&quot;. (Only the latest 2 characters are printed).</p> <h2>EXAMPLE</h2>
<p>This shows the /home file system on <i>host2</i> was backed up at level 3 on the 8th, 9th and 10th of December, had a full backup on the 11th, a level 1 on the 12th and a level 2 on the 13th.</p>
<pre># amoverview
                         date 12 12 12 12 12 12
host     disk                 08 09 10 11 12 13
 
host1    /                     0  1  1  1  1  1
host1    /var                  0  1  1  1  1  1
host2    /                     1  1  1  1  1  0
host2    /home                 3  3  3  0  1  2
host2    /opt                  1  1  1  1  1  1
host2    /var                  1  1  0  1  1  1 </pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/8-amadmin/">amadmin</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
