---
title: "dmeventd(8)"
name: "dmeventd"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dmeventd/"
description: "dmeventd – Device-mapper event daemon"
---

<p>dmeventd – Device-mapper event daemon</p> <h2>SYNOPSIS</h2>
<pre><code>dmeventd [-d [-d [-d]]] [-e
    exit_on_path] [-f] [-h] [-i] [-l]
    [-R] [-V] [-?]</code></pre><h2>DESCRIPTION</h2>
<p>dmeventd is the event monitoring daemon for device-mapper devices. Library plugins can register and carry out actions triggered when particular events occur.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Repeat from 1 to 3 times (<b>-d</b>, <b>-dd</b>, <b>-ddd</b>) to increase the detail of debug messages sent to syslog. Each extra d adds more debugging information.</dd> 
<dt><b>-e exit_on_path</b></dt> 
<dd>Specifies the file path whose presence is checked by the daemon when it receives a signal (SIGINT, SIGTERM) and allows to exit even if there are still monitored devices. This can help with system shutdown where devices have not been unmonitored properly. To disable this behavior set this to the empty string &quot;&quot;. Default value is &quot;<i>/run/nologin</i>&quot;.</dd> 
<dt><b>-f</b></dt> 
<dd>Don't fork, run in the foreground.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help information.</dd> 
<dt><b>-i</b></dt> 
<dd>Query the running daemon instance for the status information. The format is internal and unstable and it is targeted for developers. Format may change between versions.</dd> 
<dt><b>-l</b></dt> 
<dd>Log through stdout and stderr instead of syslog. This option works only with option -f, otherwise it is ignored.</dd> 
<dt><b>-?</b></dt> 
<dd>Show help information on stderr.</dd> 
<dt><b>-R</b></dt> 
<dd>Replace a running dmeventd instance. The running dmeventd must be version 2.02.77 or newer. The new dmeventd instance will obtain a list of devices and events to monitor from the currently running daemon.</dd> 
<dt><b>-V</b></dt> 
<dd>Show version of dmeventd.</dd>
</dl> <h2>LVM PLUGINS</h2>
<dl> 
<dt><b>Mirror</b></dt> 
<dd>Attempts to handle device failure automatically. <br/> See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5).</dd> 
<dt><b>Raid</b></dt> 
<dd>Attempts to handle device failure automatically. <br/> See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5).</dd> 
<dt><b>Snapshot</b></dt> 
<dd>Monitors how full a snapshot is becoming and emits a warning to syslog when it exceeds 80% full. The warning is repeated when 85%, 90% and 95% of the snapshot is filled. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5). Snapshot which runs out of space gets invalid and when it is mounted, it gets umounted if possible.</dd> 
<dt><b>Thin</b></dt> 
<dd>Monitors how full a thin pool data and metadata is becoming and emits a warning to syslog when it exceeds 80% full. The warning is repeated when more than 85%, 90% and 95% of the thin pool is filled. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5). When a thin pool fills over 50% (data or metadata) thin plugin calls configured <b>dmeventd/thin_command</b> with every 5% increase. With default setting it calls internal <b>lvm lvextend --use-policies</b> to resize thin pool when it's been filled above configured threshold <b>activation/thin_pool_autoextend_threshold</b>. If the command fails, dmeventd thin plugin will keep retrying execution with increasing time delay between retries up to 42 minutes. User may also configure external command to support more advanced maintenance operations of a thin pool. Such external command can e.g. remove some unneeded snapshots, use <b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8) to free recover space in a thin pool, but also can use <b>lvextend --use-policies</b> if other actions have not released enough space. Command is executed with environmental variable <b>LVM_RUN_BY_DMEVENTD=1</b> so any lvm2 command executed in this environment will not try to interact with dmeventd. To see the fullness of a thin pool command may check these two environmental variables <b>DMEVENTD_THIN_POOL_DATA</b> and <b>DMEVENTD_THIN_POOL_METADATA</b>. Command can also read status with tools like <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8).</dd> 
<dt><b>Vdo</b></dt> 
<dd>Monitors how full a VDO pool data is becoming and emits a warning to syslog when it exceeds 80% full. The warning is repeated when more than 85%, 90% and 95% of the VDO pool is filled. See <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5). When a VDO pool fills over 50% vdo plugin calls configured <b>dmeventd/vdo_command</b> with every 5% increase. With default setting it calls internal <b>lvm lvextend --use-policies</b> to resize VDO pool when it's been filled above the configured threshold <b>activation/vdo_pool_autoextend_threshold</b>. If the command fails, dmeventd vdo plugin will keep retrying execution with increasing time delay between retries up to 42 minutes. User may also configure external command to support more advanced maintenance operations of a VDO pool. Such external command can e.g. remove some unneeded space with <b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8), but also can use <b>lvextend --use-policies</b> if other actions have not released enough space. Command is executed with environmental variable <b>LVM_RUN_BY_DMEVENTD=1</b> so any lvm2 command executed in this environment will not try to interact with dmeventd. To see the fullness of a VDO pool command may check this environmental variable <b>DMEVENTD_VDO_POOL</b>. Command can also read status with tools like <b><a href="/docs/linux/man/8-lvs/">lvs</a></b>(8).</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>DMEVENTD_THIN_POOL_DATA</b></dt> 
<dd>Variable is set by thin plugin and is available to executed program. Value present actual usage of thin pool data volume. Variable is not set when error event is processed.</dd> 
<dt><b>DMEVENTD_THIN_POOL_METADATA</b></dt> 
<dd>Variable is set by thin plugin and is available to executed program. Value present actual usage of thin pool metadata volume. Variable is not set when error event is processed.</dd> 
<dt><b>DMEVENTD_VDO_POOL</b></dt> 
<dd>Variable is set by vdo plugin and is available to executed program. Value present actual usage of VDO pool data volume. Variable is not set when error event is processed.</dd> 
<dt><b>LVM_RUN_BY_DMEVENTD</b></dt> 
<dd>Variable is set by thin and vdo plugin to prohibit recursive interaction with dmeventd by any executed lvm2 command from a thin_command, vdo_command environment.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/5-lvm-conf/">lvm.conf</a></b>(5), <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), <br/> <b><a href="/docs/linux/man/8-fstrim/">fstrim</a></b>(8)</p>
