---
title: "ax25d.conf(5)"
name: "ax25d-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-ax25d-conf/"
description: "ax25d.conf – ax25d configuration file."
---

<p>ax25d.conf – ax25d configuration file.</p> <h2>DESCRIPTION</h2>
<p><b>Ax25d.conf</b> controls the functioning of <b>ax25d.</b> Its purpose is to specify on which ports to listen on, which applications are available, and to whom they are available to. The configuration file is common to both AX.25, NET/ROM and Rose and their is similarity between the two parts of the file.</p>
<p>The general layout for an entry for a given port is as follows:</p>

<p>interface control
<br/>
callsign entry 1
<br/> .
<br/> .
<br/>
callsign entry n</p>
<p>The <b>interface control</b> line determines which port and callsigns apply to the following <b>callsign entry</b> lines, until the next <b>interface control</b> is read. There are four different variants of the <b>interface control</b> line:</p>

<p>1. [AX.25 Port Name]
<br/>
2. [Callsign VIA AX.25 Port Name]
<br/>
3. &lt;NET/ROM Port Name&gt;
<br/>
4. {Callsign VIA Rose Port Name}</p>
<p>Version 1 allows the following <b>callsign entry</b> lines to listen on the AX.25 port specified by the AX.25 port name using the default callsign of that AX.25 port.</p>
<p>Version 2 allows the following <b>callsign entry</b> lines to listen on the AX.25 port specified by the AX.25 port name using the callsign specified instead of the default callsign of that AX.25 port. Specifying a * for the AX.25 port name allows the following <b>callsign entries</b> to be valid for all the operating AX.25 ports using the callsign specified. VIA can be abbreviated to just V. If the callsign has an asterisk appended to it then the system will be listening on the port with the callsign, but as a pseudo-digipeater instead of being the normal destination callsign.</p>
<p>Version 3 allows the following <b>callsign entry</b> lines to listen on the NET/ROM port specified by the NET/ROM port name using the default callsign of that NET/ROM port.</p>
<p>Version 4 allows the following <b>callsign entry</b> lines to listen on the Rose port using the specified Rose port name using the callsign specified as the service access point (SAP). A * may be specified for a callsign to allow matching to any incoming Call Requests with any SAP.</p>
<p>The <b>callsign entry</b> lines have a similar layout for both AX.25, NET/ROM and Rose, the layout is:</p>

<p>peer window t1 t2 t3 idle n2 mode uid exec args...</p>
<p>All values must be entered for all entries even when they are not used (ie window for NET/ROM, just enter a * instead), The meanings of each of the fields is given below. All timings apart from the idle value are given in seconds, the idle values is given in minutes.</p> <dl> 
<dt><b>peer</b></dt> 
<dd>This specifies the callsign of the remote end of the connection that should have the following parameters and executable set up for them. The syntax of the peer argument is explained below.</dd> 
<dt><b>window</b></dt> 
<dd>This sets the the value of the window size, if a value of * is entered in this field then the default value for the port is taken from the “parameters” entry (see below) or lacking such an entry, the kernel default value is used. This entry is used by AX.25 but not by NET/ROM or Rose.</dd> 
<dt><b>t1</b></dt> 
<dd>This sets the the value of the T1 timer, if a value of * is entered in this field then the default value for the port is taken from the “parameters” entry (see below) or lacking such an entry, the kernel default value is used. This entry is used by both AX.25 and NET/ROM but not by Rose.</dd> 
<dt><b>t2</b></dt> 
<dd>This sets the the value of the T2 timer, if a value of * is entered in this field then the default value for the port is taken from the “parameters” entry (see below) or lacking such an entry, the kernel default value is used. This entry is used by both AX.25 and NET/ROM but not by Rose.</dd> 
<dt><b>t3</b></dt> 
<dd>This sets the the value of the T3 timer, if a value of * is entered in this field then the default value for the port is taken from the “parameters” entry (see below) or lacking such an entry, the kernel default value is used. This entry is used by AX.25 but not by NET/ROM or Rose.</dd> 
<dt><b>idle</b></dt> 
<dd>This sets the the value of the idle timer, if a value of * is entered in this field then the default value for the port is taken from the “parameters” entry (see below) or lacking such an entry, the kernel default value is used.</dd> 
<dt><b>n2</b></dt> 
<dd>This sets the the value of the N2 counter, if a value of * is entered in this field then the default value for the port is taken from the “parameters” entry (see below) or lacking such an entry, the kernel default value is used. This entry is used by both AX.25 and NET/ROM but not by Rose.</dd> 
<dt><b>mode</b></dt> 
<dd>This is a set of flags that control the various properties associated with the incoming connection. The flags are single letters, may be in either upper or lower case, and there may not be any spaces between them. If no flags are to be specified either a 0, - or a * must be entered instead. The valid mode flag letters are:</dd>
</dl> <dl> 
<dt><b>D</b></dt> 
<dd>Do not allow connections that have passed via any digipeaters. AX.25 only.</dd> 
<dt><b>L</b></dt> 
<dd>Do not allow this station to connect, they are Locked out.</dd> 
<dt><b>N</b></dt> 
<dd>Check that the NET/ROM neighbour is allowed, currently unused.</dd> 
<dt><b>Q</b></dt> 
<dd>Do not make an entry into the log file for this connection.</dd> 
<dt><b>V</b></dt> 
<dd>Validate the callsign of the incoming connection, currently unused.</dd>
</dl> <dl> 
<dt><b>uid</b></dt> 
<dd>This is the userid that the following command should run under when executing.</dd> 
<dt><b>exec</b></dt> 
<dd>This is the executable that should be executed when an incoming connection matches the criteria of both the <b>interface control</b> and the <b>callsign entry .</b></dd> 
<dt><b>args...</b></dt> 
<dd>These are the optional arguments that are passed to the executable. All of the arguments are passed literally apart from the following:</dd>
</dl> <dl> 
<dt><b>%d</b></dt> 
<dd>The name of the port that the connection is on.</dd> 
<dt><b>%U</b></dt> 
<dd>The username (callsign) of the remote station in upper case without the SSID.</dd> 
<dt><b>%u</b></dt> 
<dd>The username (callsign) of the remote station in lower case without the SSID.</dd> 
<dt><b>%S</b></dt> 
<dd>The username (callsign) of the remote station in upper case with the SSID.</dd> 
<dt><b>%s</b></dt> 
<dd>The username (callsign) of the remote station in lower case with the SSID.</dd> 
<dt><b>%P</b></dt> 
<dd>The nodename of the remote station in upper case without the SSID. This is only valid under NET/ROM and Rose, under AX.25 a % is substituted instead.</dd> 
<dt><b>%p</b></dt> 
<dd>The nodename of the remote station in lower case without the SSID. This is only valid under NET/ROM and Rose, under AX.25 a % is substituted instead.</dd> 
<dt><b>%R</b></dt> 
<dd>The nodename of the remote station in upper case with the SSID. This is only valid under NET/ROM and Rose, under AX.25 a % is substituted instead.</dd> 
<dt><b>%r</b></dt> 
<dd>The nodename of the remote station in lower case with the SSID. This is only valid under NET/ROM and Rose, under AX.25 a % is substituted instead.</dd> 
<dt><b>%%</b></dt> 
<dd>A %.</dd>
</dl> <p>The <b>peer</b> argument is dependent upon whether AX.25, NET/ROM or Rose is being used. There are five formats of this argument:</p>

