---
title: "globus-rvf-edit(8)"
name: "globus-rvf-edit"
section: "8"
letter: "g"
url: "/docs/linux/man/8-globus-rvf-edit/"
description: "globus-rvf-edit – Edit a GRAM5 RSL validation file"
---

<p>globus-rvf-edit – Edit a GRAM5 RSL validation file</p> <h2>SYNOPSIS</h2>
<pre><code>globus-rvf-edit -h | -s | -l LRM | -f PATH</code></pre><h2>DESCRIPTION</h2>
<p>The <b>globus-rvf-edit</b> command is a utility which opens the default editor on a specified RSL validation file, and then, when editing completes, runs the command is a utility which opens the default editor on a specified RSL validation file, and then, when editing completes, runs the <b>globus-rvf-check</b> command to verify that the RVF file syntax is correct. If a parse error occurs, the user will be given an option to rerun the editor or discard the modifications. command to verify that the RVF file syntax is correct. If a parse error occurs, the user will be given an option to rerun the editor or discard the modifications.</p>
<p>The full set of command-line options to <b>globus-rvf-edit</b> consists of: consists of:</p>
<p><b>-h</b></p>
<p>Print command-line option summary and exit</p>
<p><b>-s</b></p>
<p>Edit of the site-specific RVF file, which provides override values applicable to all LRMs installed on the system.</p>
<p><b>-l </b><b></b><i>LRM</i></p>
<p>Edit the site-specific LRM overrides for the LRM named by the <i>LRM</i> parameter to the option.</p>
<p><b>-f </b><b></b><i>PATH</i></p>
<p>Edit the RVF file located at <i>PATH</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-globus-rvf-check/">globus-rvf-check</a>(8)</p> <h2>AUTHOR</h2>
<p>Copyright © 1999-2016 University of Chicago</p>
