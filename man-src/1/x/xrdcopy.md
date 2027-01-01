---
title: "xrdcopy(1)"
name: "xrdcopy"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrdcopy/"
description: "xrdcp – copy files"
---

<p>xrdcp – copy files</p> <h2>SYNOPSIS</h2>
<pre><code>xrdcp [options] source destination
options: [--cksum args] [--debug lvl]
[--coerce] [--force] [--help] [--license]
[--nopbar] [--posc] [--proxy ipaddr:port]
[--recursive] [--retry time] [--server]
[--silent] [--sources num] [--streams num]
[--tpc [delegate] first|only] [--verbose]
[--version] [--xrate rate] [--zip file]
[--dynamic-src] [--infiles fn]
[--parallel n] [--xattr]
[--notlsok] [--tlsnodata] [--tlsmetalink]
[--zip-mtln-cksum] [--rm-bad-cksum] [--continue]
[--xrate-threshold] [--retry-policy]
legacy options: [-adler] [-DSparm string] [-DIparm number]
[-md5] [-np] [-ODcgi] [-OScgi] [-x]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>xrdcp</b> utility copies one or more files from one location to another. The data source and destination may be a local or remote file or directory. Additionally, the data source may also reside on multiple servers.</p> <h2>OPTIONS</h2>
<p><b>-C</b> | <b>--cksum</b> <i>type</i>[<b>:</b><i>value</i>|<i>print</i>|<i>source</i>]</p>
<p>obtains the checksum of <i>type</i> (i.e. adler32, crc32, md5 or zcrc32) from the source, computes the checksum at the destination, and verifies that they are the same. If <i>auto</i> is chosen as the checksum type, xrdcp will try to automatically infer the right checksum type based on source/destination configuration, source file type (metalink, ZIP), and available checksum plug-ins. If a <i>value</i> is specified, it is used as the source checksum. When <i>print</i> is specified, the checksum at the destination is printed but is <i>not</i> verified.</p><p><b>-d</b> | <b>--debug</b> <i>lvl</i></p><p>debug level: 1 (low), 2 (medium), 3 (high)</p><p><b>-F</b> | <b>--coerce</b></p><p>ignores locking semantics on the destination file. This option may lead to file corruption if not properly used.</p><p><b>-f</b> | <b>--force</b></p><p>re-creates a file if it is already present.</p><p><b>-h</b> | <b>--help</b></p><p>displays usage information.</p><p><b>-H</b> | <b>--license</b></p><p>displays license terms and conditions.</p><p><b>-N</b> | <b>--nopbar</b></p><p>does not display the progress bar.</p><p><b>-P</b> | <b>--posc</b></p><p>requests POSC (persist-on-successful-close) processing to create a new file. Files are automatically deleted should they not be successfully closed.</p><p><b>-D</b> | <b>--proxy</b> <i>proxyaddr</i><b>:</b><i>proxyport</i></p><p>[NOT YET IMPLEMENTED]</p><p>use <i>proxyaddr</i><b>:</b><i>proxyport</i> as a SOCKS4 proxy. Only numerical addresses are supported.</p>
<p><b>-r</b> | <b>--recursive</b></p><p>recursively copy all files starting at the given source directory.</p><p><b>--retry</b></p><p>retry failed copy-jobs.</p><p><b>--server</b></p><p>runs as if in a server environment. Used only for server-side third party copy support.</p><p><b>-s</b> | <b>--silent</b></p><p>neither produces summary information nor displays the progress bar.</p><p><b>-y</b> | <b>--sources</b> <i>num</i></p><p>uses up to <i>num</i> sources to copy the file.</p><p><b>-S</b> | <b>--streams</b> <i>num</i></p><p>use <i>num</i> parallel data streams to do the transfer (the main stream is in this case not used to carry out the transfer). The maximum value is 15. The default is 0 (i.e., use only the control stream).</p><p><b>--tpc</b> [<b>delegate</b>] <b>first</b>|<b>only</b></p><p>copies the file from remote server to remote server using third-party-copy protocol (i.e., data flows from server to server). The source and destination servers must support third party copies. Additional security restrictions may apply and may cause the copy to fail if they cannot be satisfied. Argument '<b>first</b>' tries tpc and if it fails, does a normal copy; while '<b>only</b>' fails the copy unless tpc succeeds. When '<b>delegate</b>' is specified, the copy delegates the command issuer's credentials to the target server which uses those credentials to authenticate with the source server. Delegation is ignored if the target server is not configured to use delegated credentials. Currently, only gsi credentials can be delegated.</p><p><b>-v</b> | <b>--verbose</b></p><p>displays summary output.</p><p><b>-V</b> | <b>-version</b></p><p>displays version information and immediately exits.</p><p><b>-z</b> | <b>--zip</b> <i>file</i></p><p>copy given file from a ZIP archive (same as xrdcl.unzip opaque info).</p><p><b>-X</b> | <b>--xrate</b> <i>rate</i></p><p>limits the copy speed to the specified <i>rate</i><b>. The rate may be qualified</b> <b>with the letter </b><b>k</b>, <b>m</b>, or <b>g</b> to indicate kilo, mega, or giga bytes, respectively. The option only applies when the source or destination is local.</p><p><b>-X</b> | <b>--xrate-threshold</b> <i>rate</i></p><p>If the transfer rate drops below given threshold force the client to use different source or if no more sources are available fail the transfer.</p><p><b>-Z</b> | <b>--dynamic-src</b></p><p>file size may change during the copy</p><p><b>-I</b> | <b>--infiles</b> <i>fn</i></p><p>specifies the file that contains a list of input files</p><p><b>--parallel</b> <i>n</i></p><p>number of copy jobs to be run simultaneously</p><p><b>--xattr</b></p><p>preserve extended attributes</p><p><b>--notlsok</b></p><p>If server is too old to support TLS encryption fallback to unencrypted communication.</p><p><b>--tlsnodata</b></p><p>In case of roots/xroots protocol, encrypt only the control stream and leave the data streams unencrypted.</p><p><b>--tlsmetalink</b></p><p>Treat all URLs in metalink as roots/xroots.</p><p><b>--zip-mtln-cksum</b></p><p>Use the checksum available in a metalink file even if a file is being extracted from a ZIP archive.</p><p><b>--rm-bad-cksum</b></p><p>Remove the target file if checksum verification failed (enables also POSC semantics).</p><p><b>--continue</b></p><p>Continue copying a file from the point where the previous copy was interrupted.</p> <h2>LEGACY OPTIONS</h2>
<p>Legacy options are provided for backward compatibility. These are now deprecated and should be avoided. <br/> <b>-adler</b></p>
<p>equivalent to &quot;<b>--cksum adler32:source</b>&quot;.</p><p><b>-DI</b><i>pname numberval</i></p><p>set the internal parameter <i>pname</i> with the numeric value <i>numberval</i>.</p><p><b>-DS</b><i>pname stringval</i></p><p>set the internal parameter <i>pname</i> with the string value <i>stringval</i>.</p><p><b>-md5</b></p><p>equivalent to &quot;<b>--cksum md5:source</b>&quot;.</p><p><b>-np</b></p><p>equivalent to &quot;<b>--nopbar</b>&quot;.</p><p><b>-OD</b><i>cgi</i></p><p>add cgi information <i>cgi</i> to any destination xrootd URL. You should specify the opaque information directly on the destination URL.</p><p><b>-OS</b><i>cgi</i></p><p>add cgi information <i>cgi</i> to any source xrootd URL.</p><p><b>-x</b></p><p>equivalent to &quot;<b>--sources 12</b>&quot;.</p> <h2>OPERANDS</h2>
<p><i>source</i></p>
<p>a dash (i.e. <b>-</b>) indicating stanard in, a local file, a local directory name suffixed by /, or an xrootd URL in the form of
<br/>
<b>xroot://[</b><i>user</i><b>@</b>]<i>host[</i><b>:</b><i>port</i>]<b>/</b><i>absolutepath</i>
<br/>
The <i>absolutepath</i> can be a directory.</p><p><i>destination</i></p><p>a dash (i.e. <b>-</b>) indicating stanard out, a local file, a local directory name suffixed by /, or an xrootd URL in the form
<br/>
<b>xroot://[</b><i>user</i><b>@</b>]<i>host[</i><b>:</b><i>port</i>]<b>/</b><i>absolutepath</i>
<br/>
The <i>absolutepath</i> can be a directory.</p>  <h2>ENVIRONMENT</h2>
<p>The following environment variables are supported. They apply to xrdfs and any other application using the libXrdCl library, unless specified otherwise. The text in the brackets is a name of the corresponding xrdcp commandline parameter.</p>
<p>XRD_LOGLEVEL</p>
<p>Determines the amount of diagnostics that should be printed. Valid values are: <i>Dump</i>, <i>Debug</i>, <i>Info</i>, <i>Warning</i>, and <i>Error</i>.</p>
<p>XRD_LOGFILE</p>
<p>If set, the diagnostics will be printed to the specified file instead of stderr.</p>
<p>XRD_LOGMASK</p>
<p>Determines which diagnostics topics should be printed at all levels. It's a &quot;|&quot; separated list of topics. The first element may be &quot;All&quot; in which case all the topics are enabled and the subsequent elements may turn them off, or &quot;None&quot; in which case all the topics are disabled and the subsequent flags may turn them on. If the topic name is prefixed with &quot;^&quot;, then it means that the topic should be disabled. If the topic name is not prefixed, then it means that the topic should be enabled.</p><p>The log mask may as well be handled for each diagnostic level separately by setting one or more of the following variables: <i>XRD_LOGMASK_ERROR</i>, <i>XRD_LOGMASK_WARNING</i>, <i>XRD_LOGMASK_INFO</i>, <i>XRD_LOGMASK_DEBUG</i>, and <i>XRD_LOGMASK_DUMP</i>. The default for each level is &quot;All&quot;, except for the <i>Dump</i> level, where the default is &quot;All|^PollerMsg&quot;. This means that, at the <i>Dump</i> level, all the topics but &quot;PollerMsg&quot; are enabled.</p>
<p>Available topics: AppMsg, UtilityMsg, FileMsg, PollerMsg, PostMasterMsg, XRootDTransportMsg, TaskMgrMsg, XRootDMsg, FileSystemMsg, AsyncSockMsg, TlsMsg</p> <p>XRD_TLSDBGLVL</p>
<p>Determine the debug level for the TLS component. Valid values are: <i>OFF</i>, <i>CTX</i>, <i>SOK</i>, <i>SIO</i>, <i>ALL</i> and <i>OUT</i>. The default value is <i>OFF</i>.</p>
<p>XRD_PARALLELEVTLOOP</p>
<p>The number of event loops (i.e. the number of threads handling requests). Default number is 10.</p>
<p>XRD_READRECOVERY</p>
<p>Determines if read recovery should be enabled or disabled (enabled by default).</p>
<p>XRD_WRITERECOVERY</p>
<p>Determines if write recovery should be enabled or disabled (enabled by default).</p>
<p>XRD_OPENRECOVERY</p>
<p>Determines if open recovery should be enabled or disabled for mutable (truncate or create) opens (enabled by default).</p>
<p>XRD_CONNECTIONWINDOW (-DIConnectionWindow)</p>
<p>A time window for the connection establishment. A connection failure is declared if the connection is not established within the time window. If a connection failure happens earlier then another connection attempt will only be made at the beginning of the next window.</p>
<p>XRD_CONNECTIONRETRY (-DIConnectionRetry)</p>
<p>Number of connection attempts that should be made (number of available connection windows) before declaring a permanent failure.</p>
<p>XRD_REQUESTTIMEOUT (-DIRequestTimeout)</p>
<p>Default value for the time after which an error is declared if it was impossible to get a response to a request.</p>
<p>XRD_STREAMTIMEOUT (-DIStreamTimeout)</p>
<p>Default value for the time after which a connection error is declared (and a recovery attempted) if there are unfulfilled requests and there is no socket activity or a registered wait timeout.</p>
<p>XRD_SUBSTREAMSPERCHANNEL (-DISubStreamsPerChannel)</p>
<p>Number of streams per session.</p>
<p>XRD_TIMEOUTRESOLUTION (-DITimeoutResolution)</p>
<p>Resolution for the timeout events. Ie. timeout events will be processed only every XRD_TIMEOUTRESOLUTION seconds.</p>
<p>XRD_STREAMERRORWINDOW (-DIStreamErrorWindow)</p>
<p>Time after which the permanent failure flags are cleared out and a new connection may be attempted if needed.</p>
<p>XRD_RUNFORKHANDLER (-DIRunForkHandler)</p>
<p>Determines whether the fork handlers should be enabled, making the API fork safe.</p>
<p>XRD_REDIRECTLIMIT (-DIRedirectLimit)</p>
<p>Maximum number of allowed redirections.</p>
<p>XRD_NOTAUTHORIZEDRETRYLIMIT (-dNotAuthorizedRetryLimit)</p>
<p>Maximum number of allowed retries at a meta-manager for not-authorized error.</p>
<p>XRD_POLLERPREFERENCE (-DSPollerPreference)</p>
<p>A comma separated list of poller implementations in order of preference. The default is: built-in.</p>
<p>XRD_CLIENTMONITOR (-DSClientMonitor)</p>
<p>Path to the client monitor library.</p>
<p>XRD_CLIENTMONITORPARAM (-DSClientMonitorParam)</p>
<p>Additional optional parameters that will be passed to the monitoring object on initialization.</p>
<p>XRD_WORKERTHREADS (-DIWorkerThreads)</p>
<p>Number of threads processing user callbacks.</p>
<p>XRD_CPPARALLELCHUNKS (-DICPParallelChunks)</p>
<p>Maximum number of asynchronous requests being processed by the xrdcp command per connected channel substream (adjusted in real-time).</p>
<p>XRD_CPCHUNKSIZE (-DICPChunkSize)</p>
<p>Size of a single data chunk handled by xrdcp.</p>
<p>XRD_NETWORKSTACK (-DSNetworkStack)</p>
<p>The network stack that the client should use to connect to the server. Possible values are:</p><p><b>IPAuto</b> - automatically detect which IP stack to use</p>
<p><b>IPAll</b> - use IPv6 stack (AF_INET6 sockets) and both IPv6 and IPv4 (mapped to IPv6) addresses</p>
<p><b>IPv6</b> - use only IPv6 stack and addresses</p>
<p><b>IPv4</b> - use only IPv4 stack (AF_INET sockets) and addresses</p>
<p><b>IPv4Mapped6</b> - use IPv6 stack and mapped IPv4 addresses</p> <p>XRD_DATASERVERTTL (-DIDataServerTTL)</p>
<p>Time period after which an idle connection to a data server should be closed.</p>
<p>XRD_LOADBALANCERTTL (-DILoadBalancerTTL)</p>
<p>Time period after which an idle connection to a manager or a load balancer should be closed.</p>
<p>XRD_APPNAME (-DSAppName)</p>
<p>Override the application name reported to the server.</p>
<p>XRD_PLUGINCONFDIR</p>
<p>A custom location containing client plug-in config files.</p>
<p>XRD_PLUGIN</p>
<p>A default client plug-in to be used.</p>
<p>XRD_CPINITTIMEOUT (-DICPInitTimeout)</p>
<p>Maximum time allowed for the copy process to initialize, ie. open the source and destination files.</p>
<p>XRD_CPTPCTIMEOUT (-DICPTPCTimeout)</p>
<p>Maximum time allowed for a third-party copy operation to finish.</p>
<p>XRD_TCPKEEPALIVE (-DITCPKeepAlive)</p>
<p>Enable/Disable the TCP keep alive functionality</p>
<p>XRD_TCPKEEPALIVETIME (-DITCPKeepAliveTime)</p>
<p>Time between last data packet sent and the first keepalive probe (Linux only)</p>
<p>XRD_TCPKEEPALIVEINTERVAL (-DITCPKeepAliveInterval)</p>
<p>Interval between subsequent keepalive probes (Linux only)</p>
<p>XRD_TCPKEEPALIVEPROBES (-DITCPKeepProbes)</p>
<p>Number of unacknowledged probes before considering the connection dead (Linux only)</p>
<p>XRD_METALINKPROCESSING</p>
<p>Enable/Disable Metalink processing (enabled by default)</p>
<p>XRD_LOCALMETALINKFILE</p>
<p>Enable/Disable local Metalink file processing (by convention the following URL schema has to be used: root://localfile//path/filename.meta4) The 'localfile' semantic is now deprecated, use file://localhost/path/filename.meta4 instead!</p>
<p>XRD_GLFNREDIRECTOR</p>
<p>The redirector will be used as a last resort if the GLFN tag is specified in a Metalink file.</p>
<p>XRD_XCPBLOCKSIZE</p>
<p>Maximu size of a data block assigned to a single source in case of an extreme copy transfer.</p>
<p>XRD_NODELAY</p>
<p>Disables the Nagle algorithm if set to 1 (default), enables it if set to 0.</p>
<p>XRD_PREFERIPV4</p>
<p>If set the client tries first IPv4 address (turned off by default).</p>
<p>XRD_MAXMETALINKWAIT</p>
<p>The maximum time in seconds a clinet can be stalled by the server if a Metalink redirector is available (defaults to 60s).</p>
<p>XRD_PRESERVELOCATETRIED</p>
<p>If set to 1 XRootD client will preserve tried/triedrc cgi opaque info for kXR_locate request across redirects/retries, if set to 0 XRootD client will treat kXR_locate as any other passive request.</p>
<p>XRD_PRESERVEXATTRS</p>
<p>If set to 1 (default) xrdcp will preserve file extended attribues, if set to 0 file extended attributes won't be preserved.</p>
<p>XRD_NOTLSOK</p>
<p>If set to 1 and the server is to old to support TLS encryption, xrdcp will fallback to unencrypted transmission although roots/xroots protocol was used. By default set to 0.</p>
<p>XRD_TLSNODATA</p>
<p>If set to 1, in case of roots/xroots protocol only the control stream will be encrypted, data streams will be left unencrypted. By default set to 0.</p>
<p>XRD_TLSMETALINK</p>
<p>If set to 1 all URLs in metalink will be treated as roots/xroots. By default set to 0.</p>
<p>XRD_ZIPMTLNCKSUM</p>
<p>If set to 1, use the checksum available in a metalink file even if a file is being extracted from a ZIP archive. By default set to 0;</p>
<p>XRD_CPTIMEOUT</p>
<p>Timeout for a classical (not TPC) copy job. By default set to 0 (disabled);</p>
<p>XRD_CLCONFDIR</p>
<p>User defined directory with config files (*.conf).</p>
<p>XRD_CLCONFFILE</p>
<p>User defined config file.</p>
<p>XRD_CPRETRY</p>
<p>Maximum number of times to retry failed copy-jobs (default: 0).</p>
<p>XRD_CPRETRYPOLICY</p>
<p>Copy job retry policy, either force or retry (default: force).</p>
<p>XRD_CPUSEPGWRTRD</p>
<p>Enable in-fly error correction of corrupted pages (default: 1).</p>
 <h2>RETURN CODES</h2>
<p><b>50</b> : generic error (e.g. config, internal, data, OS, command line option)</p>
<p><b>51</b> : socket related error</p>
<p><b>52</b> : postmaster related error</p>
<p><b>53</b> : XRootD related error</p>
<p><b>54</b> : redirection error</p>
<p><b>55</b> : query response was negative (this is not an error)</p>
 <h2>NOTES</h2>
<p>Documentation for all components associated with <b>xrdcp</b> can be found at https://xrootd.org/docs.html</p>
 <h2>DIAGNOSTICS</h2>
<p>Errors yield an error message and a non-zero exit status.</p>
 <h2>LICENSE</h2>
<p>LGPL</p>
 <h2>SUPPORT LEVEL</h2>
<p>The <b>xrdcp</b> command is supported by the xrootd collaboration. Contact information can be found at:</p>
<p> <br/> https://xrootd.org/contact.html <br/>
</p>
