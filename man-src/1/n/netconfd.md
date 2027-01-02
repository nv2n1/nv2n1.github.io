---
title: "netconfd(1)"
name: "netconfd"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netconfd/"
description: "netconfd – YANG-based NETCONF-over-SSH server"
---

<p>netconfd – YANG-based NETCONF-over-SSH server</p>
 <h2>SYNOPSIS</h2>
<pre><code>   netconfd [parameter=value...]
   netconfd --help [brief | normal | full]
   netconfd --version</code></pre><h2>DESCRIPTION</h2>
<p><b>netconfd</b> is a YANG-based NETCONF server, which can be used with an SSH server such as OpenSSH. This version of netconfd supports the YANG data modeling language defined in <b>RFC 6020</b>.</p> <h2>USAGE</h2>
<p>Parameters can be entered in any order, and have the form:</p>
<p> <br/> <b>[start] name [separator [value]]</b></p>
<p>where:</p>
<p> <br/> <b>start</b> == 0, 1, or 2 dashes (foo, -foo, --foo)</p>
<p> <br/> <b>name</b> == parameter name</p>
<pre>         Parameter name completion will be attempted 
         if a partial name is entered.
</pre><p><br/> <b>separator</b> == whitespace or equals sign (foo=bar, foo bar)</p><p> <br/> <b>value</b> == string value for the parameter.</p>
<pre>         Strings with whitespace need to be double quoted 
         (--foo=&quot;some string&quot;)
</pre><p>Some examples of valid command line parameters:</p><pre>   foo=3
   -foo=3
   --foo=3
   foo 3
   foo=fred
   --foo &quot;fred flintstone&quot;</pre>
<p>Partial parameter names can be entered if they are unique.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--<b>access-control</b>=enum</dt> 
<dd>Controls how the ietf-netconf-acm access control model will be enforced during server operation. <pre> Enum values:
    enforcing:
      All configured access control rules will be
      enforced.
    permissive:
      All configured access control rules will be
      enforced for write and execute requests.
      All read requests will be allowed, unless
      the requested object contains the
      'nacm:very-secure' extension.  In that case,
      all configured access control rules will
      be enforced.
   disabled:
      All read, write, and execute requests will be
      allowed, unless the object contains the
      'nacm:secure' or 'nacm:very-secure' extension.
      If the 'nacm:secure' extension is in effect,
      then all configured access control rules
      will be enforced for write and execute requests.
      If the 'nacm:very-secure' extension is in effect,
      then all configured access control rules
      will be enforced for all requests.
      Use this mode with caution.
   off:
      All access control enforcement is disabled.
      Use this mode with extreme caution.</pre> </dd> 
<dt>--<b>audit-log</b>=filespec</dt> 
<dd>Filespec for the server audit log file to use in addition to the normal log file or STDOUT.</dd> 
<dt>--<b>audit-log-append</b></dt> 
<dd>If present, the audit log will be appended not over-written. If not, the audit log will be over-written. Only meaningful if the 'audit-log' parameter is also present.</dd> 
<dt>--<b>config</b>=filespec</dt> 
<dd>The name of the configuration file to use. Any parameter except this one can be set in the config file. The default config file <i>/etc/yuma/netconfd.conf</i> will not be checked if this parameter is present.</dd> 
<dt>--<b>datapath</b>=list</dt> 
<dd>Internal file search path for configuration data files. Overrides the YUMA_DATAPATH environment variable. This parameter affects the search for the startup configuration file (default: startup-cfg.xml).</dd> 
<dt>--<b>default-style</b>=enum</dt> 
<dd>Selects the type of filtering behavior the server will advertise as the 'basic' behavior in the 'with-defaults' capability. The server will use this default handling behavior if the 'with-defaults' parameter is not explicitly set. <p>Also, when saving a configuration to NV-storage, this value will be used for filtering defaults from the saved configuration.</p> <pre>  Enum values:
     report-all: report all values
     trim: remove leafs containing the YANG
        default value
     explicit: report only the nodes that have
        been created by the client or the server.
        This is the default value.</pre> </dd> 
