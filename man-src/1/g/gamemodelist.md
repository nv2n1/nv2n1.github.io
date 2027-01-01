---
title: "gamemodelist(1)"
name: "gamemodelist"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gamemodelist/"
description: "gamemodelist – search for processes running with gamemode"
---

<p>gamemodelist – search for processes running with gamemode</p> <h2>SYNOPSIS</h2>
<pre><code>gamemodelist</code></pre><h2>DESCRIPTION</h2>
<p><b>gamemodelist</b> will search the runtime of all processes running which started <b>GameMode</b> via <b>libgamemodeauto.so</b> and print them with <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) command output. This helper script makes it easy to find which processes are utilizing <b>GameMode</b> via <b>libgamemodeauto.so</b> when troubleshooting potential game issues.</p>
 <h2>USAGE</h2>
<p><b>libgamemodeauto.so.0</b> will be found in the shared object maps of running processes utilizing <b>GameMode</b>. Run the following command to print processes loaded with <b>libgamemodeauto.so.0</b>. <b>GameMode</b> can be started other ways but this script will only detect processes utilizing <b>GameMode</b> via <b>libgamemodeauto.so</b>.</p>

<p>gamemodelist</p>
 <h2>OUTPUT</h2>
<p>The output is a process table from <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) command.</p>

<p>PID PPID USER NI PSR COMMAND</p>
<p>Where each of these fields are defined in <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) manual. For your convenience here's a definition for each field.</p>
 <table> <tr> <td><b>COLUMN</b></td> <td>DESCRIPTION</td> </tr> <tr> <td>PID</td> <td>Process ID</td> </tr> <tr> <td>PPID</td> <td>Parent process ID</td> </tr> <tr> <td>USER</td> <td>User name owning the process.</td> </tr> <tr> <td>NI</td> <td>Nice value. This ranges from 19 (nicest) to -20 (not nice to others), See nice (1).</td> </tr> <tr> <td>PSR</td> <td>Processor that process is currently assigned to. Useful when setting process affinity using taskset (1) utility.</td> </tr> <tr> <td>COMMAND</td> <td>Command name (only the executable name).</td> </tr>
</table>  <h2>SEE ALSO</h2>
<p><b>gamemodrun</b>(1), <b><a href="/docs/linux/man/1-nice/">nice</a></b>(1), <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1), <b><a href="/docs/linux/man/1-taskset/">taskset</a></b>(1).</p>
 <h2>ABOUT</h2>
<p>GameMode source can be found at <i>https://github.com/FeralInteractive/gamemode.git</i></p>
 <h2>AUTHOR</h2>
<p><b>gamemodelist</b> was authored by Sam Gleske (https://github.com/samrocketman/)</p>
<p><b>GameMode</b> was authored by Feral Interactive (linux-contact@feralinteractive.com)</p>
