---
title: "myrocks_hotbackup(1)"
name: "myrocks_hotbackup"
section: "1"
letter: "m"
url: "/docs/linux/man/1-myrocks_hotbackup/"
description: "myrocks_hotbackup – streaming backup for MariaDB MyRocks"
---

<p>myrocks_hotbackup – streaming backup for MariaDB MyRocks</p> <h2>DESCRIPTION</h2>
<p>Usage:</p>
<p>Backup: set <b>-o</b> pipefail; myrocks_hotbackup <b>--user</b>=<i>root</i> <b>--password</b>=<i>pw</i> <b>--port</b>=<i>3306</i> <b>--checkpoint_dir=</b>&lt;directory where temporary backup hard links are created&gt; | ssh <b>-o</b> NoneEnabled=yes remote_server 'tar <b>-xi</b> <b>-C</b> &lt;directory on remote server where backups will be sent&gt;' . You need to execute backup command on a server where you take backups.</p>
<p>Backup using WDT: myrocks_hotbackup <b>--user</b>=<i>root</i> <b>--password</b>=<i>pw</i> <b>--stream</b>=<i>wdt</i> <b>--checkpoint_dir=</b>&lt;directory where temporary backup hard links are created&gt; <b>--destination=</b>&lt;remote host name&gt; <b>--backup_dir=</b>&lt;remote directory name&gt;. This has to be executed at the src host.</p>
<p>Move-Back: myrocks_hotbackup <b>--move_back</b> <b>--datadir=</b>&lt;dest mysql datadir&gt; <b>--rocksdb_datadir=</b>&lt;dest rocksdb datadir&gt; <b>--rocksdb_waldir=</b>&lt;dest rocksdb wal dir&gt; <b>--backup_dir=</b>&lt;where backup files are stored&gt; . You need to execute move-back command on a server where backup files are sent.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b> CHECKPOINT_INTERVAL, <b>--interval</b>=<i>CHECKPOINT_INTERVAL</i></dt> 
<dd>Number of seconds to renew checkpoint</dd> 
<dt><b>-c</b> CHECKPOINT_DIRECTORY, <b>--checkpoint_dir</b>=<i>CHECKPOINT_DIRECTORY</i></dt> 
<dd>Local directory name where checkpoints will be created.</dd> 
<dt><b>-d</b> DATADIR, <b>--datadir</b>=<i>DATADIR</i></dt> 
<dd>backup mode: src MySQL datadir. move_back mode: dest MySQL datadir</dd> 
<dt><b>-s</b> OUTPUT_STREAM, <b>--stream</b>=<i>OUTPUT_STREAM</i></dt> 
<dd>Setting streaming backup options. Currently tar, WDT and xbstream are supported. Default is tar</dd> 
<dt><b>--destination</b>=<i>DESTINATION</i></dt> 
<dd>Remote server name. Only used for WDT mode so far.</dd> 
<dt><b>--avg_mbytes_per_sec</b>=<i>AVG_MBYTES_PER_SEC</i></dt> 
<dd>Average backup rate in MBytes/sec. WDT only.</dd> 
<dt><b>--extra_wdt_sender_options</b>=<i>EXTRA_WDT_SENDER_OPTIONS</i></dt> 
<dd>Extra options for WDT sender</dd> 
<dt><b>--extra_wdt_receiver_options</b>=<i>EXTRA_WDT_RECEIVER_OPTIONS</i></dt> 
<dd>Extra options for WDT receiver</dd> 
<dt><b>-u</b> MYSQL_USER, <b>--user</b>=<i>MYSQL_USER</i></dt> 
<dd>MySQL user name</dd> 
<dt><b>-p</b> MYSQL_PASSWORD, <b>--password</b>=<i>MYSQL_PASSWORD</i></dt> 
<dd>MySQL password name</dd> 
<dt><b>-P</b> MYSQL_PORT, <b>--port</b>=<i>MYSQL_PORT</i></dt> 
<dd>MySQL port number</dd> 
<dt><b>-S</b> MYSQL_SOCKET, <b>--socket</b>=<i>MYSQL_SOCKET</i></dt> 
<dd>MySQL socket path. Takes precedence over <b>--port</b>.</dd> 
<dt><b>-m</b>, <b>--move_back</b></dt> 
<dd>Moving MyRocks backup files to proper locations.</dd> 
<dt><b>-r</b> ROCKSDB_DATADIR, <b>--rocksdb_datadir</b>=<i>ROCKSDB_DATADIR</i></dt> 
<dd>RocksDB target data directory where backup data files will be moved. Must be empty.</dd> 
<dt><b>-w</b> ROCKSDB_WALDIR, <b>--rocksdb_waldir</b>=<i>ROCKSDB_WALDIR</i></dt> 
<dd>RocksDB target data directory where backup wal files will be moved. Must be empty.</dd> 
<dt><b>-b</b> BACKUPDIR, <b>--backup_dir</b>=<i>BACKUPDIR</i></dt> 
<dd>backup mode for WDT: Remote directory to store backup. move_back mode: Locations where backup files are stored.</dd> 
<dt><b>-f</b>, <b>--skip_check_frm_timestamp</b></dt> 
<dd>skipping to check if frm files are updated after starting backup.</dd> 
<dt><b>-D</b> DEBUG_SIGNAL_FILE, <b>--debug_signal_file</b>=<i>DEBUG_SIGNAL_FILE</i></dt> 
<dd>debugging purpose: waiting until the specified file is created</dd>
</dl> <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
