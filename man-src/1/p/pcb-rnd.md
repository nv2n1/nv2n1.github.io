---
title: "pcb-rnd(1)"
name: "pcb-rnd"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcb-rnd/"
description: "pcb-rnd – Printed Circuit Board editor"
---

<p>pcb-rnd – Printed Circuit Board editor</p> <h2>SYNPOSIS</h2>
<pre><b>pcb-rnd [</b><i>options</i><b>] [</b><i>inputfile</i><b>]</b></pre> <h2>DECSRIPTION</h2>
<p><b>pcb-rnd</b> is a modular PCB editor. The main use is interactive editing. If no <i>-x</i> is specified on the command line, the graphical editor mode is initiated. Automated, headless processing is also possible with <i>-x</i> or <i>--gui batch</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help <i>topic</i></b></dt> 
<dd>Print help about <i>topic</i> and exit; if no topic is specified, print available topics.</dd> 
<dt><b>-x <i>exporter</i> [<i>exportflags] </i><i>inputfile</i></b></dt> 
<dd>Instead of interactive editing, export the design (loaded from <i>inputfile</i>) to a file using the specified <i>exporter</i> plugin. A list of exporter-specific parameters may follow to control the details of the process.</dd> 
<dt><b>--gui <i>hid</i></b></dt> 
<dd>Use the <i>hid</i> plugin for the &quot;gui&quot; frontend. Common choices are &quot;gtk2_gdk&quot; or &quot;lesstif&quot; for graphical user interfaces and &quot;batch&quot; for a headless command-line interface (or automated batch processing).</dd> 
<dt><b>-c <i>path=val</i></b></dt> 
<dd>Set a config node in role CFR_CLI. The path of the node is <i>path</i> (e.g. editor/grid) and the new value is <i>val</i> (e.g. 5mm).</dd>
</dl>
