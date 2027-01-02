---
title: "pd-gui(1)"
name: "pd-gui"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pd-gui/"
description: "pd-gui – User Interface for Pure Data"
---

<p>pd-gui – User Interface for Pure Data</p> <h2>SYNOPSIS</h2>
<p>pd-gui</p><p>pd-gui server:port</p><h2>DESCRIPTION</h2>
<p>Pure Data (Pd) is a graphical programming environment for real-time audio synthesis and related applications.</p>
<p>This is the graphical user interface for Pd, that communicates with Pd via a network socket. Normally, Pd will automatically start this user interface for you. However, if you want to run Pd and pd-gui on different machines, you will have to launch the GUI manually.</p>
<p>If you specify <i>server:port</i>, pd-gui will try to connect to Pd running on the remote <i>server</i> and listening on <i>port</i>.</p>
<p>If you do not specify anything, pd-gui will simply launch Pd for you.</p> <h2>SEE ALSO</h2>
<p>pd(1)</p>
<p>This manpage was written by IOhannes m zmoelnig &lt;zmoelnig@iem.at&gt; for the Debian GNU/Linux system (but may be used by others).</p>
