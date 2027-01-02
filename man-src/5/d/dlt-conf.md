---
title: "dlt.conf(5)"
name: "dlt-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dlt-conf/"
description: "dlt.conf – DLT daemon configuration file"
---

<p><b>dlt.conf</b> - DLT daemon configuration file</p> <h2>DESCRIPTION</h2>
<p>The DLT daemon is the central application which gathers logs and traces from different applications, stores them temporarily or permanently and transfers them to a DLT client application, which could run directly on the COVESA system or more likely on some external tester device.</p>
<p>The configuration file dlt.conf allows one to configure the different runtime behaviour of the dlt-daemon. It is loaded during startup of dlt-daemon.</p> <h2>GENERAL OPTIONS</h2> <h3>Verbose</h3>
<p>Start daemon in debug mode, so that all internal debug information is printed out on the console.</p>
<dl> 
 
<dd> <pre>Default: Off
    </pre> </dd>
</dl> <h3>Daemonize</h3>
<p>If set to 1 DLT daemon is started in background as daemon. This option is only needed in System V init systems. In systemd based startup systems the daemon is started by spawning own process.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>SendSerialHeader</h3>
<p>If set to 1 DLT daemon sends each DLT message to the client with prepanding the serial header “DLS0x01”.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>SendContextRegistration</h3>
<p>If set to 1 each context which is registered from an application in the DLT daemon generates a message to inform the DLT client about the new context.</p>
<dl> 
 
<dd> <pre>Default: 1
    </pre> </dd>
</dl> <h3>SendMessageTime</h3>
<p>If set to 1 DLt daemon sends each second a DLT control message to the client with the current timestamp from the system.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>ECUId</h3>
<p>This value sets the ECU Id, which is sent with each DLT message.</p>
<dl> 
 
<dd> <pre>Default: ECU1
    </pre> </dd>
</dl> <h3>SharedMemorySize</h3>
<p>This value sets the size of the shared memory, which is used to exchange DLT messages between applications and daemon. This value is defined in bytes. If this value is changed the system must be rebooted to take effect.</p>
<dl> 
 
<dd> <pre>Default: 100000
    </pre> </dd>
</dl> <h3>PersistanceStoragePath</h3>
<p>This is the directory path, where the DLT daemon stores its runtime configuration. Runtime configuration includes stored log levels, trace status and changed logging mode.</p>
<dl> 
 
<dd> <pre>Default: /tmp
    </pre> </dd>
</dl> <h3>LoggingMode</h3>
<p>The logging console for internal logging of dlt-daemon. 0 = log to stdout, 1 = log to syslog, 2 = log to file (see LoggingFilename), 3 = log to stderr</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>LoggingLevel</h3>
<p>The internal log level, up to which logs are written. LOG_EMERG = 0, LOG_ALERT = 1, LOG_CRIT = 2, LOG_ERR = 3, LOG_WARNING = 4, LOG_NOTICE = 5, LOG_INFO = 6, LOG_DEBUG = 7</p>
<dl> 
 
<dd> <pre>Default: 6
    </pre> </dd>
</dl> <h3>LoggingFilename</h3>
<p>If LoggingMode is set to 2 logs are written to the file path given here.</p>
<dl> 
 
<dd> <pre>Default: /tmp/dlt.log
    </pre> </dd>
</dl> <h3>EnableLoggingFileLimit</h3>
<p>Only relevant for logging in file (LoggingMode = 2). If EnableLoggingFileLimit is set to 0, the daemon logs to one logging file without any size limit. If EnableLoggingFileLimit is set to 1, the daemon considers the size limits configured by LoggingFileSize and LoggingFileMaxSize. If the limits are configured accordingly, multiple log files are used.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>LoggingFileSize</h3>
<p>Only considered for logging in file (LoggingMode = 2) and EnableLoggingFileLimit = 1. Maximum size in bytes of one logging file.</p>
<dl> 
 
<dd> <pre>Default: 250000
    </pre> </dd>
