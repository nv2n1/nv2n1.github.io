---

title: "nxproxy(1)"
name: "nxproxy"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxproxy/"
description: "nxproxy – NX Proxy Tool"
---

<p>nxproxy – NX Proxy Tool</p> <h2>SYNOPSIS</h2>
<pre><code>nxproxy [&lt;options&gt;] &lt;host&gt;:&lt;port&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>nxproxy</b> is a tool that allows one to tunnel X sessions through the NX compression library. <b>nxproxy</b> is a backend application utilized by various client application (Remmina, X2Go Client, PyHoca-Gui, Arctica Client, TheQVD Client, etc.).</p> <h2>COMMAND LINE OPTIONS</h2>
<dl> 
<dt><b>-C</b></dt> 
<dd>Specify that nxproxy has to run on the 'X client' side, listening for connections and impersonating an X server.</dd> 
<dt><b>-S</b></dt> 
<dd>Specify that nxproxy has to run in 'X server' mode, thus forwarding the connections to daemons running on the client.</dd> 
<dt><b>-h</b></dt> 
<dd>Print this message.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version information.</dd> 
<dt><b>-d &lt;int&gt;</b></dt> 
<dd>Set log level (0 for FATAL, 1 for ERROR, 2 for WARNING, 3 for INFO, 4 for DEBUG). The default is 0.</dd> 
<dt><b>-o &lt;string&gt;</b></dt> 
<dd>Name of the log file. Default is stderr.</dd> 
<dt><b>-f &lt;string&gt;</b></dt> 
<dd>Specify log format. The characters in &lt;string&gt; define how the loglines are formatted. The following characters are supported, default is '0':</dd>
</dl> <dl> 
<dt><i>0</i></dt> 
<dd>only the plain text without any additions. This is the default.</dd> 
<dt><i>u</i></dt> 
<dd>include time</dd> 
<dt><i>l</i></dt> 
<dd>include loglevel</dd> 
<dt><i>T</i></dt> 
<dd>include thread ids</dd> 
<dt><i>L</i></dt> 
<dd>include the location of the log call in the source code</dd>
</dl> <dl> 
<dt><b>&lt;host&gt;:&lt;port&gt;</b></dt> 
<dd>Put at the end, specifies the host and port of the listening proxy.  </dd>
</dl> <h2>NX/NX DISPLAY OPTIONS</h2>
<p>Multiple nx/nx options can be specified in the DISPLAY environment or on the command line, by using the nx/nx,option=value notation.</p>
<dl> 
<dt><b>link=&lt;string&gt;</b></dt> 
<dd>An indication of the link speed that is going to be used between the proxies. Usually the compression and the other link parameters depend on this setting. The value can be either 'modem', 'isdn', 'adsl', 'wan', 'lan', 'local' or a bandwidth specification, like for example '56k', '1m', '100m', etc.  </dd> 
<dt><b>type=&lt;string&gt;</b></dt> 
<dd>Type of session, for example 'windows', 'unix-kde'. 'unix-application', etc.  </dd> 
<dt><b>display=&lt;string&gt;</b></dt> 
<dd>Specify the real display where X connections have to be forwarded by the proxy running on the client.  </dd> 
<dt><b>listen=&lt;int&gt;</b></dt> 
<dd>Local port used for accepting the proxy connection.  </dd> 
<dt><b>loopback=&lt;bool&gt;</b></dt> 
<dd>Bind to the loopback device only.  </dd> 
<dt><b>accept=&lt;string&gt;</b></dt> 
<dd>Name or IP of host that can connect to the proxy.  </dd> 
<dt><b>connect=&lt;string&gt;</b></dt> 
<dd>Name or IP of host that the proxy will connect to.  </dd> 
<dt><b>port=&lt;int&gt;</b></dt> 
<dd>Remote port used for the connection.  </dd> 
<dt><b>retry=&lt;int&gt;</b></dt> 
<dd>Number of connection attempts.  </dd> 
<dt><b>root=&lt;string&gt;</b></dt> 
<dd>The root directory for the session. Usually is the C-* or S-* in the .nx directory in the user's home, with '*' being the virtual display.  </dd> 
<dt><b>session=&lt;string&gt;</b></dt> 
<dd>Name of the session file. The default is the name 'session' in the session directory.  </dd> 
<dt><b>errors=&lt;string&gt;</b></dt> 
<dd>Name of the log file used by the proxy. The default is the name 'errors' in the session directory.  </dd> 
<dt><b>stats=&lt;string&gt;</b></dt> 
<dd>Name of the file where are written the proxy statistics. The default is a file 'stats' in the session directory. The proxy replaces the data in the file whenever it receives a SIGUSR1 or SIGUSR2 signal: <p><i>SIGUSR1:</i> Gives total statistics, i.e. statistics collected since the beginning of the session.</p> <p><i>SIGUSR2:</i> Gives partial statistics, i.e. statistics collected since the last time this signal was received.</p>  </dd> 
<dt><b>cookie=&lt;string&gt;</b></dt> 
<dd>Use the provided cookie for authenticating to the remote proxy. The same cookie is used as the fake value used for the X authorization. The fake cookie is replaced on the X server side with the real cookie to be used for the display, so that the real cookie doesn't have to travel over the net. When not using a proxy cookie, any host will be able to connect to the proxy. See also the 'accept' parameter.  </dd> 
<dt><b>nodelay=&lt;bool&gt;</b></dt> 
<dd>A boolean indicating if TCP_NODELAY has to be set on the proxy link. Old Linux kernels had problems with handling TCP_NODELAY on PPP links.  </dd> 
<dt><b>policy=&lt;bool&gt;</b></dt> 
<dd>Let or not the agent decide when it is the best time to flush the proxy link. If set to 0, the proxy will flush any encoded data immediately. The option has only effect on the X client side proxy.  </dd> 
<dt><b>render=&lt;bool&gt;</b></dt> 
<dd>Enable or disable use of the RENDER extension.  </dd> 
<dt><b>taint=&lt;bool&gt;</b></dt> 
<dd>Try to suppress trivial sources of X roundtrips by generating the reply on the X client side.  </dd> 
<dt><b>delta=&lt;bool&gt;</b></dt> 
<dd>Enable X differential compression.  </dd> 
<dt><b>data=&lt;int&gt;</b></dt> 
<dd>Enable or disable the ZLIB data compression. It is possible to specify a value between 0 and 9. Usually the value is chosen automatically based on the requested link setting.  </dd> 
<dt><b>stream=&lt;int&gt;</b></dt> 
<dd>Enable or disable the ZLIB stream compression. The value, between 0 and 9, is usually determined according to the requested link setting. Not fully implemented in nx-X11 Agent, yet.  </dd> 
<dt><b>limit=&lt;int&gt;</b></dt> 
<dd>Specify a bitrate limit allowed for this session.  </dd> 
<dt><b>memory=&lt;int&gt;</b></dt> 
<dd>Trigger memory optimizations used to keep small the size of X buffers. This is useful on embedded plat- forms, or where memory is scarce.  </dd> 
<dt><b>cache=&lt;int&gt;</b></dt> 
<dd>Size of the in-memory X message cache. Setting the value to 0 will disable the memory cache as well as the NX differential compression.  </dd> 
<dt><b>images=&lt;int&gt;</b></dt> 
<dd>Size of the persistent image cache.  </dd> 
<dt><b>shseg=&lt;int&gt;</b></dt> 
<dd>Enable the use of the MIT-SHM extension between the <b>nxproxy</b> and the real X server. A value greater than 1 is assumed to be the size of requested shared memory segment. By default, the size of the segment is determined based on the size of the in-memory cache.  </dd> 
<dt><b>load=&lt;bool&gt;</b></dt> 
<dd>Enable loading a persistent X message cache at the proxy startup.  </dd> 
<dt><b>save=&lt;bool&gt;</b></dt> 
<dd>Enable saving a persistent X message cache at the end of session.  </dd> 
<dt><b>cups=&lt;int&gt;</b></dt> 
<dd>Enable or disable forwarding of CUPS connections, by listening on the optional port 'n'.  </dd> 
<dt><b>aux=&lt;int&gt;</b></dt> 
<dd>Enable or disable forwarding of the auxiliary X channel used for controlling the keyboard. The 'keybd=&lt;int&gt;' form is accepted for backward compatibility.  </dd> 
<dt><b>smb=&lt;int&gt;</b></dt> 
<dd>Enable or disable forwarding of SMB connections. The 'samba=&lt;int&gt;' form is accepted for backward compatibility.  </dd> 
<dt><b>media=&lt;int&gt;</b></dt> 
<dd>Enable forwarding of audio connections.  </dd> 
<dt><b>http=&lt;int&gt;</b></dt> 
<dd>Enable forwarding of HTTP connections.  </dd> 
<dt><b>font=&lt;int&gt;</b></dt> 
<dd>Enable forwarding of reversed connections to a font server running on the NX server.  </dd> 
<dt><b>file=&lt;int&gt;</b></dt> 
<dd>Enable forwarding of file transfer connections.  </dd> 
<dt><b>mask=&lt;int&gt;</b></dt> 
<dd>Determine the distribution of channel ids between the proxies. By default, channels whose ids are multiple of 8 (starting from 0) are reserved for the NX client side. All the other channels can be allocated by the nx-X11 Agent side.  </dd> 
<dt><b>timeout=t</b></dt> 
<dd>Specify the keep-alive timeout used by proxies to determine if there is a network problem preventing communication with the remote peer. A value of 0 disables the check.  </dd> 
<dt><b>cleanup=t</b></dt> 
<dd>Specify the number of seconds the proxy has to wait at session shutdown before closing all channels. The feature is used by the NX server to ensure that services are disconnected before shutting down the link.  </dd> 
<dt><b>pack=&lt;string&gt;</b></dt> 
<dd>Determine the method used to compress images.  </dd> 
<dt><b>product=&lt;string&gt;</b></dt> 
<dd>The product id of the client or server. The value is ignored by the proxy, but the client or server can provide it to facilitate the support.  </dd> 
<dt><b>core=&lt;bool&gt;</b></dt> 
<dd>Enable production of core dumps when aborting the proxy connection.  </dd> 
<dt><b>options=&lt;string&gt;</b></dt> 
<dd>Specify an additional file containing options that has to be merged with option read from the command line or the environment.  </dd> 
<dt><b>kill=&lt;int&gt;</b></dt> 
<dd>Add the given process to the list of daemons that must be terminated at session shutdown. Multiple 'kill=&lt;int&gt;' options can be specified. The proxy will send them a SIGTERM signal just before exiting.  </dd> 
<dt><b>strict=&lt;bool&gt;</b></dt> 
<dd>Optimize for responsiveness, rather than for the best use of all the available bandwidth.  </dd> 
<dt><b>encryption=&lt;bool&gt;</b></dt> 
<dd>Should be set to 1 if the proxy is running as part of a program providing encryption of the point to point communication.  </dd> 
<dt><i>The following options are interpreted by the nx-NX Agent. They are ignored by the proxy:</i></dt> 
<dd> <p> <br/> autodpi=&lt;bool&gt; <br/> autograb=&lt;bool&gt; <br/> backingstore=&lt;int&gt; <br/> client=&lt;string&gt; <br/> clients=&lt;string&gt; <br/> clipboard=&lt;int&gt; <br/> composite=&lt;int&gt; <br/> copysize=&lt;int&gt; <br/> defer=&lt;int&gt; <br/> fullscreen=&lt;bool&gt; <br/> geometry=&lt;string&gt; <br/> kbtype=&lt;string&gt; <br/> keyboard=&lt;string&gt; <br/> keyconv=&lt;string&gt; <br/> magicpixel=&lt;bool&gt; <br/> menu=&lt;int&gt; <br/> resize=&lt;bool&gt; <br/> rootless=&lt;bool&gt; <br/> shadow=&lt;int&gt; <br/> shadowmode=&lt;string&gt; <br/> shadowuid=&lt;int&gt; <br/> shmem=&lt;bool&gt; <br/> shpix=&lt;bool&gt; <br/> sleep=&lt;int&gt; <br/> state=&lt;string&gt; <br/> streaming=&lt;int&gt; <br/> textclipboard=&lt;bool&gt; <br/> tile=&lt;string&gt; <br/> tolerancechecks=&lt;int&gt; <br/> xinerama=&lt;int&gt;</p>   </dd>
</dl> <h2>NX ENVIRONMENT VARIABLES</h2>
<p>The <b>nxproxy</b> application (and also <b>nxagent</b> when using nxcomp support) can be influenced by the following environment variables:</p>