<p>1. default
<br/>
2. parameters
<br/>
3. callsign
<br/>
4. callsign@node
<br/>
5. @node</p>
<p>The first version is used by AX.25, NET/ROM and Rose to specify that all callsigns on a given port are to be matched. The default line is usually the last of the <b>callsign entry</b> lines, so that more specific entries may have the chance to be matched first.</p>
<p>The second version is not a <b>callsign entry</b> that is used by any incoming connections. It is a means to specify default values for parameters such as Window, T1, T2, T3, Idle and N2. It is used for both AX.25, NET/ROM and Rose.</p>
<p>The third version is used by both AX.25, NET/ROM and Rose to specify the callsign of the remote station to match the <b>callsign entry</b> line. If no SSID is specified then the callsign will be matched with any that has the same callsign and any SSID. Specifying an SSID causes the callsign to be matched exactly. In the case of NET/ROM and Rose this entry does not specify which node the originating callsign comes from.</p>
<p>The fourth version is used by NET/ROM and Rose to specify the callsign of the remote station and the remote node to match the <b>callsign entry</b> line. If no SSID is specified in the callsign section then the callsign will be matched with any that has the same callsign and any SSID. Specifying an SSID causes the callsign to be matched exactly.</p>
<p>The fifth version is used by NET/ROM and Rose to specify only the address of the remote node to match the <b>callsign entry</b> line. This entry will mean that all remote users at the given node will match the entry.</p>
<p>Comments may be embedded in the configuration file by placing a # in the first column.</p>
<p>ax25d can now honour AX.25 TCP/IP mode-VC connections in a special way. Therefore, a new port specific option &quot;parameters_extAX25&quot; is available, with the following options, which are separated by space.</p>
<dl> 
<dt>parameters_extAX25</dt> 
<dd>VC-debug <br/> VC-reject-login|VC-wait-login|VC-login-ok <br/> VC-disc-on-linkfailure-msg, VC-send-failure-msg, VC-log-connections <br/> Recommended settings in ax25d.conf: <br/> parameters_extAX25 VC-wait-login VC-disc-on-linkfailure-msg VC-log-connections <br/> or <br/> parameters_extAX25 VC-reject-login VC-send-failure-msg VC-log-connections  </dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/ax25d.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b>ax25wrapper</b>(8), <b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b><a href="/docs/linux/man/4-rose/">rose</a></b>(4), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/5-nrports/">nrports</a></b>(5), <b><a href="/docs/linux/man/5-rsports/">rsports</a></b>(5), <b><a href="/docs/linux/man/8-ax25d/">ax25d</a></b>(8).</p>
