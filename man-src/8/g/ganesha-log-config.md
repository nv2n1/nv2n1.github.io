---
title: "ganesha-log-config(8)"
name: "ganesha-log-config"
section: "8"
letter: "g"
url: "/docs/linux/man/8-ganesha-log-config/"
description: "ganesha-log-config – NFS Ganesha Log Configuration File"
---

<p>ganesha-log-config – NFS Ganesha Log Configuration File</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ganesha/ganesha.conf</code></pre><h2>DESCRIPTION</h2>
<p>NFS-Ganesha reads the configuration data from: | /etc/ganesha/ganesha.conf</p>
<p>This file lists NFS-Ganesha Log config options.</p>
<p>These options may be dynamically updated by issuing a SIGHUP to the ganesha.nfsd process.</p> <h3>LOG {}</h3>
<p>Default_log_level(token,default EVENT)</p> <p>If this option is NOT set, the fall back log level will be that specified in the -N option on the command line if that is set, otherwise the fallback level is EVENT.</p>
<p>If a SIGHUP is issued, any components not specified in LOG { COMPONENTS {} } will be reset to this value.</p><p>The log levels are:</p>
<p>NULL, FATAL, MAJ, CRIT, WARN, EVENT, INFO, DEBUG, MID_DEBUG, M_DBG, FULL_DEBUG, F_DBG</p> <dl> 
<dt><b>RPC_Debug_Flags(uint32, range 0 to UINT32_MAX, default 7)</b></dt> 
<dd>Debug flags for TIRPC (default 7 matches log level default EVENT). <p>These flags are only used if the TIRPC component is set to DEBUG</p> </dd> 
<dt><b>Display_UTC_Timestamp(bool, default false)</b></dt> 
<dd>Flag to enable displaying UTC date/time in log messages instead of localtime.</dd> 
<dt><b>Match_Policy(token, default MATCH_ANY)</b></dt> 
<dd>Specifies how conditional logging rules are evaluated when Clients and/or Exports are configured.</dd>
</dl> <dl> 
<dt><b>MATCH_ANY</b></dt> 
<dd>Enable conditional logging if either the client OR the export matches.</dd> 
<dt><b>MATCH_ALL</b></dt> 
<dd>Enable conditional logging only if both the client AND the export match.</dd>
</dl>
<h3>LOG { COMPONENTS {} }</h3> <dl> 
<dt><b>Default_log_level(token,default EVENT)</b></dt> 

