---
title: "longrun(4)"
name: "longrun"
section: "4"
letter: "l"
url: "/docs/linux/man/4-longrun/"
description: "longrun – Transmeta(TM) Crusoe(TM) LongRun(TM) support"
---

<p><code>longrun</code> – Transmeta(TM) Crusoe(TM) LongRun(TM) support</p> <h2>SYNOPSIS</h2>
<p>LongRun support is a collection of power saving modes for the Transmeta Crusoe chips, similar in scope to Intel's SpeedStep. The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) MIBs control the different CPU modes:</p><table> <tr> <td><b>Name</b></td> <td>Type</td> <td>Changeable</td> <td>Description</td> </tr> <tr> <td><var>hw.crusoe.longrun</var></td> <td><var>integer</var></td> <td>yes</td> <td>LongRun mode:</td> </tr> <tr> <td></td> <td></td> <td></td> <td>0: minimum frequency mode</td> </tr> <tr> <td></td> <td></td> <td></td> <td>1: power-saving mode</td> </tr> <tr> <td></td> <td></td> <td></td> <td>2: performance mode</td> </tr> <tr> <td></td> <td></td> <td></td> <td>3: maximum frequency mode</td> </tr> <tr> <td><var>hw.crusoe.frequency</var></td> <td><var>integer</var></td> <td>no</td> <td>Current frequency (MHz).</td> </tr> <tr> <td><var>hw.crusoe.voltage</var></td> <td><var>integer</var></td> <td>no</td> <td>Current voltage (mV).</td> </tr> <tr> <td><var>hw.crusoe.percentage</var></td> <td><var>integer</var></td> <td>no</td> <td>Processing performance (%).</td> </tr>
</table><h2>EXAMPLES</h2>
<p>Print the current status:</p>

<p><code>% sysctl hw.crusoe</code></p>
<p>To set LongRun mode to performance oriented variable frequency mode (less power savings):</p>

<p><code># sysctl hw.crusoe.longrun=2</code></p> <h2>HISTORY</h2>
<p>The Transmeta(TM) Crusoe(TM) LongRun(TM) support first appeared in FreeBSD 4.4.</p> <h2>AUTHORS</h2>
<p>LongRun support and this manual page were written by Tamotsu HATTORI &lt;<a href="mailto:athlete@kta.att.ne.jp">athlete@kta.att.ne.jp</a>&gt; and Mitsuru IWASAKI &lt;<a href="mailto:iwasaki@FreeBSD.org">iwasaki@FreeBSD.org</a>&gt;.</p>
