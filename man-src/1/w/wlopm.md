---
title: "wlopm(1)"
name: "wlopm"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wlopm/"
description: "wlopm – Wayland output power management"
---

<p>wlopm – Wayland output power management</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wlopm</code></td> <td>[<b>-j</b>] [<b>--json</b>] [<b>--on</b> <i>output-name</i>] [<b>--off</b> <i>output-name</i>] [<b>--toggle</b> <i>output-name</i>]</td> </tr>
</table><table> <tr> <td><code>wlopm</code></td> <td>[<b>-h</b>] [<b>--help</b>]</td> </tr>
</table><table> <tr> <td><code></code></td> <td></td> </tr>
</table><table> <tr> <td><code>wlopm</code></td> <td>[<b>-v</b>] [<b>--version</b>]</td> </tr>
</table><table> <tr> <td><code></code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>wlopm is a simple client implementing <b>zwlr-output-power-management-v1</b>.</p>
<p>If no operations are defined, wlopm will list all outputs and their current power modes.</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Print help and exit.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print version and exit.</p>
<p><b>-j</b>, <b>--json</b></p>
<p>Enable JSON formatting for listing outputs and errors encountered while trying to set their power modes.</p>
<p><b>--on</b> <i>output-name</i></p>
<p>Set the power mode of the output to on.</p>
<p><b>--off</b> <i>output-name</i></p>
<p>Set the power mode of the output to off.</p>
<p><b>--toggle</b> <i>output-name</i></p>
<p>Toggle the power mode of the output</p> <h2>OUTPUT NAMES</h2>
<p>Output names are compositor dependent.</p>
<p>If instead of an output name <b>*</b> is given as parameter to an operation, wlopm will do the operation for all discovered outputs.</p> <h2>AUTHOR</h2>
<p><a href="mailto:leonhenrik.plickat@stud.uni-goettingen.de">Leon Henrik Plickat</a></p>
