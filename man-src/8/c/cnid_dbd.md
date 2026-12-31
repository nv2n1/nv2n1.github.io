---
title: "cnid_dbd(8)"
name: "cnid_dbd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cnid_dbd/"
description: "cnid_dbd – CNID database access daemon"
---

<p>cnid_dbd – CNID database access daemon</p> <h2>Synopsis</h2>
<p>cnid_dbd</p><p>cnid_dbd [-v | -V]</p><h2>Description</h2>
<p><b>cnid_dbd</b> provides an interface for storage and retrieval of catalog node IDs (CNIDs) and related information to the <i>afpd</i> daemon when using the <i>dbd</i> (Database Daemon) CNID backend.</p>
<p>CNIDs are a component of Classic Mac OS based file systems with semantics that does not map easily onto Unix file systems. This makes separate storage in a database necessary.</p>
<p><b>cnid_dbd</b> is never started via the command line or system startup scripts but only by the <i>cnid_metad</i> daemon. There is one instance of <b>cnid_dbd</b> per netatalk volume.</p>
<p><b>cnid_dbd</b> uses the <i>Berkeley DB</i> database library and uses transactionally protected updates. The <i>dbd</i> backend with transactions will avoid corruption of the CNID database even if the system crashes unexpectedly.</p>
<p><b>cnid_dbd</b> inherits the effective userid and groupid from <i>cnid_metad</i> on startup, which is normally caused by <i>afpd</i> serving a netatalk volume to a client. It changes to the <i>Berkeley DB</i> database home directory <i>dbdir</i> that is associated with the volume. If the userid inherited from <i>cnid_metad</i> is 0 (root), <b>cnid_dbd</b> will change userid and groupid to the owner and group of the database home directory. Otherwise, it will continue to use the inherited values. <b>cnid_dbd</b> will then attempt to open the database and start serving requests using filedescriptor <i>clntfd</i>. Subsequent instances of <i>afpd</i> that want to access the same volume are redirected to the running <b>cnid_dbd</b> process by <i>cnid_metad</i> via the filedescriptor <i>ctrlfd</i>.</p>
<p><b>cnid_dbd</b> can be configured to run forever or to exit after a period of inactivity. If <b>cnid_dbd</b> receives a TERM or an INT signal it will exit cleanly after flushing dirty database buffers to disk and closing <i>Berkeley DB</i> database environments. It is safe to terminate <b>cnid_dbd</b> this way, it will be restarted when necessary. Other signals are not handled and will cause an immediate exit, possibly leaving the CNID database in an inconsistent state (no transactions) or losing recent updates during recovery (transactions).</p>
<p>The <i>Berkeley DB</i> database subsystem will create files named log.xxxxxxxxxx in the database home directory <i>dbdir</i>, where xxxxxxxxxx is a monotonically increasing integer. These files contain the transactional database changes. They will be removed regularly, unless the <b>logfile_autoremove</b> option is specified in the <i>db_param</i> configuration file (see below) with a value of 0 (default 1).</p> <h2>Options</h2>
<p><b>-v</b> | <b>-V</b></p> <p>Show version and exit.</p> <h2>Configuration</h2>
<p><b>cnid_dbd</b> reads configuration information from the file <i>db_param</i> in the database directory <i>dbdir</i> on startup. If the file does not exist or a parameter is not listed, suitable default values are used. The format for a single parameter is the parameter name, followed by one or more spaces, followed by the parameter value, followed by a newline. The following parameters are currently recognized:</p>
<p><b>logfile_autoremove</b></p> <p>If set to 0, unused Berkeley DB transactional logfiles (log.xxxxxxxxxx in the database home directory) are not removed on startup of <b>cnid_dbd</b> and on a regular basis. Default: 1.</p> <p><b>cachesize</b></p> <p>Determines the size of the Berkeley DB cache in kilobytes. Default: 8192. Each <b>cnid_dbd</b> process grabs that much memory on top of its normal memory footprint. It can be used to tune database performance. The <i>db_stat</i> utility with the <b>-m</b> option that comes with Berkeley DB can help you determine whether you need to change this value. The default is pretty conservative so that a large percentage of requests should be satisfied from the cache directly. If memory is not a bottleneck on your system you might want to leave it at that value. The <i>Berkeley DB Tutorial and Reference Guide</i> has a section <i>Selecting a</i> <i>cache size</i> that gives more detailed information.</p> <p><b>flush_frequency</b>; <b>flush_interval</b></p> <p><b>flush_frequency</b> (Default: 1000) and <b>flush_interval</b> (Default: 1800) control how often changes to the database are checkpointed. Both of these operations are performed if either i) more than <b>flush_frequency</b> requests have been received or ii) more than <b>flush_interval</b> seconds have elapsed since the last save/checkpoint. Be careful to check your hard disk configuration for on disk cache settings. Many IDE disks just cache writes as the default behaviour, so even flushing database files to disk will not have the desired effect.</p> <p><b>fd_table_size</b></p> <p>is the maximum number of connections (filedescriptors) that can be open for <i>afpd</i> client processes in <i>cnid_dbd.</i> Default: 512. If this number is exceeded, one of the existing connections is closed and reused. The affected <i>afpd</i> process will transparently reconnect later, which causes slight overhead. On the other hand, setting this parameter too high could affect performance in <b>cnid_dbd</b> since all descriptors have to be checked in a <i>select()</i> system call, or worse, you might exceed the per process limit of open file descriptors on your system. It is safe to set the value to 1 on volumes where only one <i>afpd</i> client process is expected to run, e.g. home directories.</p> <p><b>idle_timeout</b></p> <p>is the number of seconds of inactivity before an idle <b>cnid_dbd</b> exits. Default: 600. Set this to 0 to disable the timeout.</p> <h2>Updating</h2>
<p>Starting with Netatalk 2.1.1, automatic Berkeley DB updates are supported, as long as Netatalk 2.1.0 or later was used to create the database.</p>
<p>In order to update between older Netatalk releases using different Berkeley DB library versions, follow these steps:</p>
<dl> 
<dt>•</dt> 
<dd>Stop the to be upgraded old version of Netatalk</dd> 
<dt>•</dt> 
<dd>Using the old Berkeley DB utilities run <i>db_recover -h path/to/.AppleDB</i></dd> 
<dt>•</dt> 
<dd>Using the new Berkeley DB utilities run <i>db_upgrade -v -h path/to/.AppleDB -f cnid2.db</i></dd> 
<dt>•</dt> 
<dd>Again using the new Berkeley DB utilities run <i>db_checkpoint -1 -h path/to/.AppleDB</i></dd> 
<dt>•</dt> 
<dd>Start the the new version of Netatalk</dd>
</dl> <h2>Wire Protocol</h2>
<p><b>cnid_dbd</b> speaks a private TCP/IP protocol with <b>afpd</b> and <b>nad</b> on localhost:4700 (configurable per-volume via <i>cnid server</i> / <i>cnid port</i> in <b>afp.conf</b>(5)). The protocol is internal and may change between releases. After a netatalk upgrade, restart the netatalk service.</p> <h2>See Also</h2>
<p><a href="/docs/linux/man/8-cnid_metad/">cnid_metad</a>(8), <a href="/docs/linux/man/8-afpd/">afpd</a>(8), dbd(1)</p> <h2>Author</h2>
<p>Contributors to the Netatalk Project (https://netatalk.io/contributors)</p>