<dt>--<b>delete-empty-npcontainers</b>=boolean</dt> 
<dd>Selects whether the server will keep or delete empty non-presence containers in the running and startup configurations. Set to true to delete these containers, and false to keep them. Default: false. This parameter is deprecated! It is ignored by the server!</dd> 
<dt>--<b>deviation</b>=string</dt> 
<dd>This parameter identifies a YANG module that should only be checked for deviation statements for external modules. These will be collected and applied to the real module(s) being processed. <p>Deviations are applied as patches to the target module. Since they are not identified in the target module at all (ala imports), they have to be specified explicitly, so they will be correctly processed. Zero or more instances of this parameter are allowed.</p> </dd> 
<dt>--<b>eventlog-size</b>=number</dt> 
<dd>Specifies the maximum number of notification events that will be saved in the notification replay buffer. The oldest entries will be deleted first. The default value is 1000.</dd> 
<dt>--<b>feature-disable</b>=module:feature</dt> 
<dd>Identifies a feature which should be considered disabled. Zero or more entries are allowed.</dd> 
<dt>--<b>feature-enable-default</b>=boolean</dt> 
<dd>If true (the default), then features will be enabled by default. If false, then features will be disabled by default.</dd> 
<dt>--<b>feature-enable</b>=module:feature</dt> 
<dd>Identifies a feature which should be considered enabled. Zero or more entries are allowed.</dd> 
<dt>--<b>hello-timeout</b>=number</dt> 
<dd>Specifies the number of seconds that a session may exist before the hello PDU is received. A session will be dropped if no hello PDU is received before this number of seconds elapses. <p>If this parameter is set to zero, then the server will wait forever for a hello message, and not drop any sessions stuck in 'hello-wait' state.</p> <p>Setting this parameter to zero may permit denial of service attacks, since only a limited number of concurrent sessions are supported by the server. (range 0 | 10 .. 3600). The default value is 600 seconds (10 minutes).</p> </dd> 
<dt>--<b>help</b></dt> 
<dd>Print this help text and exit. The help-mode choice (--brief, --normal, or --full) may also be present to control the amount of help text printed.</dd> 
<dt>--<b>home</b>=dirspec</dt> 
<dd>Directory specification for the home directory to use instead of HOME.</dd> 
<dt>--<b>idle-timeout</b>=number</dt> 
<dd>Specifies the number of seconds that a session may remain idle without issuing any RPC requests. A session will be dropped if it is idle for an interval longer than this number of seconds. <p>Sessions that have a notification subscription active are never dropped.</p> <p>If this parameter is set to zero, then the server will never drop a session because it is idle. (range 0 | 10 .. 360000). The default value is 3600 seconds (1 hour).</p> </dd> 
<dt>--<b>indent</b>=number</dt> 
<dd>Number of spaces to indent (0..9) in formatted output. The default is 2 spaces.</dd> 
<dt>--<b>log</b>=filespec</dt> 
<dd>Filespec for the log file to use instead of STDOUT. If this string begins with a '~' character, then a username is expected to follow or a directory separator character. If it begins with a '$' character, then an environment variable name is expected to follow.</dd> 
<dt>--<b>log-append</b></dt> 
<dd>If present, the log will be appended not over-written. If not, the log will be over-written. Only meaningful if the <b>log</b> parameter is also present.</dd> 
<dt>--<b>log-level</b>=enum</dt> 
<dd>Sets the debug logging level for the program.</dd> 
<dt>--<b>max-burst</b>=number</dt> 
<dd>Specifies the maximum number of notifications that should be sent to one session, within a one second time interval. The value 0 indicates that the server should not limit notification bursts at all. The default value is 10.</dd> 
<dt>--<b>modpath</b>=list</dt> 
<dd>Directory search path for YANG and YIN files. Overrides the YUMA_MODPATH environment variable.</dd> 
<dt>--<b>module</b>=string</dt> 
<dd>YANG or YIN source module name to load at startup. The server will attempt to load the specified module and its corresponding server instrumentation library (SIL) . <p>If this string represents a filespec, ending with the <b>.yang</b> or <b>.yin</b> extension, then only that file location will be checked.</p> <p>If this string represents a module name, then the module search path will be checked for a file the <b>.yang</b> or <b>.yin</b> extension.</p> <p>If this string begins with a '~' character, then a username is expected to follow or a directory separator character. If it begins with a '$' character, then an environment variable name is expected to follow.</p> <pre>      ~/some/path ==&gt; &lt;my-home-dir&gt;/some/path
      ~fred/some/path ==&gt; &lt;fred-home-dir&gt;/some/path
      $workdir/some/path ==&gt; &lt;workdir-env-var&gt;/some/path</pre> </dd> 
