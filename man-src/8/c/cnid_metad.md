---
title: "cnid_metad(8)"
name: "cnid_metad"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cnid_metad/"
description: "cnid_metad – daemon for starting cnid_dbd daemons on demand"
---

<p>cnid_metad – daemon for starting cnid_dbd daemons on demand</p> <h2>Synopsis</h2>
<p>cnid_metad [-d] [-F configuration file]</p><p>cnid_metad [-v | -V]</p><h2>Description</h2>
<p><b>cnid_metad</b> waits for requests from <i>afpd</i> to start up instances of the <i>cnid_dbd</i> daemon. It keeps track of the status of a <i>cnid_dbd</i> instance once started and will restart it if necessary.</p>
<p>When built with support for the <i>dbd</i> (Database Daemon) CNID backend, <b>netatalk</b>(8) will start and stop <b>cnid_metad</b> as needed. The user will normally not interact with it directly.</p> <h2>Options</h2>
<p><b>-d</b></p> <p><b>cnid_metad</b> will remain in the foreground and will also leave the standard input, standard output and standard error file descriptors open. Useful for debugging.</p> <p><b>-F</b> <i>configuration file</i></p> <p>Use <i>configuration file</i> as the configuration file.</p> <p><b>-v</b>, <b>-V</b></p> <p>Show version and exit.</p> <h2>Caveats</h2>
<p><b>cnid_metad</b> does not block or catch any signals apart from SIGPIPE. It will therefore exit on most signals received. This will also cause all instances of <b>cnid_dbd</b> started by that <b>cnid_metad</b> to exit gracefully. Since state about and IPC access to the subprocesses is only maintained in memory by <b>cnid_metad</b> this is desired behaviour. As soon as <b>cnid_metad</b> is restarted <b>afpd</b> processes will transparently reconnect.</p> <h2>See Also</h2>
<p>netatalk(8), <a href="/docs/linux/man/8-cnid_dbd/">cnid_dbd</a>(8), <a href="/docs/linux/man/8-afpd/">afpd</a>(8), dbd(1), afp.conf(5)</p> <h2>Operator Notes</h2>
<p>After a netatalk upgrade, restart <b>cnid_metad</b> (typically systemctl restart netatalk) so its <b>cnid_dbd</b> children pick up the new binary.</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
