---
title: "pgpool(8)"
name: "pgpool"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pgpool/"
description: "pgpool – Pgpool-II main server"
---

<p>pgpool – Pgpool-II main server</p> <h2>SYNOPSIS</h2>
<p>pgpool [option...]</p><p>pgpool [option...] stop</p><p>pgpool [option...] reload</p><h2>DESCRIPTION</h2>
<p>the Pgpool-II main server</p> <h2>USAGES</h2>
<p><b>pgpool</b> runs in 3 modes: start, stop and reload. If none of stop or reload is given, it is assumed that &quot;start&quot; is specified.</p> <h2>COMMON OPTIONS</h2>
<p>These are common options for 3 modes.</p>
<p><b>-a </b><b></b><i>hba_config_file</i> <br/> <b>--hba-file=</b><b></b><i>hba_config_file</i></p>
<p>Set the path to the pool_hba.conf configuration file. Mandatory if the file is placed other than the standard location.</p>
<p><b>-f </b><b></b><i>config_file</i> <br/> <b>--config-file=</b><b></b><i>config_file</i></p>
<p>Set the path to the pgpool.conf configuration file. Mandatory if the file is placed other than the standard location.</p>
<p><b>-F </b><b></b><i>pc_config_file</i> <br/> <b>--pcp-file=</b><b></b><i>pcp_config_file</i></p>
<p>Set the path to the pcp.conf configuration file. Mandatory if the file is placed other than the standard location.</p>
<p><b>-k </b><b></b><i>key_file</i> <br/> <b>--key-file=</b><b></b><i>key_file</i></p>
<p>Set the path to the .pgpoolkey file. Mandatory if you use AES256 encrypted password and the file is placed other than the standard location and used.</p>
<p><b>-h</b> <br/> <b>--help</b></p>
<p>Print help.</p> <h2>STARTING PGPOOL-II MAIN SERVER</h2>
<p>Here are options for the start mode.</p>
<p><b>-d</b> <br/> <b>--debug</b></p>
<p>Run Pgpool-II in debug mode. Lots of debug messages are produced.</p>
<p><b>-n</b> <br/> <b>--dont-detach</b></p>
<p>Don't run in daemon mode, does not detach control ttys.</p>
<p><b>-x</b> <br/> <b>--debug-assertions</b></p>
<p>Turns on various assertion checks, This is a debugging aid.</p>
<p><b>-C</b> <br/> <b>--clear-oidmaps</b></p>
<p>Clear query cache oidmaps when memqcache_method is <i>memcached</i>.</p><p>If memqcache_method is <i>shmem</i>, Pgpool-II always discards oidmaps at the start-up time. So this option is not necessary.</p> <p><b>-D</b> <br/> <b>--discard-status</b></p>
<p>Discard pgpool_status file and do not restore previous status.</p>
<p><br/>
<b>Caution</b>
<br/>
This option is testing purpose only for developers and you should not use it for other purposes. If pgpool_status is accidentally removed, Pgpool-II may go into split-brain (there are multiple primary servers exist).</p> <h2>STOPPING PGPOOL-II MAIN SERVER</h2>
<p>Here are options for the stop mode.</p>
<p><b>-m </b><b></b><i>shutdown_mode</i> <br/> <b>--mode=</b><b></b><i>shutdown_mode</i></p>
<p>Stop Pgpool-II. <i>shutdown_mode</i> is either smart, fast or immediate. If smart is specified, Pgpool-II will wait for all clients are disconnected. If fast or immediate are specified, Pgpool-II immediately stops itself without waiting for all clients are disconnected. There's no difference between fast and immediate in the current implementation.</p> <h2>RELOADING PGPOOL-II CONFIGURATION FILES</h2>
<p>Reload configuration file of Pgpool-II. No specific options exist for reload mode. Common options are applicable.</p>
