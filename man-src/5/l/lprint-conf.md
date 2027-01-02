---
title: "lprint.conf(5)"
name: "lprint-conf"
section: "5"
letter: "l"
url: "/docs/linux/man/5-lprint-conf/"
description: "lprint.conf – printer configuration file."
---

<p>lprint.conf – printer configuration file.</p> <h2>DESCRIPTION</h2>
<p>The <b>~/.lprint.conf</b> (per-user server) and <b>/etc/lprint.conf</b> (root server) files contain a list of the printer queues configured using the <b>lprint-add</b>(1), <b>lprint-default</b>(1), <b>lprint-delete</b>(1), and <b>lprint-modify</b>(1) commands along with a history of print jobs submitted using the <b>lprint-submit</b>(1) command. The files are not intended to be hand-edited and <b>cannot</b> be changed while the server is running as those changes will be lost.</p> <h2>SEE ALSO</h2>
<p><b>lprint</b>(1), <b>lprint-add</b>(1), <b>lprint-default</b>(1), <b>lprint-delete</b>(1), <b>lprint-modify</b>(1), <b>lprint-server</b>(1), and <b>lprint-submit</b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2019-2021 by Michael R Sweet.</p>
