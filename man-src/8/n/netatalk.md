---
title: "netatalk(8)"
name: "netatalk"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netatalk/"
description: "netatalk – Netatalk AFP server service controller daemon"
---

<p>netatalk – Netatalk AFP server service controller daemon</p> <h2>Synopsis</h2>
<p>netatalk [-F configfile]</p><p>netatalk [-v | -V]</p><h2>Description</h2>
<p><b>netatalk</b> is the daemon used to control the Netatalk AFP file server, which is made up of multiple forking daemons. For most deployments you would use <b>netatalk</b> for centralized control rather than launching and stopping each daemon individually. The <b>netatalk</b> daemon is normally started at boot time by an init system.</p>
<p>The controller daemon will launch the AFP daemon <b>afpd</b> and the CNID meta daemon <b>cnid_metad</b>. The latter will in turn launch the CNID database daemon <b>cnid_dbd</b>.</p>
<p>The configurations of all four daemons are managed in a single configuration file called <i>afp.conf</i>.</p> <h2>Options</h2>
<p><b>-d</b></p> <p>Do not disassociate daemon from terminal.</p> <p><b>-F</b> <i>configfile</i></p> <p>Specifies the configuration file to use.</p> <p><b>-v</b> | <b>-V</b></p> <p>Print version information and exit.</p> <h2>Signals</h2>
<p>SIGTERM</p> <p>Stop the Netatalk AFP and CNID daemons.</p> <p>SIGHUP</p> <p>Sending a <i>SIGHUP</i> will cause the Netatalk AFP and CNID daemons to reload their configurations from <i>afp.conf</i>.</p> <h2>Files</h2>
<p><i>afp.conf</i></p> <p>configuration file used by <b>netatalk</b>(8), <b><a href="/docs/linux/man/8-afpd/">afpd</a></b>(8) and <b><a href="/docs/linux/man/8-cnid_metad/">cnid_metad</a></b>(8)</p> <h2>See Also</h2>
<p><a href="/docs/linux/man/8-afpd/">afpd</a>(8), <a href="/docs/linux/man/8-cnid_metad/">cnid_metad</a>(8), afp.conf(5)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
