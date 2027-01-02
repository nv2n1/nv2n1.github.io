---
title: "rem(1)"
name: "rem"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rem/"
description: "rem – Invoke Remind with a default filename"
---

<p>rem – Invoke Remind with a default filename</p> <h2>SYNOPSIS</h2>
<pre><code>rem [options] [date] [*rep] [time]</code></pre><h2>DESCRIPTION</h2>
<p><b>rem</b> is a symbolic link to <b>remind</b>. When <b>remind</b> determines that it has been invoked as <b>rem</b>, it uses a default filename rather than expecting a filename to be supplied on the command line.</p>
<p>If the environment variable DOTREMINDERS is set, <b>remind</b> uses the value of DOTREMINDERS as the filename. Otherwise, <b>remind</b> uses the filename $HOME/.reminders</p> <h2>AUTHOR</h2>
<p>Remind was written by Dianne Skoll &lt;dianne@skoll.ca&gt;</p> <h2>HOME PAGE</h2>
<p>https://dianne.skoll.ca/projects/remind/</p> <h2>SEE ALSO</h2>
<p><b>remind</b>(1)</p>