</dl> <h3>LoggingFileMaxSize</h3>
<p>Only considered for logging in file (LoggingMode = 2) and EnableLoggingFileLimit = 1. Maximum size in bytes of all logging files.</p>
<dl> 
 
<dd> <pre>Default: 1000000
    </pre> </dd>
</dl> <h3>TimeOutOnSend</h3>
<p>Socket timeout in seconds for sending to clients.</p>
<dl> 
 
<dd> <pre>Default: 4
    </pre> </dd>
</dl> <h3>RingbufferMinSize</h3>
<p>The minimum size of the Ringbuffer, used for storing temporary DLT messages, until client is connected.</p>
<dl> 
 
<dd> <pre>Default: 500000
    </pre> </dd>
</dl> <h3>RingbufferMaxSize</h3>
<p>The max size of the Ringbuffer, used for storing temporary DLT messages, until client is connected.</p>
<dl> 
 
<dd> <pre>Default: 10000000
    </pre> </dd>
</dl> <h3>RingbufferStepSize</h3>
<p>The step size the Ringbuffer is increased, used for storing temporary DLT messages, until client is connected.</p>
<dl> 
 
<dd> <pre>Default: 500000
    </pre> </dd>
</dl> <h3>Daemon FIFOSize</h3>
<p>The size of Daemon FIFO (MinSize: depend on pagesize of system, MaxSize: please check /proc/sys/fs/pipe-max-size) This is only supported for Linux.</p>
<dl> 
 
<dd> <pre>Default: 65536
    </pre> </dd>
</dl> <h3>ContextLogLevel</h3>
<p>Initial log-level that is sent when an application registers. DLT_LOG_OFF = 0, DLT_LOG_FATAL = 1, DLT_LOG_ERROR = 2, DLT_LOG_WARN = 3, DLT_LOG_INFO = 4, DLT_LOG_DEBUG = 5, DLT_LOG_VERBOSE = 6</p>
<dl> 
 
<dd> <pre>Default: 4
    </pre> </dd>
</dl> <h3>ContextTraceStatus</h3>
<p>Initial trace-status that is sent when an application registers. DLT_TRACE_STATUS_OFF = 0, DLT_TRACE_STATUS_ON = 1</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>ForceContextLogLevelAndTraceStatus</h3>
<p>Force log level and trace status of contexts to not exceed “ContextLogLevel” and “ContextTraceStatus”. If set to 1 (ON) whenever a context registers or changes the log-level it has to be lower or equal to ContextLogLevel.</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>InjectionMode</h3>
<p>If set to 0, the injection mode (see here) is disabled.</p>
<dl> 
 
<dd> <pre>Default: 1
    </pre> </dd>
</dl> <h2>GATEWAY CONFIGURATION</h2> <h3>GatewayMode</h3>
<p>Enable Gateway mode</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>GatewayConfigFile</h3>
<p>Read gateway configuration from another location</p>
<dl> 
 
<dd> <pre>Default: /etc/dlt_gateway.conf
    </pre> </dd>
