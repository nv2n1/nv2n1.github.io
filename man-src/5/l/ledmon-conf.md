---
title: "ledmon.conf(5)"
name: "ledmon-conf"
section: "5"
letter: "l"
url: "/docs/linux/man/5-ledmon-conf/"
description: "ledmon.conf – Configuration file for Intel(R) Enclosure LED Utilities."
---

<p>ledmon.conf – Configuration file for Intel(R) Enclosure LED Utilities.</p> <h2>DESCRIPTION</h2>
<p>The ledmon configuration file allows you to use advanced settings and functions of Intel(R) Enclosure LED Utilities. The global location of the configuration file is <i>/etc/ledmon.conf</i>. Instead of a global configuration file, you can specify a local config file using the <i>-c</i> option when running ledmon.</p> <h3>SYNTAX</h3>
<p>One line should keep exactly one option and value in the configuration file in format: OPTION=VALUE. Any word that begins with a hash sign (<b>#</b>) starts a comment and that word together with the remainder of the line is ignored. Empty lines are allowed. Either single quotes (<b>'</b>) or double quotes (<b>&quot;</b>) should not be used.</p>
<p>Values are considered as truth: enabled, true, yes, 1.</p>
<p>Values are considered as false: disabled, false, no, 0.</p>
<p>See also the examples section.</p> <h3>List of configurable options:</h3>
<p><b>EXCLUDELIST</b> - Ledmon will exclude scanning controllers listed on excludelist. When allowlist is also set in config file, the excludelist will be ignored. The controllers should be separated by comma (<b>,</b>) character. The <b>XBD Extended Regular Expressions</b> are supported. The deprecated name of <b>BLACKLIST</b> is supported for backwards compatibility. It will be removed in a future release.</p>
<p><b>BLINK_ON_INIT</b> - Related with RAID Initialization (resync), Verify (check) and Verify and Fix (repair) processes. If value is set to true - status LEDs of all member drives will blink with proper pattern if RAID volume is under sync process. If value is set to false, processes like init or verifications will not be reported by LEDs. The default value is true.</p>
<p><b>BLINK_ON_MIGR</b> - RAID can be migrated between some levels or strip sizes and the flag is related with this processes. Also RAID Grow operation will be reported along with this flag. If value is set to true - status LEDs of all member drives will blink with proper pattern if RAID volume is under reshape. If value is set to false, listed actions will not be reported by LEDs. The default value is true.</p>
<p><b>INTERVAL</b> - The value is given in seconds. Defines time interval between ledmon sysfs scan. The minimum is 5 seconds the maximum is not specified. The default value is 10 seconds.</p>
<p><b>LOG_LEVEL</b> - Corresponds with <i>--log-level</i> flag from ledmon. Log level QUIET means no logging at all and ALL means to log everything. The default log level is WARNING. Acceptable values are: quiet, error, warning, info, debug, all. Value also can be set by integer number - 0 means 'quiet' and 5 means 'all'.</p>
<p><b>LOG_PATH</b> - Sets a path to local log file. If this option is specified the global log file <i>/var/log/ledmon.log</i> is not used.</p>
<p><b>RAID_MEMBERS_ONLY</b> - If flag is set to true ledmon will limit monitoring only to drives that are RAID members. The default value is false.</p>
<p><b>REBUILD_BLINK_ON_ALL</b> - Flag is related with RAID rebuild process. When value is set to false - only the drive that the RAID is rebuilding to will be marked with appropriate LED pattern. If value is set to true all drives from RAID that is during rebuild will blink during this operation.</p>
<p><b>ALLOWLIST</b> - Ledmon will limit changing LED state to controllers listed on allowlist. If any allowlist is set, only devices from list will be scanned by ledmon. The controllers should be separated by comma (<b>,</b>) character. The <b>XBD Extended Regular Expressions</b> are supported. The deprecated name of <b>WHITELIST</b> is supported for backwards compatibility. It will be removed in a future release.</p> <h2>EXAMPLES</h2> <h3>Excluding one controller from ledmon scans, changing log level and scans interval:</h3>
<p>LOG_LEVEL=all</p>
<p>INTERVAL=5</p>
<p>#Exclude disks from SATA controller</p>
<p>EXCLUDELIST=/sys/devices/pci0000:00/0000:00:17.0</p> <h3>Blink only on RAID members, blink on all disks during rebuild and ignore init phase:</h3>
<p>RAID_MEMBERS_ONLY=true</p>
<p>BLINK_ON_INIT=false</p>
<p>REBUILD_BLINK_ON_ALL=true</p> <h2>LICENSE</h2>
<p>Copyright (c) 2009-2017 Intel Corporation.</p>
<p>This program is distributed under the terms of the GNU General Public License as published by the Free Software Foundation. See the built-in help for details on the License and the lack of warranty.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ledmon/">ledmon</a></b>(8), <b><a href="/docs/linux/man/8-ledctl/">ledctl</a></b>(8)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Michal Zylowski &lt;michal.zylowski@intel.com&gt;. It may be used by others.</p>
