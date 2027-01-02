---
title: "kyua-help(1)"
name: "kyua-help"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua-help/"
description: "kyua help – Shows usage information"
---

<p><code>kyua help</code> – Shows usage information</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua help</code></td> <td>[<var>command</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kyua help</code> command provides interactive help on all supported commands and options. If, for some reason, you happen to spot a discrepancy in the output of this command and this document, the command is the authoritative source of information.</p>
<p>If no arguments are provided, the command prints the list of common options and the list of supported subcommands.</p>
<p>If the <var>command</var> argument is provided to, this single argument is the name of a valid subcommand. In that case, <code>kyua help</code> prints a textual description of the command, the list of common options and the list of subcommand-specific options.</p> <h2>EXIT STATUS</h2>
<p>The <code>kyua help</code> command always returns 0.</p>
<p>Additional exit codes may be returned as described in kyua(1).</p> <h2>SEE ALSO</h2>
<p>kyua(1)</p>
