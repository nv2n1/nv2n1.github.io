---
title: "pom(6)"
name: "pom"
section: "6"
letter: "p"
url: "/docs/linux/man/6-pom/"
description: "pom – display the phase of the moon"
---

<p><code>pom</code> – display the phase of the moon</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>pom</code></td> <td>[[[[[[cc]yy]mm]dd]HH]]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>pom</code> utility displays the current phase of the moon. Useful for selecting software completion target dates and predicting managerial behavior.</p>
<dl> 
<dt><var>[[[[[cc]yy]mm]dd]HH]</var></dt> 
<dd>Display the phase of the moon for a given time. The format is similar to the canonical representation used by <a href="/docs/linux/man/1-date/">date</a>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-date/">date</a>(1)</p> <h2>AUTHOR</h2>
<p><code>pom</code> was written by Keith E. Brandt.</p> <h2>BUGS</h2>
<p>Times must be within range of the UNIX epoch.</p>
<p>This program does not allow for the difference between the TDT and UTC timescales (about one minute at the time of writing).</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>This program is based on algorithms from <i>Practical Astronomy with Your Calculator, Third Edition</i> by Peter Duffett-Smith ⟨pjds@mrao.cam.ac.uk⟩.</p>
