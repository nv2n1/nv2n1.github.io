---
title: "kyua-config(1)"
name: "kyua-config"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua-config/"
description: "kyua config – Inspects the values of the loaded configuration"
---

<p><code>kyua config</code> – Inspects the values of the loaded configuration</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua config</code></td> <td>[<var>variable1 .. variableN</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kyua config</code> command provides a way to list all defined configuration variables and their current values.</p>
<p>This command is intended to help you in resolving the values of the configuration variables without having to scan over configuration files.</p>
<p>In the default synopsis form (no arguments), the command prints all configuration variables. If any arguments are provided, the command will only print the requested variables.</p> <h2>EXIT STATUS</h2>
<p>The <code>kyua config</code> command returns 0 on success or 1 if any of the specified configuration variables does not exist.</p>
<p>Additional exit codes may be returned as described in kyua(1).</p> <h2>SEE ALSO</h2>
<p>kyua(1)</p>
