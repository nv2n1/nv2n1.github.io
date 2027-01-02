---
title: "hpct-node-removal(1)"
name: "hpct-node-removal"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hpct-node-removal/"
description: "hpct-node-removal – Remove a HiPerConTracer Node"
---

<p><code>hpct-node-removal</code> – Remove a HiPerConTracer Node</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>hpct-node-removal <var>NODE_ID</var></code></td> <td> <br/> [<code>-r</code> | <code>--remove-data</code>]</td> </tr>
</table><table> <tr> <td><code>hpct-node-removal</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>hpct-node-removal</code></td> <td>[<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>hpct-node-removal</code> is the HiPerConTracer node removal script. It is run on the collector to remove a given node (i.e. delete the corresponding user).</p> <h2>ARGUMENTS</h2>
<p>The following arguments may be provided:</p>
<dl> 
<dt><var>NODE_ID</var></dt> 
<dd>Sets the node ID, a number from 1 to 9999.</dd> 
<dt><code>-r</code> | <code>--remove-data</code></dt> 
<dd>Also remove the data of the node. Default: Keep the data.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Prints command help.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Prints program version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>hpct-node-removal</code> tool exits with 0 on success, and &gt;0 in case of an error.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>hpct-node-removal 1000</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-node-removal 1</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-node-removal 2 --remove-data</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-node-removal 3 -r</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-node-removal --version</dt> <dd style="width: auto;"> </dd> 
<dt>hpct-node-removal -h</dt> <dd style="width: auto;"> </dd>
</dl> <h2>NOTES</h2>
<p>This program is part of HiPerConTracer. The latest version of HiPerConTracer can be found on the HiPerConTracer Homepage at <a href="https://www.nntb.no/~dreibh/hipercontracer/">HiPerConTracer Homepage</a>.</p> <h2>AUTHORS</h2>
<p>Thomas Dreibholz, <a href="https://www.nntb.no/~dreibh">Homepage</a></p>