<dt>--<b>ncxserver-sockname</b>=path</dt> 
<dd>Overrides the default /tmp/ncxserver.sock UNIX socket name netconfd listens on for incoming connections. You have to add corresponding entry to /etc/ssh/sshd_config e.g.: <pre>...
Port 1830
Subsystem netconf
...</pre> </dd> 
<dt>--<b>port</b>=number</dt> 
<dd>Specifies the TCP ports that the server will accept connections from. These ports must also be configured in the /etc/ssh/sshd_config file for the SSH master server to accept the connection and invoke the netconf subsystem. <p>Up to 4 port numbers can be configured.</p> <p>If any ports are configured, then only those values will be accepted by the server.</p> <p>If no ports are configured, then the server will accept connections on the netconf-ssh port (tcp/830).</p> </dd> 
<dt>--<b>protocols</b>=bits</dt> 
<dd>Specifies which NETCONF protocol versions the server will attempt to use. The empty set is not allowed. The values 'netconf1.0' and 'netconf1.1' are supported. The default is to enable both NETCONF protocol versions.</dd> 
<dt>--<b>runpath</b>=pathlist</dt> 
<dd>Internal file search path for executable modules. Overrides the YUMA_RUNPATH environment variable.</dd> 
<dt>--<b>running-error</b>=enum</dt> 
<dd>If 'stop', then errors in the running configuration will be treated as fatal errors. If 'continue', the server will attempt to continue if any validataion errors are found in the running configuration at startup. The default is 'stop'.</dd> 
<dt>--<b>startup</b>=filespec</dt> 
<dd>The full or relative filespec of the startup config file to use. If present, overrides the default startup config file name 'startup-cfg.xml', This will also override the YUMA_DATAPATH environment variable and the datapath CLI parameter, if the first character is the forward slash '/', indicating an absolute file path. If this parameter is present, then the --no-startup and --factory-startup parameters cannot be present. This is the default, which will cause startup-cfg.xml to be used if not present.</dd> 
<dt>--<b>no-startup</b></dt> 
<dd>If present, do not load the startup config file. Use only factory default values instead. Does not affect the startup.cfg file, if present. If this parameter is present, then the --startup or --factory-startup parameter cannot be present.</dd> 
<dt>--<b>factory-startup</b></dt> 
<dd>Force the system to use the factory configuration and delete the startup config file if it exists. Force the NV-storage startup to contain the factory default configuration. If this parameter is present, then the --no-startup and --startup parameters cannot be present.</dd> 
<dt>--<b>startup-error</b>=enum</dt> 
<dd>If 'stop', then any errors in the startup configuration will be treated as fatal errors. If 'continue', the server will attempt to continue if any errors are found in the database loaded from NV-storage to running at boot-time. The default is 'stop'.</dd> 
<dt>--<b>subdirs</b>=boolean</dt> 
<dd>If false, the file search paths for modules, scripts, and data files will not include sub-directories if they exist in the specified path. <p>If true, then these file search paths will include sub-directories, if present. Any directory name beginning with a dot (<b>.</b>) character, or named <b>CVS</b>, will be ignored. This is the default mode.</p> </dd> 
<dt>--<b>superuser</b>=string</dt> 
<dd>The user name to use as the superuser account. Any session associated with this user name will bypass all access control enforcement. See ietf-netconf-acm.yang for more details. There is no default value.</dd> 
<dt>--<b>system-sorted</b>=boolean</dt> 
<dd>Indicates whether ordered-by system leaf-lists and lists will be kept in sorted order. The default is true.</dd> 
<dt>--<b>target</b>=enum</dt> 
<dd>Specifies the database to use as the target of edit-config operations. <pre>  Enum values:
    running:
      Write to the running config and support the
      :writable-running capability.
    candidate:
      Write to the candidate config and support the
      :candidate and :confirmed-commit capabilities.</pre> </dd> 