</dl> <h2>Permission configuration</h2>
<p>DLT daemon runs with e.g. User: covesa_dlt Group: covesa_dlt</p>
<p>DLT user applications run with different user and group than dlt-daemon but with supplimentory group: dlt_user_apps_group</p>
<p>/dlt FIFO will be created by dlt-daemon with User: covesa_dlt Group: dlt_user_apps_group Permission: 620</p>
<p>so that only dlt-daemon can read and only processes in dlt_user_apps_group can write.</p>
<p>/dltpipes will be created by dlt-daemon with User: covesa_dlt Group: covesa_dlt Permission: 3733 (i.e Sticky bit and SGID turned on)</p>
<p>/dltpipes/dlt FIFO will be created by dlt application (user lib) with User: Group: covesa_dlt (inherited from dltpipes/ due to SGID) Permission: 620</p>
<p>Thus DLT user applications (and also or attackers) can create the dlt FIFO (for communication from dlt-daemon to DLT user application) under /dltpipes/. Since sticky bit is set the applications who creates the FIFO can only rename/delete it.</p>
<p>Since SGID of /dltpipes is set the group of dlt FIFO will be covesa_dlt which enables dlt daemon to have write permission on all the dlt FIFO.</p>
<p>One dlt user application cannot access dlt FIFO created by other dlt user application(if they run with different user).</p>
<p>Owner group of daemon FIFO directory(Default: /tmp/dlt) (If not set, primary group of dlt-daemon process is used). Application should have write permission to this group for tracing into dlt. For this opton to work, dlt-daemon should have this group in it’s supplementary group.</p> <h3>DaemonFifoGroup</h3>
<p>Owner group of daemon FIFO directory (If not set, primary group of dlt-daemon process is used) Application should have write permission to this group for tracing into dlt For this opton to work, dlt-daemon should have this group in it’s Supplementary group</p>
<dl> 
 
<dd> <pre>Default: group of dlt-daemon process (/tmp/dlt)
    </pre> </dd>
</dl> <h2>CONTROL APPLICATION OPTIONS</h2> <h3>ControlSocketPath</h3>
<p>Path to control socket.</p>
<dl> 
 
<dd> <pre>Default: /tmp/dlt-ctrl.sock
    </pre> </dd>
</dl> <h2>OFFLINE TRACE OPTIONS</h2> <h3>OfflineTraceDirectory</h3>
<p>Store DLT messages to local directory, if not set offline Trace is off.</p>
<dl> 
 
<dd> <pre>Default: /tmp
    </pre> </dd>
</dl> <h3>OfflineTraceFileSize</h3>
<p>This value defines the max size of a offline trace file, if offline trace is enabled. This value is defined in bytes. If the files size of the current used log file is exceeded, a new log file is created.</p>
<dl> 
 
<dd> <pre>Default: 1000000
    </pre> </dd>
</dl> <h3>OfflineTraceMaxSize</h3>
<p>This value defines the max offline Trace memory size, if offline trace is enabled. This value is defined in bytes. If the overall offline trace size is exceeded, the oldest log files are deleted, until a new trace file fits the overall offline trace max size.</p>
<dl> 
 
<dd> <pre>Default: 4000000
    </pre> </dd>
</dl> <h3>OfflineTraceFileNameTimestampBased</h3>
<p>Filename timestamp based or index based. 1 = timestamp based, 0 = index based</p>
<dl> 
 
<dd> <pre>Default: Function is disabled
    </pre> </dd>
</dl> <h2>LOCAL CONSOLE OUTPUT OPTIONS</h2> <h3>PrintASCII</h3>
<p>Prints each received DLT message from the application in ASCII to the local console. This option should only be anabled for debugging purpose.</p>
<dl> 
 
<dd> <pre>Default: Function is disabled
    </pre> </dd>
</dl> <h3>PrintHex</h3>
<p>Prints each received DLT message from the application in ASCII to the local console. The payload is printed in Hex. This option should only be anabled for debugging purpose.</p>
<dl> 
 
<dd> <pre>Default: Function is disabled
    </pre> </dd>
</dl> <h3>PrintHeadersOnly</h3>
<p>Prints each received DLT message from the application in ASCII to the local console. Only the header is printed. This option should only be anabled for debugging purpose.</p>
<dl> 
 
<dd> <pre>Default: Function is disabled
    </pre> </dd>
</dl> <h2>SERIAL CLIENT OPTIONS</h2> <h3>RS232DeviceName</h3>
<p>If this value is set to a serial device name, e.g. /dev/ttyS0, a serial port is used for logging to a client.</p>
<dl> 
 
<dd> <pre>Default: Serial port for logging is disabled
    </pre> </dd>
</dl> <h3>RS232Baudrate</h3>
<p>The used serial baud rate, if serial logging is enabled. The RS232DeviceName must be set to enable serial logging.</p>
<dl> 
 
