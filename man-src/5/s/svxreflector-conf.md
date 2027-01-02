---
title: "svxreflector.conf(5)"
name: "svxreflector-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-svxreflector-conf/"
description: "svxreflector.conf – Configuration file for the SvxReflector conference server audio reflector"
---

<p>svxreflector.conf – Configuration file for the SvxReflector conference server audio reflector</p> <h2>DESCRIPTION</h2>
<p>The <b>svxreflector</b> server is used to interconnect multiple SvxLink nodes into one network. This man-page describe the configuration file format for it.</p>
<p>SvxReflector look for configuration files in a number of places. First it tries to find a user specific configuration file. It will look for a user specific configuration file in: <b>$HOME/.svxlink/svxreflector.conf</b>. If no user specific configuration file can be found, svxreflector will look for the system wide configuration file <b>/etc/svxlink/svxreflector.conf</b>. The <b>--config</b> command line option may also be used to specify an arbitrary configuration file.</p> <h2>FILE FORMAT</h2>
<p>The configuration file is in the famous INI-file format. A generic example of how such a file might look like is shown below.</p>
<p> <br/> [SECTION1] <br/> VALUE1=1 <br/> VALUE2=&quot;TWO &quot; <br/> VAULE3=&quot;Multi &quot; <br/> &quot;line&quot;</p>
<p> <br/> [SECTION2] <br/> VALUE1=2</p>
<p>This is a simple format that contain name=value pairs that belong to a section. In written text, a specific configuration variable can be referred to as SECTION1/VALUE2 meaning &quot;configuration variable VALUE2 in section SECTION1&quot;.</p>
<p>The same variable name can exist in two different sections. For example VALUE1 in section SECTION1 have the value 1 and VALUE1 in section SECTION2 have the value 2. Values containing spaces at the beginning or end of the line must be surrounded by citation characters (see SECTION1/VALUE2). Likewise with a multi line value (see SECTION1/VALUE3).</p> <h2>CONFIGURATION VARIABLES</h2>
<p>Here is the description of all configuration variables that svxreflector understands. The configuration variables are described section for section.</p> <h3>GLOBAL</h3>
<p>The GLOBAL section contains application global configuration data.</p>
<dl> 
<dt><b>CFG_DIR</b></dt> 
<dd>Specify the path to a directory that contain additional configuration files. If a relative path is specified, the path will be relative to the directory where the main configuration file is at. All files in the specified directory will be read as additional configuration. Filenames starting with a dot are ignored.</dd> 
<dt><b>TIMESTAMP_FORMAT</b></dt> 
<dd>This variable specifies the format of the timestamp that is written in front of each row in the log file. The format string is in the same format as specified in the <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) manual page. The default is &quot;%c&quot; which is described as: &quot;the preferred date and time representation for the current locale&quot;. The environment variables LC_TIME, LC_ALL and LANG will affect how this time format will look. For example, setting LC_TIME=&quot;sv_SE.UTF8&quot; will give you Swedish timestamp representation. Other examples of format specifiers are:</dd>
</dl> <ul> <li><b>%d</b> - The day of the month as a decimal number (range 01 to 31)</li> <li><b>%b</b> - The abbreviated month name according to the current locale</li> <li><b>%Y</b> - The year as a decimal number including the century</li> <li><b>%H</b> - The hour as a decimal number using a 24-hour clock (range 00 to 23)</li> <li><b>%M</b> - The minute as a decimal number (range 00 to 59)</li> <li><b>%S</b> - The second as a decimal number (range 00 to 61)</li>
</ul>
<p>So, TIMESTAMP_FORMAT=&quot;%d %b %Y %H:%M:%S&quot; would give a timestamp looking something like: &quot;29 Nov 2005 22:31:59&quot;.</p> <dl> 
<dt><b>LISTEN_PORT</b></dt> 
<dd>The TCP and UDP port number to use for network communications. The default is 5300. Make sure to open this port for incoming traffic to the server on both TCP and UDP. Clients do not have to open any ports in their firewalls.</dd> 
<dt><b>SQL_TIMEOUT</b></dt> 
<dd>Use this configuration variable to set a time in seconds after which a clients audio is blocked if he has been talking for too long. The default is 0 (disabled).</dd> 
<dt><b>SQL_TIMEOUT_BLOCKTIME</b></dt> 
<dd>If a client has been talking for longer than the time specified in the <b>SQL_TIMEOUT</b> configuration variable he will not be able to talk again until the time in this configuration variable have elapsed. If not specified, the default is one second.</dd> 
<dt><b>CODECS</b></dt> 
<dd>A comma separated list of allowed codecs. For the moment only one codec can be specified. Choose from the following codecs: OPUS, SPEEX, GSM, S16 (uncompressed signed 16 bit), RAW (uncompressed 32 bit floats). The default is OPUS and you should have a very good reason for changing this since that codec provide both low bandwidth (~20kbps by default) and very good audio quality.</dd> 
<dt><b>TG_FOR_V1_CLIENTS</b></dt> 
<dd>Set which talk group to place protocol version 1 clients in. Without this configuration version 1 clients will not be able to use the reflector since they cannot select a talk group by themselves. Talk groups should normally be configured to start with the ITU-T E.212 Mobile Country Code (MCC) for your country, e.g. 240 for Sweden.</dd> 
<dt><b>RANDOM_QSY_RANGE</b></dt> 
<dd>Specify in which talk group range the reflector server should select random talk groups used when using the QSY functionality. The range is specified using two colon separated values. The first one is the lower limit and the second value is the number of talk groups in the range. As an example, if set to 1239900:100 QSY talk groups will be selected from the range 1239900 to 1239999. The recommended lower range to use is &lt;MCC&gt;9900 where MCC is the ITU-T E.212 Mobile Country Code for your country, e.g. 240 for Sweden.</dd> 
<dt><b>HTTP_SRV_PORT</b></dt> 
<dd>Set which port to use for the HTTP server. The HTTP server can be used to fetch reflector status. No port is set by default. Don't expose this port to the public Internet. There are multiple reasons for that. The built in web server is very simple and could be incompatible with some clients. It has not been audited for security problems so there may be security issues. There is also the risk of some client overwhelming the reflector with requests causing disturbances in the reflector operation. <p>Example: HTTP_SRV_PORT=8080</p> </dd> 
<dt><b>COMMAND_PTY</b></dt> 
<dd>Configure a path for a pseudo tty device to send runtime commands to the svxreflector. The device may be defined as COMMAND_PTY=/dev/shm/reflector_ctrl. See the &quot;COMMAND PTY&quot; section below for more information on how to use the command PTY.</dd> 
<dt><b>ACCEPT_CALLSIGN</b></dt> 
<dd>A regular expression for verifying that a received login callsign has the correct format. The default is to roughly match standard ham radio callsigns. Example: ACCEPT_CALLSIGN=&quot;S[A-M]\d[A-Z]{1,3}(?:-[A-Z0-9]{1,3})?&quot;</dd> 
<dt><b>REJECT_CALLSIGN</b></dt> 
<dd>A regular expression for rejecting login callsigns. This can be used to block some specific callsigns or even a whole range of callsigns. No callsigns are rejected by default. Example: REJECT_CALLSIGN=&quot;SM0XYZ|SM1ABC|SM2.*&quot;</dd> 
<dt><b>ACCEPT_CERT_EMAIL</b></dt> 
<dd>A regular expression for verifying that email addresses in a received certificate signing requests are valid. If unset, which is the default, all email addresses are accepted. If an invalid email address is received from a node it will be disconnected and an error message will be sent to the node. The following example should accept most email addresses at the same time as detecting most invalid ones. Example: ACCEPT_CERT_EMAIL=&quot;&quot;\w+(?:[-._+]\w+)*@\w+(?:\.\w+)*&quot;</dd> 
<dt><b>CERT_PKI_DIR</b></dt> 
<dd>The path to the directory containing PKI (Public Key Infrastructure) files. If a relative path is given, the value of the build time variable SVX_LOCAL_STATE_DIR (e.g. /var/lib/svxlink/) will be prepended. <p>Default: CERT_PKI_DIR=pki/</p> </dd> 
<dt><b>CERT_CA_KEYS_DIR</b></dt> 
<dd>The path to the directory containing private key files. If a relative path is given, the value of the CERT_PKI_DIR variable will be prepended. <p>Default: CERT_CA_KEYS_DIR=private/</p> </dd> 
<dt><b>CERT_CA_PENDING_CSRS_DIR</b></dt> 
<dd>The path to the directory containing unsigned CSR files. If a relative path is given, the value of the CERT_PKI_DIR variable will be prepended. <p>Default: CERT_CA_PENDING_CSRS_DIR=pending_csrs/</p> </dd> 
<dt><b>CERT_CA_CSRS_DIR</b></dt> 
<dd>The path to the directory containing signed CSR files. If a relative path is given, the value of the CERT_PKI_DIR variable will be prepended. <p>Default: CERT_CA_CSRS_DIR=csrs/</p> </dd> 
<dt><b>CERT_CA_CERTS_DIR</b></dt> 
<dd>The path to the directory containing signed certificate files. If a relative path is given, the value of the CERT_PKI_DIR variable will be prepended. <p>Default: CERT_CA_CERTS_DIR=certs/</p> </dd> 
<dt><b>CERT_CA_HOOK</b></dt> 
<dd>Set to a path for an external application that is run on CA events like when a CSR is received or when a certificate is signed. The following environment variables will be set up before running the external application.</dd>
</dl> <ul> <li><b>CA_OP</b>: Set to one of the strings PENDING_CSR_CREATE, PENDING_CSR_UPDATE or CSR_SIGNED, which should be self explanatory.</li> <li><b>CA_CSR_PEM</b>: CSR data in PEM format. This is not set for operation CSR_SIGNED.</li> <li><b>CA_CRT_PEM</b>: Certificate data in PEM format. This is only set for operation CSR_SIGNED.</li>
</ul> <h3>ROOT_CA, ISSUING_CA and SERVER_CERT sections</h3>
<p>These configuration sections is used to customize the contents of the different certificates that is generated by the reflector server.</p>
<dl> 
<dt><b>KEYFILE</b></dt> 
<dd>The path to the certificate private key file. If a relative path is given, the value of the CERT_CA_KEYS_DIR variable will be prepended.</dd> 
<dt><b>CSRFILE</b></dt> 
<dd>The path to the certificate signing request file. If a relative path is given, the value of the CERT_CA_CSRS_DIR variable will be prepended.</dd> 
<dt><b>CRTFILE</b></dt> 
<dd>The path to the certificate file. If a relative path is given, the value of the CERT_CA_CERTS_DIR variable will be prepended.</dd> 
<dt><b>COMMON_NAME</b></dt> 
<dd>The common name (CN) used in the subject of the certificate.</dd> 
<dt><b>ORG_UNIT</b></dt> 
<dd>The organizational unit (OU) used in the subject of the certificate. <p>Example: ORG_UNIT=&quot;VHF/UHF-sektionen&quot;</p> </dd> 
<dt><b>ORG</b></dt> 
<dd>The organization name (O) used in the subject of the certificate. <p>Example: ORG=SSA</p> </dd> 
<dt><b>LOCALITY</b></dt> 
<dd>The locality name (L) used in the subject of the certificate. <p>Example: LOCALITY=Boden</p> </dd> 
<dt><b>STATE</b></dt> 
<dd>The name of the state or province (ST) used in the subject of the certificate. <p>Example: STATE=Norrbotten</p> </dd> 
<dt><b>COUNTRY</b></dt> 
<dd>The ISO country code (C) used in the subject of the certificate. <p>Example: COUNTRY=SE</p> </dd> 
<dt><b>SUBJECT_ALT_NAME</b></dt> 
<dd>A comma separated list of subject alternative names. <p>Example: SUBJECT_ALT_NAME=DNS:public-hostname.example.org,IP:172.17.1.42</p> </dd> 
<dt><b>EMAIL_ADDRESS</b></dt> 
<dd>The email address that can be used to get in contact with the owner of the certificate. <p>Example: EMAIL_ADDRESS=sysop@svxlink.example.org</p> </dd>
</dl> <h3>USERS and PASSWORDS sections</h3>
<p>Previously, all users had to be specified in the USERS section. That is not needed anymore for nodes that use a SvxLink version &gt; 1.8.0. Usernames are totally arbitrary but typically the callsign is used. The purpose is to map each username to a password. However, the password is not given directly but instead a reference to the PASSWORDS section is given. It's done like this so that multiple nodes can share a single password.</p>
<p>An example of how the USERS and PASSWORDS sections may look is given below.</p>
<p> <br/> [USERS] <br/> SM0ABC-1=MyNodes <br/> SM0ABC-2=MyNodes <br/> SM1XYZ=SM1XYZ</p>
<p> <br/> [PASSWORDS] <br/> MyNodes=&quot;A very strong password!&quot; <br/> SM1XYZ=&quot;Another very good password?&quot;</p>
<p>This will set up <b>SM0ABC-1</b> and <b>SM0ABC-2</b> to use the same password specified by <b>MyNodes</b> in the PASSWORDS section. User <b>SM1XYZ</b> have his own password.</p> <h3>Talkgroup Configuration Sections</h3>
<p>It is possible to set configuration parameters that are only applied to one talkgroup. Those parameters are placed in a configuration section named &quot;TG#&lt;talkgroup id&gt;&quot;. Example:</p>
<p> <br/> [TG#9999] <br/> AUTO_QSY_AFTER=300 <br/> ALLOW=S[A-M]\\d.*|LA8PV <br/> ALLOW_MONITOR=S[A-M]3.* <br/> SHOW_ACTIVITY=0</p>
<p>The following configuration variables are valid in a talkgroup configuration section.</p>
<dl> 
<dt><b>AUTO_QSY_AFTER</b></dt> 
<dd>Set this to the number of seconds after which an automatic QSY to a random talkgroup is requested. This is typically used to keep call channels and wide area channels clear so that stations does not dwell there for too long. Auto QSY is only triggered directly aftar a talker stop event. The default is that auto QSY is disabled (AUTO_QSY_AFTER=0).</dd> 
<dt><b>ALLOW</b></dt> 
<dd>A regular expression that must match the whole callsign of the nodes that try to select this talkgroup. The regular expression standard used is the same as for ECMAScript with the exception that the backslash special patterns (e.g. \s, \d etc) must be expressed with double backslash notation (e.g. \\s, \\d etc). <p>An example that match most Swedish callsigns and a specific Norwegian one is &quot;S[A-M]\\d.*|LA8PV&quot;. That expression will for example match LA8PV, SM0SVX, SK3W, SA7ABC etc.</p> </dd> 
<dt><b>ALLOW_MONTOR</b></dt> 
<dd>A regular expression that must match the whole callsign of the nodes that try to monitor this talkgroup. The regular expression standard used is the same as for ECMAScript with the exception that the backslash special patterns (e.g. \s, \d etc) must be expressed with double backslash notation (e.g. \\s, \\d etc). <p>An example that match most Swedish callsigns in district 3 is &quot;S[A-M]3.*&quot;. That expression will for example match SA3ABC, SM3XYZ, SK3GK, SH3YZX etc.</p> </dd> 
<dt><b>SHOW_ACTIVITY</b></dt> 
<dd>If set to 0, do not indicate in the http status message when the talkgroup is in use by a node. Default is 1 = show activity.</dd>
</dl> <h2>COMMAND PTY</h2>
<p>If a command PTY has been set up using the COMMAND_PTY configuration variable it is possible to use the commands described below to control some functions in the reflector server. The commands can be sent to the PTY by using the following shell command:</p>
<p><b> echo THE COMMAND &gt;/dev/shm/reflector_ctrl</b></p>
<p>Valid commands are:</p>
<dl> 
<dt><b>CFG &lt;section&gt; &lt;tag&gt; &lt;value&gt;</b></dt> 
<dd>Read or set configuration. Configuration variables that is set is not persisted so the new setting will be lost on next restart. If the command is used without arguments, the full configuration will be listed. If only a section is given, that section will be listed. If both section and tag is given, only that specific configuration variable will be listed. If in addition a value is given, that specific configuration variable will be set to that value.</dd> 
<dt><b>NODE BLOCK &lt;callsign&gt; &lt;blocktime seconds&gt;</b></dt> 
<dd>Temporarily block a node from being a talker for the given number of seconds. The node will still be able to choose the talkgroup and listen to the audio but will not be able to participate in the QSO. This command is good to use when a node is disturbing a QSO for whatever reason. The blocktime till be reset to the given value each time the node try to send audio to the reflector. Setting a blocktime of 0 will remove the block. The block is also removed if the node disconnects.</dd> 
<dt><b>CA LS|LSC|LSP|SIGN &lt;callsign&gt;|RM &lt;callsign&gt;</b></dt> 
<dd>The <b>CA</b> command is used to manipulate the Certificate Authority part of the reflector server. <br/> <b>CA LS</b> is used to list all certificates and pending CSRs (Certificate Signing Requests). <br/> <b>CA LSC</b> and <b>CA LSP</b> are used to list only the certificates or pending CSRs respectively. <br/> <b>CA SIGN</b> is used to sign a pending CSR for the given callsign. Note that the callsign is case-sensitive. <br/> <b>CA RM</b> Remove all certificate files associated with the given callsign. Note that it is NOT sufficient to remove the files to stop the given callsign from logging in. If the node already has a valid certificate, it can be used to log in. To stop a node from logging in, use the REJECT_CALLSIGN configuration variable.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/svxlink/svxreflector.conf</i></dt> 
<dd>The system wide configuration file.</dd> 
<dt><i>~/.svxlink/svxreflector.conf</i></dt> 
<dd>Per user configuration file.</dd> 
<dt><i>/etc/svxlink/svxreflector.d/*</i></dt> 
<dd>Additional configuration files. This directory is setup by the CFG_DIR configuration variable.</dd>
</dl> <h2>AUTHOR</h2>
<p>Tobias Blomberg (SM0SVX) &lt;sm0svx at svxlink dot org&gt;</p> <h2>REPORTING BUGS</h2>
<p>Bugs should be reported using the issue tracker at https://github.com/sm0svx/svxlink.</p>
<p>Questions about SvxLink should not be asked using the issue tracker. Instead use the group set up for this purpose at groups.io: https://groups.io/g/svxlink</p> <h2>SEE ALSO</h2>
<p><b>svxreflector</b>(1), <b>svxlink</b>(1), <b>svxlink.conf</b>(5),</p>