<dl> 
<dt><b>NX_ROOT</b></dt> 
<dd>The root NX directory is the place where the session directory and the cache files are created. This is usually overridden by passing the 'root=' option. By default, the root NX directory is assumed to be the directory '.nx' in the user's home.  </dd> 
<dt><b>NX_SYSTEM</b></dt> 
<dd>The directory where NX programs and libraries reside. If not set, the value is assumed to be '/usr/NX'. Programs, libraries and data files are respectedly searched in the 'bin', 'lib' and 'share' subdirectories.  </dd> 
<dt><b>NX_HOME</b></dt> 
<dd>The NX user's home directory. If NX_ROOT is not set or invalid, the user's NX directory is created here.  </dd> 
<dt><b>NX_TEMP</b></dt> 
<dd>The directory where all temporary files are to be created.  </dd> 
<dt><b>NX_CLIENT</b></dt> 
<dd>The full path to the &lt;nxclient&gt; executable. If the variable is not set, the &lt;nxclient&gt; executable will be run assuming that the program is in the system path. This can be useful on platforms like Windows and the MacOS X where &lt;nxclient&gt; is located in a different directory compared to the other programs, to make easier for the user to execute the program from the shell.  </dd> 
<dt><b>NX_SLAVE_CMD</b></dt> 
<dd>The full path to the slave channel handler. When the slave channel is enabled, the agent will listen on a port and forward the connection to the NX_SLAVE_CMD program. This can be used to implement agent/proxy communication for applications such as serial port and USB forwarding.  </dd>
</dl> <h2>SHELL ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>HOME</b></dt> 
<dd>The variable is checked in the case NX_HOME is not set, null or invalid.  </dd> 
<dt><b>TEMP</b></dt> 
<dd>The variable is checked whenever the NX_TEMP directory is not set, null or invalid.  </dd> 
<dt><b>PATH</b></dt> 
<dd>The path where all executables are searched, except &lt;nxclient&gt;. If NX_CLIENT is not set, also the client executable is searched in the system path.  </dd> 
<dt><b>LD_LIBRARY_PATH</b></dt> 
<dd>System-wide library search order. This should be set by the program invoking the proxy.  </dd> 
<dt><b>DISPLAY</b></dt> 
<dd>On the X server side, the DISPLAY variable indicates the location of the X11 server. When nxcomp is used as a transport library, the DISPLAY may represent a NX transport specification and options can passed in the form nx/nx,option=value...  </dd> 
<dt><b>XAUTHORITY</b></dt> 
<dd>This is the file containing the X11 authorization cookie. If not set, the file is assumed to be in the user's home (either NX_HOME or HOME).  </dd>
</dl> <h2>AUTHOR</h2>
<p>The <b>nxproxy</b> application has originally been derived from a software project called DXCP. The company NoMachine turned DXCP into nxcomp with nxproxy as executable around nxcomp.</p>
<p>The current maintenance of <b>nxproxy</b> (major version 3) is coordinated between various projects, mainly by The Arctica Project, TheQVD (Qindel Group) and the X2Go Project.</p>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (http://www.x2go.org) and later on improved for the Arctica Project (https://arctica-project.org).</p>
