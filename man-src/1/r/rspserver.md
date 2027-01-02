---
title: "rspserver(1)"
name: "rspserver"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rspserver/"
description: "rspserver – RSerPool Server (PE) for multiple example services"
---

<p><code>rspserver</code> – RSerPool Server (PE) for multiple example services</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rspserver</code></td> <td>[<code>-local=address:port,address,...</code>] [<code>-asapannounce=address:port</code>] [<code>-identifier=PE_identifier</code>] [<code>-policy=policy_specification</code>] [<code>-poolhandle=pool_handle</code>] [<code>-quiet</code>] [<code>-registrar=address:port</code>] [<code>-rereginterval=milliseconds</code>] [<code>-runtime=milliseconds</code>] [<code>-uptime=seconds</code>] [<code>-downtime=seconds</code>] [<code>-logcolor=on|off</code>] [<code>-logappend=filename</code>] [<code>-logfile=filename</code>] [<code>-loglevel=0-9</code>] [<code>-cspserver=address:port</code>] [<code>-cspinterval=milliseconds</code>]</td> </tr>
</table><table> <tr> <td><code>rspserver</code></td> <td>[<code>-calcapp</code>] [<code>-capcapacity=calculations_per_second</code>] [<code>-capcleanshutdownprobability=probability</code>] [<code>-capcookiemaxcalculations=calculations</code>] [<code>-capcookiemaxtime=seconds</code>] [<code>-capkeepalivetransmissioninterval=milliseconds</code>] [<code>-capkeepalivetimeoutinterval=milliseconds</code>] [<code>-capmaxjobs=max_jobs</code>] [<code>-capobject=name</code>] [<code>-capscalar=scalar_file</code>] [<code>-capvector=vector_file</code>]</td> </tr>
</table><table> <tr> <td><code>rspserver</code></td> <td>[<code>-chargen</code>] [<code>-chargenmaxthreads=threads</code>]</td> </tr>
</table><table> <tr> <td><code>rspserver</code></td> <td>[<code>-daytime</code>]</td> </tr>
</table><table> <tr> <td><code>rspserver</code></td> <td>[<code>-discard</code>]</td> </tr>
</table><table> <tr> <td><code>rspserver</code></td> <td>[<code>-echo</code>]</td> </tr>
</table><table> <tr> <td><code>rspserver</code></td> <td>[<code>-fractal</code>] [<code>-fgpcookiemaxpackets=messages</code>] [<code>-fgpcookiemaxtime=milliseconds</code>] [<code>-fgpfailureafter=messages</code>] [<code>-fgpmaxthreads=threads</code>] [<code>-fgptestmode</code>] [<code>-fgptransmittimeout=milliseconds</code>]</td> </tr>
</table><table> <tr> <td><code>rspserver</code></td> <td>[<code>-pingpong</code>] [<code>-pppfailureafter=messages</code>] [<code>-pppmaxthreads=threads</code>]</td> </tr>
</table><table> <tr> <td><code>rspserver</code></td> <td>[<code>-scripting</code>] [<code>-sskeyring=keyring</code>] [<code>-sstrustdb=trust_db</code>] [<code>-sscachedirectory=directory</code>] [<code>-sscachemaxentries=entries</code>] [<code>-sscachemaxsize=kibibytes</code>] [<code>-sskeepaliveinterval=milliseconds</code>] [<code>-sskeepalivetimeout=milliseconds</code>] [<code>-sskeeptempdirs</code>] [<code>-ssmaxthreads=threads</code>] [<code>-sstransmittimeout=milliseconds</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>rspserver</code> is an example Reliable Server Pooling (RSerPool) pool element (PE) that provides multiple services. Upon startup, one service has to be selected by the command-line parameters. To start multiple services, run multiple instances. <code>rspserver</code> provides the following services:</p>
<dl> 
<dt>CalcApp</dt> 
<dd>Calculation application model for performance tests. See https://duepublico.uni-duisburg-essen.de/servlets/DerivateServlet/Derivate-16326/Dre2006_final.pdf for more information.</dd> 
<dt>CharGen</dt> 
<dd>Sending as much character data as possible.</dd> 
<dt>Daytime</dt> 
<dd>Sending back current time of day.</dd> 
<dt>Discard</dt> 
<dd>Discarding incoming data.</dd> 
<dt>Echo</dt> 
<dd>Echoing back incoming data.</dd> 
<dt>Fractal</dt> 
<dd>Fractal generator with cookie-based failover.</dd> 
<dt>PingPong</dt> 
<dd>Simple request-response example using cookies for failover.</dd> 
<dt>Scripting</dt> 
<dd>Remote execution of scripts with upload/download of input/output data. Could for example be used for distributing simulation runs. Take care of security when using this service!</dd>
</dl> <h2>ARGUMENTS</h2>
<p>The following options are available:</p>
<dl> 
<dt>Common Pool Element Parameters:</dt> 
<dd> <dl> 
<dt><code>-local=address:port,address,...</code></dt> 
<dd>Sets the local endpoint address(es).</dd> 
<dt><code>-asapannounce=address:port|auto|off</code></dt> 
<dd>Sets the multicast address and port the ASAP instance listens for ASAP Server Announces on.</dd> 
<dt><code>-identifier=PE_identifier</code></dt> 
<dd>Sets a fixed PE identifier. Handle with care!</dd> 
<dt><code>-policy=policy_specification</code></dt> 
<dd>Sets the pool policy and its parameters (default is Round Robin). Supported policy specifications: <dl> 
<dt>RoundRobin (default policy)</dt> <dd style="width: auto;"> </dd> 
<dt>WeightedRoundRobin:weight</dt> <dd style="width: auto;"> </dd> 
<dt>Random</dt> <dd style="width: auto;"> </dd> 
<dt>WeightedRandom:weight</dt> <dd style="width: auto;"> </dd> 
<dt>LeastUsed</dt> <dd style="width: auto;"> </dd> 
<dt>LeastUsedDegradation:increment</dt> <dd style="width: auto;"> </dd> 
<dt>PriorityLeastUsed:increment</dt> <dd style="width: auto;"> </dd> 
<dt>LeastUsedDPF:dpf_value</dt> <dd style="width: auto;"> </dd> 
<dt>Priority:priority</dt> <dd style="width: auto;"> </dd> 
<dt>...</dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>-poolhandle=pool_handle</code></dt> 
<dd>Sets the PH to a non-default value; otherwise, the default setting is the service-specific default.</dd> 
<dt><code>-quiet</code></dt> 
<dd>Do not print startup and shutdown messages.</dd> 
<dt><code>-rereginterval=milliseconds</code></dt> 
<dd>Sets the PE's re-registration interval.</dd> 
<dt><code>-runtime=seconds</code></dt> 
<dd>After the configured number of seconds, the service is shut down. Floating-point values (e.g. 30.125) are possible.</dd> 
<dt><code>-uptime=seconds</code></dt> 
<dd>After negative exponential randomized uptime, the PE service goes down for a configured downtime. After that, it comes up again. This option can be used for testing the failure handling procedures.</dd> 
<dt><code>-downtime=seconds</code></dt> 
<dd>After negative exponential randomized downtime, the PE service comes up again. This option can be used for testing the failure handling procedures.</dd> </dl> </dd> 
<dt>Logging Parameters:</dt> 
<dd> <dl> 
<dt><code>-logappend=filename</code></dt> 
<dd>Write logging output to a file (default is stdout); output will be appended to given file.</dd> 
<dt><code>-logcolor=on|off</code></dt> 
<dd>Turns ANSI colorization of the logging output on or off.</dd> 
<dt><code>-logfile=filename</code></dt> 
<dd>Write logging output to a file (default is stdout); given file will be overwritten.</dd> 
<dt><code>-loglevel=0-9</code></dt> 
<dd>Sets the logging verbosity from 0 (none) to 9 (very verbose). It is recommended to use at least a value of 2 to see possibly important error messages and warnings.</dd> </dl> </dd> 
<dt>ASAP Protocol Parameters:</dt> 
<dd> <dl> 
<dt><code>-registrar=address:port</code></dt> 
<dd>Adds a static PR entry into the Registrar Table. It is possible to add multiple entries.</dd> 
<dt><code>-registrarannouncetimeout=milliseconds</code></dt> 
<dd>Sets the timeout for ASAP announces via multicast.</dd> 
<dt><code>-registrarconnecttimeout=milliseconds</code></dt> 
<dd>Sets the timeout for ASAP connection establishment.</dd> 
<dt><code>-registrarconnectmaxtrials=trials</code></dt> 
<dd>Sets the maximum number of ASAP connection establishment trials.</dd> 
<dt><code>-registrarrequesttimeout=milliseconds</code></dt> 
<dd>Sets the timeout for ASAP requests.</dd> 
<dt><code>-registrarresponsetimeout=milliseconds</code></dt> 
<dd>Sets the timeout for waiting to receive ASAP responses.</dd> 
<dt><code>-registrarrequestmaxtrials=trials</code></dt> 
<dd>Sets the maximum number of ASAP request trials.</dd> </dl> </dd> 
<dt>Component Status Protocol (CSP) Parameters:</dt> 
<dd> <dl> 
<dt><code>-cspinterval=milliseconds</code></dt> 
<dd>Sets the interval for the CSP status updates in milliseconds. By default, the content of the environment variable CSP_INTERVAL is used. If not defined, no CSP status reports will be sent.</dd> 
<dt><code>-cspserver=address:port</code></dt> 
<dd>Sets the address of a CSP monitor server. By default, the content of the environment variable CSP_SERVER is used. If not defined, no CSP status reports will be sent.</dd> </dl> </dd> 
<dt>Service Parameters:</dt> 
<dd> <dl> 
<dt><code>-calcapp</code></dt> 
<dd>Starts the CalcApp service. <dl> 
<dt><code>-capcapacity=calculations_per_second</code></dt> 
<dd>Sets the service capacity in calculations per second.</dd> 
<dt><code>-capcleanshutdownprobability=probability</code></dt> 
<dd>Sets the probability for sending state cookies to all sessions before shutting down.</dd> 
<dt><code>-capcookiemaxcalculations=calculations</code></dt> 
<dd>Sets the cookie interval in calculations.</dd> 
<dt><code>-capcookiemaxtime=seconds</code></dt> 
<dd>Sets the cookie interval in seconds.</dd> 
<dt><code>-capkeepalivetransmissioninterval=milliseconds</code></dt> 
<dd>Sets the keep-alive transmission interval in milliseconds.</dd> 
<dt><code>-capkeepalivetimeoutinterval=milliseconds</code></dt> 
<dd>Sets the keep-alive timeout in milliseconds.</dd> 
<dt><code>-capmaxjobs=max_jobs</code></dt> 
<dd>Sets the an upper limit for the number of simultaneous CalcApp requests.</dd> 
<dt><code>-capobject=name</code></dt> 
<dd>Sets the object name for scalar hierarchy.</dd> 
<dt><code>-capscalar=scalar_file</code></dt> 
<dd>Sets the name of vector scalar file to write.</dd> 
<dt><code>-capvector=vector_file</code></dt> 
<dd>Sets the name of vector output file to write.</dd> </dl> </dd> 
<dt><code>-chargen</code></dt> 
<dd>Starts the CharGen service. <dl> 
<dt><code>-chargenmaxthreads=threads</code></dt> 
<dd>Sets an upper limit for the number of simultaneous CharGen sessions.</dd> </dl> </dd> 
<dt><code>-daytime</code></dt> 
<dd>Starts the Daytime service.</dd> 
<dt><code>-discard</code></dt> 
<dd>Starts the Discard service.</dd> 
<dt><code>-echo</code></dt> 
<dd>Starts the Echo service.</dd> 
<dt><code>-fractal</code></dt> 
<dd>Starts the Fractal Generator service. <dl> 
<dt><code>-fgpcookiemaxpackets=messages</code></dt> 
<dd>Send cookie after given number of Data messages</dd> 
<dt><code>-fgpcookiemaxtime=milliseconds</code></dt> 
<dd>Send cookie after given number of milliseconds.</dd> 
<dt><code>-fgpfailureafter=messages</code></dt> 
<dd>After the set number of data packets, the server will terminate the connection in order to test failovers.</dd> 
<dt><code>-fgpmaxthreads=threads</code></dt> 
<dd>Sets an upper limit for the number of simultaneous Fractal Generator sessions.</dd> 
<dt><code>-fgptestmode</code></dt> 
<dd>Generate simple test pattern instead of calculating a fractal graphics (useful to conserve CPU power when debugging).</dd> 
<dt><code>-fgptransmittimeout=milliseconds</code></dt> 
<dd>Sets transmit timeout in milliseconds.</dd> </dl> </dd> 
<dt><code>-pingpong</code></dt> 
<dd>Starts the PingPong service. <dl> 
<dt><code>-pppfailureafter=messages</code></dt> 
<dd>After the set number of messages, the server will terminate the connection in order to test failovers.</dd> 
<dt><code>-pppmaxthreads=threads</code></dt> 
<dd>Sets an upper limit for the number of simultaneous PingPong sessions.</dd> </dl> </dd> 
<dt><code>-scripting</code></dt> 
<dd>Starts the Scripting service. <dl> 
<dt><code>-sskeyring=keyring</code></dt> 
<dd>The location of a GnuPG keyring to check the work packages and environments against. If a keyring is specified, only files that pass the validation are accepted.</dd> 
<dt><code>-sscachedirectory=directory</code></dt> 
<dd>Sets the environment cache directory.</dd> 
<dt><code>-sscachemaxentries=entries</code></dt> 
<dd>Sets the maximum number of environment cache entries.</dd> 
<dt><code>-sscachemaxsize=kibibytes</code></dt> 
<dd>Sets the maximum size of the environment cache in kibibytes.</dd> 
<dt><code>-sskeepaliveinterval=milliseconds</code></dt> 
<dd>Sets the keep-alive interval in milliseconds.</dd> 
<dt><code>-sskeepalivetimeout=milliseconds</code></dt> 
<dd>Sets the keep-alive timeout in milliseconds.</dd> 
<dt><code>-sskeeptempdirs</code></dt> 
<dd>Turns on keeping all temporary files for debugging. Handle with care!</dd> 
<dt><code>-ssmaxthreads=threads</code></dt> 
<dd>Sets an upper limit for the number of simultaneous sessions.</dd> 
<dt><code>-sstransmittimeout=milliseconds</code></dt> 
<dd>Sets the transmission timeout in milliseconds.</dd> </dl> </dd> </dl> </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><code>rspserver</code> uses the environment variables CSP_SERVER and CSP_INTERVAL to define a CSP server to send reports to in the specified interval.</p> <h2>DIAGNOSTICS</h2>
<p>If loglevel&gt;0, log messages will be printed to stdout or into a specified log file.</p> <h2>SEE ALSO</h2>
<p>For a detailed introduction to RSerPool, see: <br/> https://duepublico.uni-duisburg-essen.de/servlets/DerivateServlet/Derivate-16326/Dre2006_final.pdf</p>
<p>Thomas Dreibholz's RSerPool Page: <br/> https://www.nntb.no/~dreibh/rserpool/</p>