</dl> <dl> 
<dt><b>These entries are of the form:</b></dt> 
<dd>COMPONENT = LEVEL;</dd> 
<dt><b>The components are:</b></dt> 
<dd>ALL, LOG, MEMLEAKS, FSAL, NFSPROTO, RECOVERY, NFS_V4, EXPORT, FILEHANDLE, DISPATCH, MDCACHE, MDCACHE_LRU, HASHTABLE, HASHTABLE_CACHE, DUPREQ, INIT, MAIN, IDMAPPER, NFS_READDIR, NFS_V4_LOCK, CONFIG, CLIENTID, SESSIONS, PNFS, RW_LOCK, NLM, TIRPC, NFS_CB, THREAD, NFS_V4_ACL, STATE, 9P, 9P_DISPATCH, FSAL_UP, DBUS, NFS_MSK, XPRT</dd> 
<dt><b>Some synonyms are:</b></dt> 
<dd>FH = FILEHANDLE HT = HASHTABLE CACHE_INODE_LRU = MDCAHCE_LRU CACHE_INODE = MDCACHE INODE_LRU = MDCAHCE_LRU INODE = MDCACHE DISP = DISPATCH LEAKS = MEMLEAKS NFS3 = NFSPROTO NFS4 = NFS_V4 HT_CACHE = HASHTABLE_CACHE NFS_STARTUP = INIT NFS4_LOCK = NFS_V4_LOCK NFS4_ACL = NFS_V4_ACL 9P_DISP = 9P_DISPATCH</dd> 
<dt><b>The log levels are:</b></dt> 
<dd>NULL, FATAL, MAJ, CRIT, WARN, EVENT, INFO, DEBUG, MID_DEBUG, M_DBG, FULL_DEBUG, F_DBG <p>default none</p> </dd>
</dl>
<p>ALL is a special component that when set, sets all components to the specified value, overriding any that are explicitly set. Note that if ALL is then removed from the config and SIGHUP is issued, all components will revert to what is explicitly set, or Default_Log_Level if that is specified, or the original log level from the -N command line option if that was set, or the code default of EVENT.</p>
<p>TIRPC is a special component that also sets the active RPC_Debug_Flags. If the level for TIRPC is DEBUG or MID_DEBUG, the custom RPC_Debug_Flags set by that parameter will be used, otherwise flags will depend on the level the TIRPC component is set to:</p> <p>NULL or FATAL: 0</p><p>CRIT or MAJ: TIRPC_DEBUG_FLAG_ERROR</p>
<p>WARN: TIRPC_DEBUG_FLAG_ERROR | TIRPC_DEBUG_FLAG_WARN</p>
<p>EVENT or INFO: TIRPC_DEBUG_FLAG_ERROR | TIRPC_DEBUG_FLAG_WARN | TIRPC_DEBUG_FLAG_EVENT</p>
<p>DEBUG or MID_DEBUG: RPC_Debug_Flags</p>
<p>FULL_DEBUG: 0xffffffff</p>
<h3>LOG { CONDITIONAL {} }</h3>
<p>Conditional logging allows selective override of log levels for specific clients or exports, while all other traffic continues to use the global COMPONENTS settings. This mechanism is useful for debugging targeted activity without increasing verbosity system-wide.</p>
<p>How It Works</p>
<p>Global Filtering (COMPONENTS block) All requests are first evaluated against the log levels defined in the top-level COMPONENTS block.These levels serve as the default for all clients and exports.</p>
<p>Conditional Overrides (Conditional block) The Conditional block provides a way to override component log levels only for the clients or exports explicitly listed.</p>
<p>If a request matches a client and/or export mentioned in the Conditional block: → Logging levels defined inside Conditional apply.</p>
<p>If a request does not match any entry in the Conditional block: → Logging uses only the global COMPONENTS settings.</p>
<p>This behavior ensures that only selected traffic receives more or less verbose logging, while all remaining traffic follows the normal log-level configuration.</p>
<p>Example:</p> 
<pre>LOG {
  COMPONENTS {
    FSAL = WARN;
    NFS4 = CRIT;
  }
  Match_Policy = MATCH_ANY;
  Conditional {
    Clients = 192.0.2.25;
    Exports = 101;
    COMPONENT_ALL = EVENT;
    NFS4 = DEBUG;
  }
}
</pre>
<p>Explanation:</p> 
<pre>* Requests originating from client/export inside the Conditional block
  are logged strictly according to conditional components (e.g. NFS4 = DEBUG,
  ALL = EVENT).
* Requests from all other clients or exports are logged strictly according to
  the top-level COMPONENTS block (e.g., FSAL = WARN, NFS4 = CRIT).
