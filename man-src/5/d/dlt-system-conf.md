---
title: "dlt-system.conf(5)"
name: "dlt-system-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dlt-system-conf/"
description: "dlt-system.conf – DLT system process configuration file"
---

<p><b>dlt-system.conf</b> - DLT system process configuration file</p> <h2>DESCRIPTION</h2>
<p>The DLT system logging process is the central application, which logs system information from the platform. It provides the features filetransfer, syslog adapter, logging of any kind of files and procfilesystem logger. The individual features can be enabled and disabled in the configuration file.</p>
<p>The configuration file dlt-system.conf allows one to configure the different runtime behaviour of dlt-system. The configuration file is loaded during startup of dlt-system.</p>
<p>dlt-system loads by default the configuration file /etc/dlt-system.conf. An alternative configuration file can be loaded with the option -c.</p> <h2>GENERAL OPTIONS</h2> <h3>ApplicationId</h3>
<p>The application Id used for the dlt-system process.</p>
<dl> 
 
<dd> <pre>Default: SYS
    </pre> </dd>
</dl> <h2>SHELL OPTIONS</h2> <h3>ShellEnable</h3>
<p>Enable the Shell for command line injections. Be careful when you enable this feature. The user can send any kind of shell commands. The commands are executed with the rights of the dlt-system process. Dlt-system is started by default as user covesa.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h2>SYSLOG ADAPTER OPTIONS</h2> <h3>SyslogEnable</h3>
<p>If this option is set to 1, the syslog adapter feature is enabled. SyslogPort needs to be configured too if Syslog is enabled.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>SyslogContextId</h3>
<p>This value defines context id of the syslog adapter.</p>
<dl> 
 
<dd> <pre>Default: SYSL
    </pre> </dd>
</dl> <h3>SyslogPort</h3>
<p>This value defines the UDP port opened for receiving log messages from syslog. Configuration for syslog to forward log to this port is necessary. Adding this config *.* @localhost:47111 in config file of syslog (usually in /etc/rsyslog.d/50-default.conf) and restart the syslog service by command “sudo systemctl restart rsyslog.service”.</p>
<dl> 
 
<dd> <pre>Default: 47111
    </pre> </dd>
</dl> <h2>SYSTEMD JOURNAL ADAPTER OPTIONS</h2> <h3>JournalEnable</h3>
<p>Enable the Systemd Journal Adapter. This feature is only available, when dlt is compiled with the option “WITH_SYSTEMD_JOURNAL”. Dlt-system is started by default as user covesa, see dlt-system.service file. The user covesa must be added to one of the groups `adm', `wheel' or `systemd-journal' to have access to all journal entries.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>JournalContextId</h3>
<p>The Context Id of the journal adapter.</p>
<dl> 
 
<dd> <pre>Default: JOUR
    </pre> </dd>
</dl> <h3>JournalCurrentBoot</h3>
<p>Show only log entries of current boot and follow. If JournalCurrentBoot and JournalFollow are not set all persistent journal entries will be logged.</p>
<dl> 
 
<dd> <pre>Default: 1
    </pre> </dd>
</dl> <h3>JournalFollow</h3>
<p>Show only the last 10 entries and follow.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>JournalMapLogLevels</h3>
<p>Map journal log levels to DLT log levels.</p>
<dl> 
 
<dd> <pre>- 0       Emergency     DLT_LOG_FATAL
- 1       Alert         DLT_LOG_FATAL
- 2       Critical      DLT_LOG_FATAL
- 3       Error         DLT_LOG_ERROR
- 4       Warning       DLT_LOG_WARN
- 5       Notice        DLT_LOG_INFO
- 6       Informational DLT_LOG_INFO
- 7       Debug         DLT_LOG_DEBUG
Default: 1
    </pre> </dd>
</dl> <h3>JournalUseOriginalTimestamp</h3>
<p>Use the original timestamp (uptime when the event actually occurred) as DLT timestamp.</p>
<dl> 
 
<dd> <pre>Default: 1
    </pre> </dd>
</dl> <h3>JournalUseUptimeOnly</h3>
<p>Ignore the timestamp, show uptime (when the event actually occurred) only in payload.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h2>FILETRANSFER OPTIONS</h2> <h3>FiletransferEnable</h3>
<p>Enable the Filetransfer feature. 0 = disabled, 1 = enabled</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>FiletransferContextId</h3>
<p>The Context Id of the filetransfer.</p>
<dl> 
 
<dd> <pre>Default: FILE
    </pre> </dd>
</dl> <h3>FiletransferTimeStartup</h3>
<p>Time in seconds after startup of dlt-system when first file is transferred.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>FiletransferTimeoutBetweenLogs</h3>
<p>Time in seconds to wait between two file transfer logs of a single file to DLT.</p>
<dl> 
 
<dd> <pre>Default: 10
    </pre> </dd>
</dl> <h3>FiletransferDirectory</h3>
<p>You can define multiple file transfer directories. Define the directory to watch, whether to compress the file with zlib and the zlib compression level. For parsing purposes, FiletransferCompressionLevel must be the last one of three values.</p> <h3>FiletransferCompression</h3>
<p>See FiletransferDirectory option for explanation.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>FiletransferCompressionLevel</h3>
<p>See FiletransferDirectory option for explanation.</p>
<dl> 
 
<dd> <pre>Default: 5
    </pre> </dd>
</dl> <h2>LOG FILES OPTIONS</h2> <h3>LogFileEnable</h3>
<p>If this option is set to 1, the log files feature is enabled.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>LogFileFilename</h3>
<p>This value sets the full filename path to the file, which should be logged.</p> <h3>LogFileMode</h3>
<p>This value defines in which operation mode the file is logged. In mode 1 the file is only logged once when dlt-system is started. In mode 2 the file is logged regularly every time LogFileTimeDelay timer elapses. 0 = off, 1 = startup only, 2 = regular</p> <h3>LogFileTimeDelay</h3>
<p>This value is used in mode 3 and defines the number of seconds, after which the defined file is logged.</p> <h3>LogFileContextId</h3>
<p>This value defines the context id, which is used for logging the file.</p> <h2>LOG PROCESSES OPTIONS</h2> <h3>LogProcessesEnable</h3>
<p>Enable the logging of processes. 0 = disabled, 1 = enabled</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>LogProcessesContextId</h3>
<p>This value defines the context id, which is used for logging processes files.</p>
<dl> 
 
<dd> <pre>Default: PROC
    </pre> </dd>
</dl> <h3>LogProcessName</h3>
<p>This value defines the name of the process to be logged, as used in the file stat of each process. If the value is defined as *, all processes are logged.</p> <h3>LogProcessFilename</h3>
<p>This value sets the relative filename path to the file, which should be logged. The path is relative to the procfilesystem folder of the process.</p> <h3>LogProcessMode</h3>
<p>This value the defines in which operation mode this process file is logged. In mode 1 the file is only logged once when dlt-system is started. In mode 2 the file is logged regularly every time LogFileTimeDelay timer elapses. 0 = off, 1 = startup only, 2 = regular.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>LogProcessTimeDelay</h3>
<p>This value is used in mode 3 and defines the number of seconds, after which the defined procfilesystem file is logged.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Alexander Wenzel (alexander.aw.wenzel (at) bmw (dot) de)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015 BMW AG. License MPL-2.0: Mozilla Public License version 2.0 <a href="http://mozilla.org/MPL/2.0/">http://mozilla.org/MPL/2.0/</a>.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-system(1)</b>, <b>dlt-daemon(1)</b></p>
