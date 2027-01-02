---
title: "chake-shell(7)"
name: "chake-shell"
section: "7"
letter: "c"
url: "/docs/linux/man/7-chake-shell/"
description: "chake-shell – configure chake nodes with shell"
---

<p><b>chake-shell</b> - configure chake nodes with shell</p> <h2>DESCRIPTION</h2>
<p>This configuration manager is a simpler wrapper for running a list of shell commands on the nodes.</p> <h2>CONFIGURATION</h2>
<p>The <i>shell</i> configuration manager requires one key called <b>shell</b>, and the value must be a list of strings representing the list of commands to run on the node when converging.</p>
<dl> 
 
<dd> <pre>host1.mycompany.com:
  shell:
    - echo &quot;HELLO WORLD&quot;</pre> </dd> 
 

</dl> <h2>BOOTSTRAPPING</h2>
<p>Very little bootstrapping is required for this configuration manager, as we hope every node you could possibly want to manage with it already has a POSIX shell as <b>/bin/sh</b>. During bootstrapping, only the node hostname will be set according to your chake configuration.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd><b>chake(1)</b></dd>
</dl>
