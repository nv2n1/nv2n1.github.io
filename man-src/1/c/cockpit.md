---

title: "cockpit(1)"
name: "cockpit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cockpit/"
description: "cockpit – Cockpit"
---

<p>cockpit – Cockpit</p> <h2>DESCRIPTION</h2>
<p>Cockpit is a web accessible interactive admin interface for Linux machines. Cockpit can usually be accessed on port 9090 of the machine it’s installed on. Cockpit starts on demand. Use your system credentials to log in.</p> <h2>COMPONENTS</h2>
<p>The <b>cockpit-ws</b> web service listens on port 9090 and is started on demand by <b>systemd</b>. The Cockpit web service authenticates the user, loads Cockpit into the browser, and starts <b>cockpit-bridge</b> in a Linux user session.</p>
<p>The <b>cockpit-bridge</b> provides Cockpit in the web browser with access to the system APIs. It does this over its standard in and standard out. The bridge is started like a shell once per Linux user session.</p> <h2>BUGS</h2>
<p>Please send bug reports to either the distribution bug tracker or the <i>upstream bug tracker</i> &lt;https://github.com/cockpit-project/cockpit/issues/new&gt;.</p> <h2>AUTHOR</h2>
<p>Cockpit has been written by many <i>contributors</i> &lt;https://github.com/cockpit-project/cockpit&gt;.</p> <h2>SEE ALSO</h2>
<p><b>cockpit-tls</b>(8) , <b><a href="/docs/linux/man/1-cockpit-bridge/">cockpit-bridge</a></b>(1) , <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b></b><b></b><i>Cockpit guide</i><b> &lt;https://docs.cockpit-project.org/cockpit-guide/latest&gt;</b><i></i></p>