</pre>
<p><b>Clients(client list, default: empty)</b></p> <ul> <li>Client list entries can take on one of the following forms. This parameter may be repeated to extend the list.</li> <li>x.x.x.x IPv6 addresses are only allowed</li>
</ul>
<dl> 
<dt><b>Exports(Export list, default: empty)</b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Export list entries can take list of Export_IDs.</dd>
</dl>
<dl> 
<dt><b>COMPONENT = LEVEL</b></dt> 
<dd>The components are:</dd>
</dl> <p>ALL, LOG, MEMLEAKS, FSAL, NFSPROTO, NFS_V4, EXPORT, FILEHANDLE, DISPATCH, MDCACHE, MDCACHE_LRU, HASHTABLE, HASHTABLE_CACHE, DUPREQ, INIT, MAIN, IDMAPPER, NFS_READDIR, NFS_V4_LOCK, CONFIG, CLIENTID, SESSIONS, PNFS, RW_LOCK, NLM, TIRPC, NFS_CB, THREAD, NFS_V4_ACL, STATE, 9P, 9P_DISPATCH, FSAL_UP, DBUS, NFS_MSK, XPRT</p><p>Some synonyms are:</p>
<p>FH = FILEHANDLE HT = HASHTABLE CACHE_INODE_LRU = MDCAHCE_LRU CACHE_INODE = MDCACHE INODE_LRU = MDCAHCE_LRU INODE = MDCACHE DISP = DISPATCH LEAKS = MEMLEAKS NFS3 = NFSPROTO NFS4 = NFS_V4 HT_CACHE = HASHTABLE_CACHE NFS_STARTUP = INIT NFS4_LOCK = NFS_V4_LOCK NFS4_ACL = NFS_V4_ACL 9P_DISP = 9P_DISPATCH</p> <dl> 
<dt><b>The log levels are:</b></dt> 
<dd>NULL, FATAL, MAJ, CRIT, WARN, EVENT, INFO, DEBUG, MID_DEBUG, M_DBG, FULL_DEBUG, F_DBG], default FULL_DEBUG</dd>
</dl>
<p>ALL is a special component that when set, sets all components to the specified value, overriding any that are explicitly set. default is set to FULL_DEBUG. COMPONENT_ALL in Conditional acts as fallback for any unspecified components.</p><h3>LOG { FACILITY {} }</h3>
<p>This block may be repeated to configure multiple log facilities.</p>
<p><b>name(string, no default)</b></p>
<p><b>destination(string, no default, must be supplied)</b></p> <dl> 
<dt><b>max_level(token,default FULL_DEBUG)</b></dt> 
<dd>The log levels are:</dd>
</dl> <p>NULL, FATAL, MAJ, CRIT, WARN, EVENT, INFO, DEBUG, MID_DEBUG, M_DBG, FULL_DEBUG, F_DBG</p><p><b>headers(token, values [none, component, all], default all)</b></p>
<p><b>enable(token, values [idle, active, default], default idle)</b></p> <h3>LOG { FORMAT {} }</h3> <dl> 
<dt><b>date_format(enum,default ganesha)</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>ganesha, true, local, 8601, ISO-8601, ISO 8601, ISO, syslog, syslog_usec, false, none, user_defined</dd>
</dl>
<dl> 
<dt><b>time_format(enum,default ganesha)</b></dt> 

</dl> <dl> 
<dt><b>Possible values:</b></dt> 
<dd>ganesha, true, local, 8601, ISO-8601, ISO 8601, ISO, syslog, syslog_usec, false, none, user_defined</dd>
</dl>
<p><b>user_date_format(string, no default)</b></p>
<p><b>user_time_format(string, no default)</b></p>
<p><b>EPOCH(bool, default true)</b></p>
<p><b>CLIENTIP(bool, default false)</b></p>
<p><b>HOSTNAME(bool, default true)</b></p>
<p><b>PROGNAME(bool, default true)</b></p>
<p><b>PID(bool, default true)</b></p>
<p><b>THREAD_NAME(bool, default true)</b></p>
<p><b>FILE_NAME(bool, default true)</b></p>
<p><b>LINE_NUM(bool, default true)</b></p>
<p><b>FUNCTION_NAME(bool, default true)</b></p>
<p><b>COMPONENT(bool, default true)</b></p>
<p><b>LEVEL(bool, default true)</b></p>
<p><b>OP_ID(bool, default false)</b></p>
<p><b>CLIENT_REQ_XID(bool, default false)</b></p>
<p><b>LOG_INDEX(bool, default false)</b></p>
<p><b>LOG_INDEX_WRAP_AROUND(uint32_t, default 100000)</b></p> <h3>LOG { ROTATE {} }</h3> <dl> 
<dt><b>size_kb(uint32_t, default 0)</b></dt> 
<dd>Rotate the log file when the size in KB exceeds this value, if zero, do not rotate based on size.</dd> 
<dt><b>time_sec(uint32_t, default 0)</b></dt> 
<dd>Rotate the log file when the time in seconds exceeds this value, if zero, do not rotate based on time.</dd>
</dl><h2>SEE ALSO</h2>
<p>ganesha-config(8)</p>