<dd> <pre>Default: 115200
    </pre> </dd>
</dl> <h3>RS232SyncSerialHeader</h3>
<p>If serial logging is enabled, each received DLT message is checked to contain a serial header. If the DLT message contains no serial header, the message is ignored.</p>
<dl> 
 
<dd> <pre>Default: Function is disabled
    </pre> </dd>
</dl> <h2>TCP CLIENT OPTIONS</h2> <h3>TCPSyncSerialHeader</h3>
<p>Each received DLT message on a TCP connection is checked to contain a serial header. If the DLT message contains no serial header, the message is ignored.</p>
<dl> 
 
<dd> <pre>Default: Function is disabled
    </pre> </dd>
</dl> <h2>ECU SOFTWARE VERSION OPTIONS</h2> <h3>SendECUSoftwareVersion</h3>
<p>Periodically send ECU version info. 0 = disabled, 1 = enabled</p>
<dl> 
 
<dd> <pre>Default: Function is disabled
    </pre> </dd>
</dl> <h2>PathToECUSoftwareVersion</h2>
<p>Absolute path to file storing version information - if disabled the DLT version will be send.</p>
<dl> 
 
<dd> <pre>Default: Function is disabled.
    </pre> </dd>
</dl>  <h2>SendTimezone</h2>
<p>Periodically send timezone info. 0 = disabled, 1 = enabled</p>
<dl> 
 
<dd> <pre>Default: Function is disabled
    </pre> </dd>
</dl> <h2>OFFLINE LOGSTORAGE OPTIONS</h2> <h3>OfflineLogstorageMaxDevices</h3>
<p>Maximum devices to be used as offline logstorage devices. 0 = disabled, 1 .. DLT_OFFLINE_LOGSTORAGE_MAX_DEVICES</p>
<dl> 
 
<dd> <pre>Default: 0 (Function is disabled)
    </pre> </dd>
</dl> <h3>OfflineLogstorageDirPath</h3>
<p>Path to store DLT offline log storage messages.</p>
<dl> 
 
<dd> <pre>Default: off
    </pre> </dd>
</dl> <h3>OfflineLogstorageTimestamp</h3>
<p>Appends timestamp in log file name. 0 = disabled, 1 = enabled</p>
<dl> 
 
<dd> <pre>Default: 0
    </pre> </dd>
</dl> <h3>OfflineLogstorageDelimiter</h3>
<p>Appends delimiter in log file name, only punctuation characters allowed.</p>
<dl> 
 
<dd> <pre>Default: _
    </pre> </dd>
</dl> <h3>OfflineLogstorageMaxCounter</h3>
<p>Wrap around value for log file count in file name.</p>
<dl> 
 
<dd> <pre>Default: UINT_MAX
    </pre> </dd>
</dl> <h3>OfflineLogstorageCacheSize</h3>
<p>Maximal used memory for log storage cache in KB.</p>
<dl> 
 
<dd> <pre>Default: 30000 KB
    </pre> </dd>
</dl> <h3>UDPConnectionSetup</h3>
<p>Enable or disable UDP connection. 0 = disabled, 1 = enabled</p> <h3>UDPMulticastIPAddress</h3>
<p>The address on which daemon multicasts the log messages</p> <h3>UDPMulticastIPPort</h3>
<p>The Multicase IP port. Default: 3491</p> <h2>AUTHOR</h2>
<p>Alexander Wenzel (alexander.aw.wenzel (at) bmw (dot) de)</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2015 BMW AG. License MPL-2.0: Mozilla Public License version 2.0 <a href="http://mozilla.org/MPL/2.0/">http://mozilla.org/MPL/2.0/</a>.</p> <h2>BUGS</h2>
<p>See Github issue: <a href="https://github.com/COVESA/dlt-daemon/issues">https://github.com/COVESA/dlt-daemon/issues</a></p> <h2>SEE ALSO</h2>
<p><b>dlt-daemon(1)</b>, <b>dlt-system(1)</b></p>