<dt>--<b>usexmlorder</b></dt> 
<dd>If present, then XML element order will be enforced. Otherwise, XML element order errors will not be generated if possible. Default is no enforcement of strict XML order.</dd> 
<dt>--<b>version</b></dt> 
<dd>Print the program version string and exit.</dd> 
<dt>--<b>validate-config-only</b></dt> 
<dd>If present, netconfd acts as command line YANG configuration validator. Load the YANG schema modules, validate the startup configuration and exit without opening socket and listening for incoming sessions.</dd> 
<dt>--<b>warn-idlen</b>=number</dt> 
<dd>Control whether identifier length warnings will be generated. The value zero disables all identifier length checking. If non-zero, then a warning will be generated if an identifier is defined which has a length is greater than this amount. range: 0 | 8 .. 1023. The default value is 64.</dd> 
<dt>--<b>warn-linelen</b>=number</dt> 
<dd>Control whether line length warnings will be generated. The value zero disables all line length checking. If non-zero, then a warning will be generated if the line length is greater than this amount. Tab characters are counted as 8 spaces. range: 0 | 40 .. 4095. The default value is 72.</dd> 
<dt>--<b>warn-off</b>=number</dt> 
<dd>Control whether the specified warning number will be generated and counted in the warning total for the module being parsed. range: 400 .. 899. This parameter may be entered zero or more times.</dd> 
<dt>--<b>with-startup</b>=boolean</dt> 
<dd>If set to 'true', then the :startup capability will be enabled. Otherwise, the :startup capability will not be enabled. This capability makes the NV-save operation an explicit operation instead of an automatic save. The default value is false.</dd> 
<dt>--<b>with-url</b>=boolean</dt> 
<dd>If set to 'false', then the :url capability will be disabled. Otherwise, the :url capability will be enabled. This capability allows local files to be stored as backups on the server. The default value is true.</dd> 
<dt>--<b>with-validate</b>=boolean</dt> 
<dd>If set to 'true', then the :validate capability will be enabled. Otherwise, the :validate capability will not be enabled. This capability requires extensive memory resources. The default value is true.</dd> 
<dt>--<b>yuma-home</b>=string</dt> 
<dd>Directory for the yuma project root to use. If present, this directory location will override the YUMA_HOME environment variable, if it is present. If a zero-length string is entered, then the YUMA_HOME environment variable will be ignored.</dd>
</dl> <h2>INPUT FILES</h2>
<p>YANG modules can be loaded at startup with the '--module' command, or loaded at run-time with the 'load' operation.</p> <h2>SEARCH PATH</h2>
<p>When a module name is entered as input, or when a module or submodule name is specified in an import or include statement within the file, the following search algorithm is used to find the file:</p>
<pre>  1) file is in the current directory
  2) YUMA_MODPATH environment var (or set by modpath parameter)
  3) $HOME/modules directory
  4) $YUMA_HOME/modules directory
  5) $YUMA_INSTALL/modules directory OR
     default install module location, '/usr/share/yuma/modules'
</pre>
<p>By default, the entire directory tree for all locations (except step 1) will be searched, not just the specified directory. The <b>subdirs</b> parameter can be used to prevent sub-directories from being searched.</p>
<p>Any directory name beginning with a dot character (<b>.</b>) will be skipped. Also, any directory named <b>CVS</b> will be skipped in directory searches.</p>
 <h2>ERROR LOGGING</h2>
<p>By default, warnings and errors are sent to STDOUT.</p>
<p>A log file can be specified instead with the <b>log</b>' parameter.</p>
<p>Existing log files can be reused with the 'logappend' parameter, otherwise log files are overwritten.</p>
<p>The logging level can be controlled with the <b>log-level</b> parameter.</p>
<p>The default log level is 'info'. The log-levels are additive:</p>
<pre>     off:    suppress all errors (not recommended!)
             A program return code of '1' indicates some error.
     error:  print errors
     warn:   print warnings
     info:   print generally interesting trace info
     debug:  print general debugging trace info
     debug2: print verbose debugging trace info
     debug3: print very verbose debugging trace info
     debug4: print maximum debugging trace info
</pre>
 <h2>ENVIRONMENT</h2>
<p>The following optional environment variables can be used to control module search behavior:</p>

<dl> 
<dt><b>HOME</b></dt> 
<dd>The user's home directory (e.g., /home/andy)</dd> 
<dt><b>YUMA_HOME</b></dt> 
<dd>The root of the user's Yuma work directory (e.g., /home/andy/swdev/netconf)</dd> 
<dt><b>YUMA_INSTALL</b></dt> 
<dd>The root of the directory that yangdump is installed on this system (default is, /usr/share/yuma)</dd> 
<dt><b>YUMA_DATAPATH</b></dt> 
<dd>Colon-separated list of directories to search for data files. (e.g.: './workdir/data-files:/home/andy/data') The <b>datapath</b> parameter will override this environment variable, if both are present.</dd> 
<dt><b>YUMA_MODPATH</b></dt> 
<dd>Colon-separated list of directories to search for modules and submodules. (e.g.: './workdir/modules:/home/andy/test-modules') The <b>modpath</b> parameter will override this environment variable, if both are present.  </dd>
</dl> <h2>CONFIGURATION FILES</h2>
<dl> 
<dt><b>netconfd.conf</b></dt> 
<dd>YANG config file The default is: <b>/etc/yuma/netconfd.conf</b> <p>An ASCII configuration file format is supported to store command line parameters.</p> <p>The <b>config</b> parameter is used to specify a specific config file, otherwise the default config file will be checked.</p> <pre>   - A hash mark until EOLN is treated as a comment
   - All text is case-sensitive
   - Whitespace within a line is not significant
   - Whitespace to end a line is significant/
     Unless the line starts a multi-line string,
     an escaped EOLN (backslash EOLN) is needed
     to enter a leaf on multiple lines.
   - For parameters that define lists, the key components
     are listed just after the parameter name, without
     any name,  e.g.,
    
            interface eth0 {
              # name = eth0 is not listed inside the braces
              ifMtu 1500
              ifName mySystem
            }
    </pre> A config file can contain any number of parameter sets for different programs. <p>Each program must have its own section, identifies by its name:</p> <pre>     # this is a comment
     yangdump {
        log-level debug
        output &quot;~/swdev/testfiles&quot;
     }
    
     netconfd {
        ...
     }
    </pre>  </dd>
</dl> <h2>FILES</h2>
<p>The following data files must be present in the module search path in order for this program to function:</p>
<p> <br/> * <b>YANG module library</b> <br/> default: /usr/share/yuma/modules/</p>

 <h2>DIAGNOSTICS</h2>
<p>Internal diagnostics may generate the following type of message if any bugs are detected at runtime:</p>
<pre>    [E0]
         filename.c:linenum error-number (error-msg)
</pre> <h2>AUTHORS</h2>
<p>Andy Bierman, &lt;andy at netconfcentral dot org&gt;</p>
<p>Vladimir Vassilev, &lt;vladimir at lightside-instruments dot com&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>netconf-subsystem</b>(1) <b>pyang</b>(1) <b>yangcli</b>(1)</p>
