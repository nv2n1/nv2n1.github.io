---
title: "ser2net.yaml(5)"
name: "ser2net-yaml"
section: "5"
letter: "s"
url: "/docs/linux/man/5-ser2net-yaml/"
description: "/etc/ser2net/ser2net.yaml – Serial to network proxy configuration file"
---

<p>/etc/ser2net/ser2net.yaml – Serial to network proxy configuration file</p>
 <h2>DESCRIPTION</h2>
<p>ser2net used to be a program for connection network connections to serial ports. It's now a program for connecting accepter gensio to connecting gensios. See gensio(5) for details on gensios.</p>
<p>ser2net is configured with YAML, which is flexible and easy to use. Look at yaml documentation on the internet for how that works.</p>
<p>However, there are two types of YAML files that ser2net can use: version 1 and version 2. Version 1 YAML files have more capability than version 2 files, but they are non-standard YAML, a standard YAML parser cannot read them. ser2net will autodetect the version based upon what it finds.</p>
<p>In version 2, you can have multiple documents in a file and ser2net will read all of them. YAML separates documents in a file with a single &quot;---&quot; by itself at the beginning of a line. Though you can only have one set of defaults, defines, connections, etc. in a document, you can have multiple documents in a file to allow more than one. You might, for instance, group all the connections with a certain set of defaults into its own document.</p>
 <h2>DEFINE SPECIFICATION</h2>
<p>YAML has the ability to create aliases that can be used elsewhere in the configuration file. These can be used for tying things together between parts of the file, or (as an extension to YAML) for string substitution.</p>
<p>You define an alias in version 1 with the following:</p>
<dl> 
 
<dd>define: &amp;aliasname alias text</dd>
</dl>
<p>This will create an alias with the given name. Then you can use it elsewhere like:</p>
<dl> 
 
<dd>banner: *aliasname</dd>
</dl>
<p>and the banner will be &quot;alias text&quot;. Unlike standard YAML, you can also use this inside strings using</p>
<dl> 
 
<dd>*(aliasname)</dd>
</dl>
<p>so if you have</p>
<dl> 
 
<dd>banner: My banner *(aliasname) is here</dd>
</dl>
<p>The banner will be &quot;My banner alias text is here&quot;. See the YAML documentation for how spaces are handled, but as a note, use quotes if you are not sure, like:</p>
<dl> 
 
<dd>define: &amp;aliasname &quot;alias text&quot; <br/> banner: &quot;My banner *(aliasname) is here&quot;</dd>
</dl>
<p>If you for some reason need &quot;*(&quot; in your text, use &quot;*(*&quot; for that.</p>
<p>For version 2 YAML files, the definition is:</p>
<dl> 
 
<dd>defines: <br/> aliasname: alias text <br/> aliasname2: alias text 2</dd>
</dl>
<p>where you can list as many aliases as you like. In version 2, you always refer to an alias with &quot;=&quot; instead of &quot;*&quot;, like:</p>
<dl> 
 
<dd>banner: &quot;My banner =(aliasname) is here&quot;</dd>
</dl>
<p>and if you for some reason need &quot;=(&quot; in your text, use &quot;=(=&quot; for that.</p>
<p>In version 2, per standard YAML, you can only have one defines section, so they must all be together.</p>
 <h2>INCLUDING OTHER FILES</h2>
<p>A YAML file may include another file at the main level, with:</p>
<dl> 
 
<dd>include: &lt;filename&gt;</dd>
</dl>
<p>This filename can include globs, and all referenced files are included. These must be full yaml files, but are included in context at this point, with all the defines, connection names, etc. This can let you have individual connections in individual files to ease management.</p>
<p>In version 2, You can only have one include in each document for legal YAML, so if you need multiple includes you will have to have multiple documents.</p>
 <h2>USING EXTERNAL FILES</h2>
<p>You may want to store passwords and such in external files for better security. For version 1, putting &quot;*{filename}&quot; in a YAML scalar will put the file's contents into the scalar at that point. If you need a &quot;*{&quot; in the string for some reason, use &quot;*{*&quot;.</p>
<p>For version 2, use &quot;={filename}&quot; instead. And &quot;={=&quot; to include a &quot;={&quot; in a file.</p>
 <h2>CONNECTION SPECIFICATION</h2>
<p>A connection is a structure that describes how to connect an accepting gensio to a connecting gensio.</p>
<p>An connection specification in version 1 starts with:</p>

<p>connection: &amp;&lt;alias&gt;</p><p>&lt;definition&gt;</p> <p>In version 2, it's specified as:</p>
<p>connections:</p><p>&lt;alias&gt;:</p><p>&lt;definition&gt;</p> <p>In version 2, all the connections must occur together in one place.</p>
<p>The &lt;definition&gt; of a connection is the same for version 1 and version 2:</p>
<p>accepter: &lt;accepter&gt;
<br/>
timeout: &lt;number&gt;
<br/>
enable: on|off
<br/>
connector: &lt;connector&gt;
<br/>
options:</p><p>&lt;option name&gt;: &lt;option value&gt;
<br/>
&lt;option name&gt;: &lt;option value&gt;...</p> <p>An &lt;accepter&gt; is an accepting gensio specification. When ser2net receives a connection on the accepter, it attempts to make a connection to the &lt;connector&gt; gensio. The alias is required, it sets the name that is used for the connection in the admin interface and for referencing from rotators.</p>
<p>If the connection receive no activity in &lt;timeout&gt; seconds, ser2net will close the connection. Setting &lt;timeout&gt; to zero disables the timeout. The timeout field is optional and defaults to zero.</p>
<p>The timeout has some subtle workings about it. Any data from the accepter port will reset the timer. Data sent is a little more subtle, as it doesn't mean the remote end is actually there. ser2net attempts to look into the local queues to see if data is pending to be sent. If it detects that the other end is not accepting bytes, it considers that port &quot;stuck&quot; and will only consider ports that are stuck; a stuck port will not case other ports to time out. If no port is stuck, any data transmitted will reset the timer.</p>
<p>The connection may be enabled or disabled with the enable. The enable field is optional and defaults to on. This is useful for temporarily disabling port by setting enable to off and sending a SIGHUP. If there are users connected and you disable a port and send a SIGHUP, the users will be kicked off.</p>
<p>An option is a configuration setting that doesn't have anything to do with specific gensios, they are controls for ser2net in general. The option section is optional.</p>
<p>See gensio(5) for a lot of information about the specific gensios available.</p>
<p>To allow a TCP connection to a serial port and ignore modem control, you can do:</p>
<p>connection: &amp;toS0tcp</p><p>accepter: tcp,1234
<br/>
connector: serialdev,/dev/ttyS0,local</p> <p>Both accepting and connecting gensios stack, so if you want to add telnet with RFC2217 support, you can do:</p>
<p>connection: &amp;toS0telnet</p><p>accepter: telnet(rfc2217),tcp,1234
<br/>
connector: serialdev,/dev/ttyS0,local</p> <p>If you want to accept a telnet over SCTP connection only on IPv6 localhost and connect to a telnet connection with SSL over tcp, you can do:</p>
<p>connection: &amp;tomyhost</p><p>accepter: telnet,sctp,::1,1234
<br/>
connector: telnet,ssl,tcp,myhost.domain.org,1234</p> <p>RFC2217 support only make sense with a serial-capable device as the connector. Also note that IPv6 is fully supported. Accepters will generally default to being both IPv4 and IPv6 unless otherwise specified. See gensio(5) for details.</p>
<p>And yes, SCTP is supported and is highly recommended if you can use it. Multi-homing alone is worth it.</p>
<p>You could create a secure login with telnet RFC2217 support that then connects to an IPMI sol connection. Notice how splitting the connector line is done with YAML.</p>
<p>connection: &amp;authsol</p><p><br/>
accepter: telnet(rfc2217),mux,certauth,ssl,sctp,1234
<br/>
connector: ipmisol,lan -U ipmiusr -P test -p 9001
</p>
<p>ipmiserver.domain.org,9600</p>
<p><br/>
options:</p><p>banner: My banner</p> <p>These are some examples. For SSL and certauth, I have ignored the authentication configuration, more on that later. Using authentication is strongly recommended, it's easy now with gtlssh and if you need to use it from a program, it's easy with gensio. There is even python support. Adding support for other scripting languages shouldn't be too hard.</p>
 <h3>SPECIAL STRING HANDLING</h3>
<p>Some string values, like banners, have special formatting for inserting various values. These are all prepended with '\'. This takes the standard &quot;C&quot; \x characters.</p>

<p>\a - bell
<br/>
\b - backspace
<br/>
\f - form feed
<br/>
\n - newline
<br/>
\r - carriage return
<br/>
\t - tab
<br/>
\v - vertical tab
<br/>
\\ - \
<br/>
\? - ?
<br/>
\' - '
<br/>
\&quot; - &quot;
<br/>
\nnn - octal value for nnn
<br/>
\xXX - hex value for XX
<br/>
\d - The connector string (/dev/ttyS0, etc.)
<br/>
\o - The name of the connection.
<br/>
\p - Network port number
<br/>
\B - The serial port parameters (eg 9600N81) if applicable
<br/>
\Y -&gt; year
<br/>
\y -&gt; day of the year (days since Jan 1)
<br/>
\M -&gt; month (Jan, Feb, Mar, etc.)
<br/>
\m -&gt; month (as a number)
<br/>
\A -&gt; day of the week (Mon, Tue, etc.)
<br/>
\D -&gt; day of the month
<br/>
\e -&gt; epoc (seconds since Jan 1, 1970)
<br/>
\U -&gt; microseconds in the current second
<br/>
\p -&gt; local port number
<br/>
\I -&gt; remote IP address (in dot format)
<br/>
\H -&gt; hour (24-hour time)
<br/>
\h -&gt; hour (12-hour time)
<br/>
\i -&gt; minute
<br/>
\S -&gt; second
<br/>
\q -&gt; am/pm
<br/>
\P -&gt; AM/PM</p>
<p>These sequences may be used to make the filename unique per open and identify which port/device the filename was for. Note that in filenames when using \d or \o, everything up to and including last / in the device name is removed, because you can't have a / in a filename. So in a filename /dev/ttyS0 would become just ttyS0.</p>
<p>Note that in banners and other strings going out (not filenames) you <b>must</b> use \r\n to send a new line; this is raw handling and \n will only go down one line, it will not return to the beginning of the line.</p>
 <h3>CONNECTION SPECIFICATION OPTIONS</h3>
<dl> 
<dt><i>kickolduser: true|false</i></dt> 
<dd>sets the port so that the previous user will be kicked off if a new user comes in. Useful if you forget to log off from someplace else a lot.</dd> 
<dt><i>timeout-on-os-queue: true|false</i></dt> 
<dd>Normally ser2net only uses it's internal counts to know when to time out a connection. If a remote end OS crashes or the network fails, writes will go into the OS queue until that fills up, then writes will stop in ser2net. That can take a long time. <p>This option modifies the behavior to take the OS queue into account. If it doesn't see the OS queue sending data out for the timeout, it will shut down.</p> <p>Though this is probably a good idea in general, it is false by default to preserve old behavior since this was added later. It may switch to true by default on a major release.</p> </dd> 
<dt><i>banner: &lt;banner string&gt;</i></dt> 
<dd>displays the given banner when a client connects. It uses string handling as described in &quot;SPECIAL STRING HANDLING&quot; above.</dd> 
<dt><i>signature: &lt;signature string&gt;</i></dt> 
<dd>sends RFC2217 signature on clients request. This may be an empty string.</dd> 
<dt><i>openstr: &lt;openstr name string&gt;</i></dt> 
<dd>Send the given string to the device on first open. This may be an empty string. It uses string handling as described in &quot;SPECIAL STRING HANDLING&quot; above.</dd> 
<dt><i>closestr: &lt;closestr name&gt;</i></dt> 
<dd>Send the given string to the device on final close. This may be an empty string. It uses string handling as described in &quot;SPECIAL STRING HANDLING&quot; above.</dd> 
<dt><i>closeon: &lt;closeon string&gt;</i></dt> 
<dd>If the given string is seen coming from the connector side of the connection, close the connection. The comparison here is, for simplicity, simplistic. Complex expressions with repetitive things may not compare correctly. For instance, if your closeon strings is &quot;ababc&quot; and your input strings is &quot;abababc&quot;, the comparison will fail because the comparison algorithm will see &quot;ababa&quot; and will fail on the final &quot;a&quot; and start over at &quot;abc&quot;, which won't match. This shouldn't cause a problem most cases, but if it does, contact the authors and it can be improved.</dd> 
<dt><i>accepter-retry-time: &lt;time in seconds&gt;</i></dt> 
<dd>If the accepter does not come up at startup, wait this many seconds and retry it.</dd> 
<dt><i>connector-retry-time: &lt;time in seconds&gt;</i></dt> 
<dd>On a connect-back port, if the connector does not come up or goes down. wait this many seconds and retry it.</dd> 
<dt><i>trace-read: &lt;filename&gt;</i></dt> 
<dd>When the acceptor is opened, open the given file and store all data read from the physical device (and thus written to the client's network/acceptor port) in the file. If the file already exists, it is appended. The file is closed when the port is closed. The filename uses string handling as described in &quot;SPECIAL STRING HANDLING&quot; above.</dd> 
<dt><i>trace-write: &lt;filename&gt;</i></dt> 
<dd>Like tr, but traces data written to the connecting gensio.</dd> 
<dt><i>trace-both: &lt;filename&gt;</i></dt> 
<dd>trace both read and written data to the same file. Note that this is independent of tr and tw, so you may be tracing read, write, and both to different files.</dd> 
<dt><i>trace-hexdump: true|false</i></dt> 
<dd>turns on/off hexdump output to all trace files. Each line in the trace file will be 8 (or less) bytes in canonical hex+ASCII format. This is useful for debugging a binary protocol.</dd> 
<dt><i>trace-timestamp: true|false</i></dt> 
<dd>adds/removes a timestamp to all of the trace files. A timestamp is prepended to each line if hexdump is active for the trace file. A timestamped line is also recorded in the trace file when a remote client connects or disconnects from the port.</dd> 
<dt><i>[trace-read-|trace-write-|trace-both-]hexdump: true|false</i></dt> 
<dd>turns on/off hexdump output for only one trace file. May be combined with hexdump. Order is important.</dd> 
<dt><i>[trace-read-|trace-write-|trace-both-]timestamp: true|false</i></dt> 
<dd>adds/removes a timestamp to only one the trace files May be combined with [-]timestamp. Order is important.</dd> 
<dt><i>telnet-brk-on-sync: true|false</i></dt> 
<dd>causes a telnet sync operation to send a break. By default data is flushed until the data mark, but no break is sent.</dd> 
<dt><i>chardelay: true|false</i></dt> 
<dd>enables the small wait after each character received on the connecting gensio before sending data on the accepted gensio. Normally ser2net will wait the time it takes to receive 2 serial port characters, or at least 1000us, before sending. This allows more efficient use of network resources when receiving large amounts of data, but gives reasonable interactivity. Default is true. <p>Note that this feature is designed to balance network efficiency and interactivity. It is not designed to give guarantees of minimum chunk of data size, as task scheduling and network stacks can modify these things, too.</p> </dd> 
<dt><i>chardelay-scale: &lt;number&gt;</i></dt> 
<dd>sets the time, measured in tenths of serial port characters, to wait after receiving from nothing from the connection before sending to the accepted gensio. So setting this to 25 will cause ser2net to wait the amount of time it takes to receive 2.5 serial port characters after receiving the last character before sending the data on to the TCP port. The default value is 20, max is 1000. This is ignored for non-serial gensios.</dd> 
<dt><i>chardelay-min: &lt;number&gt;</i></dt> 
<dd>is the same as chardelay-scale, but in microseconds. The larger of chardelay-scale and chardelay-min is used. The default value is 1000, max is 100000.</dd> 
<dt><i>chardelay-max: &lt;number&gt;</i></dt> 
<dd>sets the maximum delay that ser2net will wait, in microseconds, after receiving a character, before sending the data. The default value is 20000, max is 1000000. This keeps the connection working smoothly at slow speeds.</dd> 
<dt><i>sendon: &lt;sendon string&gt;</i></dt> 
<dd>If the given string is seen coming from the connector side of the connection, sends buffered data up to and including the string. Disabled by default. As an example, this can be set to \r\n with appropriate chardelay settings to send one line at a time. It uses string handling as described in &quot;SPECIAL STRING HANDLING&quot; above. See the notes on the closeon string for important information on how the comparison is done.</dd> 
<dt><i>dev-to-net-bufsize: &lt;number&gt;</i></dt> 
<dd>sets the size of the buffer reading from the connecting gensio and writing to the accepted gensio.</dd> 
<dt><i>net-to-dev-bufsize: &lt;number&gt;</i></dt> 
<dd>sets the size of the buffer reading from the accepted gensio and writing to the connecting gensio.</dd> 
<dt><i>led-tx: &lt;led-alias&gt;</i></dt> 
<dd>use the previously defined led to indicate serial tx traffic on this port. For version 2 this should be a YAML alias, like *led2. For version 2 just use the name, like led2.</dd> 
<dt><i>led-rx: &lt;led-alias&gt;</i></dt> 
<dd>use the previously defined led to indicate serial rx traffic on this port. For version 2 this should be a YAML alias, like *led2. For version 2 just use the name, like led2.</dd> 
<dt><i>led-conn: &lt;led-alias&gt;</i></dt> 
<dd>use the previously defined led to indicate as user is connected to the port. For version 2 this should be a YAML alias, like *led2. For version 2 just use the name, like led2.</dd> 
<dt><i>max-connections: &lt;number&gt;</i></dt> 
<dd>set the maximum number of connections that can be made on this particular TCP port. If you make more than one connection to the same port, each ports output goes to the device, and the device output goes to all ports simultaneously. See &quot;MULTIPLE CONNECTIONS&quot; below for details. The default is 1.</dd> 
<dt><i>remaddr: &lt;addr&gt;[;&lt;addr&gt;[;...]]</i></dt> 
<dd>specifies the allowed remote connections, where the addr is a standard address, generally in the form &lt;ip address&gt;,&lt;port&gt;. Multiple addresses can be separated by semicolons, and you can specify remaddr more than once.</dd> 
<dt>If you set the port for an address to zero, ser2net will accept a</dt> 
<dd>connection from any port from the given network host.</dd> 
<dt><i>no-con-to-acc: true|false</i></dt> 
<dd>If true, do not transfer any data from the connector to the accepter. Throw any data received from the connecter away.</dd> 
<dt><i>no-acc-to-con: true|false</i></dt> 
<dd>If true, do not transfer any data from the accepter to the connecter. Throw any data received from the accepter away.</dd> 
<dt><i>connback: &lt;connector&gt;[;&lt;connector&gt;[;...]]</i></dt> 
<dd>specifies reverse connections that will be made when data comes in on the device. When data comes in on the device side (the connection's main connector) ser2net will connect to each connback specified. No connection is made until data comes in, and normal connection timeouts apply. <p>Note that this will use one of the connection's connections all the time. You may need to increase max-connections if you need more than one or want to accept incoming connections, too.</p> <p>Connect back addresses must match the format of the accepter address. So, for instance, if your accepter is &quot;telnet,tcp,1234&quot; your connect back address must be something like &quot;telnet,tcp,hostname,1123&quot;.</p> <p>The port will send no data to any connect back unless all the connect backs are connected.</p> <p>A connect back port can also have connections made to it if you set the number of connections larger than the number of connect backs specified. However, those connections will receive no data from the port uness all connect backs have been established.</p> </dd> 
<dt><i>connback-timeout: &lt;time in seconds&gt;</i></dt> 
<dd>specifies a separate timeout for connect back ports. Normally it uses the main timeout, this lets you have a different one. Setting it to zero, like the main timeout, disables the timeout.</dd> 
<dt><i>authdir: &lt;directory string&gt;</i></dt> 
<dd>specified the authentication directory to use for this connection.</dd> 
<dt><i>pamauth: &lt;service name&gt;</i></dt> 
<dd>Enables PAM authentication and sets the PAM service name.</dd> 
<dt><i>allowed-users: &lt;space separated list of names&gt;</i></dt> 
<dd>The users that are allowed to use this connections. This has no meaning if authentication is not enabled on the connections. If this is not set or defaulted, all users are allowed. If this is set to an empty set of users, then no users are allowed. This may be specified more than once, each one adds more users.</dd> 
<dt><i>mdns: true|false</i></dt> 
<dd>Enables/disables mdns support for the connection. If you set this and mdns is available, ser2net will create a service on mdns for the port.</dd> 
<dt><i>mdns-interface: &lt;num&gt;</i></dt> 
<dd>Sets the specific network interface to advertise the device. Defaults to -1, which means all network interfaces.</dd> 
<dt><i>mdns-nettype: unspec|ipv4|ipv6</i></dt> 
<dd>Sets which network type to provide for the device advertisement. Defaults to unspec, which means do ipv4 and ipv6.</dd> 
<dt><i>mdns-name: &lt;string&gt;</i></dt> 
<dd>Sets the name in the mDNS advertisement. Defaults to the connection name.</dd> 
<dt><i>mdns-type: &lt;string&gt;</i></dt> 
<dd>Sets the type in the mDNS advertisement. Defaults to &quot;_iostream._xxx&quot; where xxx is either tcp, udp # # or sctp base on the gensio type.</dd> 
<dt><i>mdns-domain: &lt;string&gt;</i></dt> 
<dd>Sets the name in the mDNS advertisement. Defaults to the system setting. Don't set this unless you really know what you are doing.</dd> 
<dt><i>mdns-host: &lt;string&gt;</i></dt> 
<dd>Sets the host in the mDNS advertisement. Defaults to the system setting. Don't set this unless you really know what you are doing.</dd> 
<dt><i>mdns-txt: &lt;string&gt;</i></dt> 
<dd>Adds a text string to the mDNS advertisement. The string should be in the form &quot;name=value&quot;. You can put anything you want in the strings. Two default strings are added by ser2net: &quot;provider=ser2net&quot; and &quot;gensiostack=...&quot; where the stack of gensios is added, like &quot;telnet(rfc2217),tcp)&quot;. The idea of gensiostack is you can just tack on the address to the end an make a connection using str_to_gensio().</dd> 
<dt><i>mdns-sysattrs: true|false</i></dt> 
<dd>On Linux adds system attributes from sysfs for USB serial ports to the mDNS txt fields. If the serial port is USB, it adds &quot;devicetype=serialusb&quot; and the following attributes from sysfs: bInterfaceNumber, interface, idProduct, idVendor, serial, manufacturer, product. If they are not present in sysfs, they are not added. If the serial port is not USB, then &quot;devicetype=serial&quot; is added. <p>Note: Be *very* careful when using a gensiostack with str_to_gensio(). Just blindly calling str_to_gensio() with it could result in significant security issues, as it can pass pty, stdio, trace, etc. gensios in it. You must either validate that the stack is a safe set or just use it for information. You have been warned. Be careful.</p> </dd>
</dl> <h2>ROTATOR</h2>
<p>A rotator allows a single network connection to connect to one of a number of connections.</p>
<p>A version 1 rotator specification starts with:</p>
<p>rotator: &amp;&lt;alias&gt;</p><p>&lt;definition&gt;</p> <p>A version 2 rotator specification starts with:</p>

<p>rotators:</p><p>&lt;alias&gt;:</p><p>&lt;definition&gt;</p> <p>Just like connections, in version 2 you have to put all the rotators together.</p>
<p>The definition of a rotator is almost the same between version 1 and version 2:</p>

<p>accepter: &lt;accepter&gt;
<br/>
connections: [</p><p>&lt;connection alias&gt;,
<br/>
&lt;connection alias&gt;....</p><p>]
<br/>
options:</p><p>&lt;option name&gt;: &lt;option val&gt;
<br/>
&lt;option name&gt;: &lt;option val&gt;...</p> <p>A rotator has four possible options, &quot;authdir&quot;, &quot;pamauth&quot;, &quot;allowed-users&quot;, and &quot;accepter-retry-time&quot;, both same as connections.</p>
<p>For version 1, you should use YAML aliases for the connections. For version 2, just use the alias names.</p>
<p>Connections to the accepter will go through the set of connections and find the first unused one and use that. The next connection will start after the last connection used. Note that disabled connections are still accessible through rotators.</p>
<p>Note that the security of the connection is <b>NOT</b> used, only the security of the rotator.</p>
 <h2>SER2NET DEFAULTS</h2>
<p>To set a default in version 1, do:</p>
<p>default:</p><p><br/>
name: &lt;default name&gt;
<br/>
value: &lt;default value&gt;
<br/>
class: &lt;default class&gt;</p> <p>In version 2, like other things, the defaults are all in one place in a document, like:</p>
<p>defaults:</p><p>&lt;name&gt;:</p><p>value: &lt;default value&gt;
<br/>
class: &lt;default class&gt;</p><p>&lt;name2&gt;:</p><p>value: &lt;default value&gt;
<br/>
class: &lt;default class&gt;</p> <p>The class is optional, if it is not there it sets the base default for all classes that is used unelss overridden for a specific class. If the class is there, it sets the default for a specific gensio class. There is also a ser2net class that is for ser2net specific options.</p>
<p>The class is useful if you want different values for different gensio types. For instance, if you wanted all serial ports to run at 9600 baud and all IPMI SOL connections to run at 115200 baud, you could do:</p>
<p>default:</p><p>name: speed
<br/>
value: 9600
<br/>
class: serialdev</p><p>default:</p><p>name: speed
<br/>
value: 115200
<br/>
class: ipmisol</p> <p>The value is also optional, if it is not present a string value is set to NULL and an integer value is set to 0.</p>
<p>The order in the file is important, you must set a default before it is used, and you can change the value of the default. It will affect all uses following the setting.</p>
<p>To delete a default value for class (so it will use the base default), for version 1 do:</p>
<p>delete_default:</p><p>name: &lt;default name&gt;,
<br/>
class: &lt;default class&gt;</p> <p>For version 2, do:</p>
<p>delete_defaults:</p><p>&lt;default name&gt;: [ &lt;class1&gt;, &lt;class2&gt;, ... ]
<br/>
&lt;default name2&gt;: [ &lt;class1&gt;, &lt;class2&gt;, ... ]</p><p>and it will delete the defaults for the classes in the list after it.</p><p>You must supply the class, you cannot delete base defaults.</p>
<p>The following default values are specific to ser2net, given with their default values:</p>
<dl> 
<dt><b>telnet-brk-on-sync: false</b></dt> 
<dd>If a telnet sync is received, send a break on the connected gensio (if applicable). By default data is flushed until the data mark, but no break is sent.</dd> 
<dt><b>kickolduser: false</b></dt> 
<dd>If a new user comes in on a connection that already has a user, kick off the previous user.</dd> 
<dt><b>chardelay: true</b></dt> 
<dd>Enable asmall wait after each character received on the serial port before sending data on the TCP port. Normally ser2net will wait the time it takes to receive 2 serial port characters, or at least 1000us, before sending on the TCP port. This allows more efficient use of network resources when receiving large amounts of data, but gives reasonable interactivity.</dd> 
<dt><b>chardelay-scale: 20</b></dt> 
<dd>sets the number of serial port characters, in tenths of a character, to wait after receiving from the serial port and sending to the TCP port. So setting this to 25 will cause ser2net to wait the amount of time it takes to receive 2.5 serial port characters before sending the data on to the TCP port. This can range from 1-1000.</dd> 
<dt><b>chardelay-min: 1000</b></dt> 
<dd>sets the minimum delay that ser2net will wait, in microseconds. If the calculation for chardelay-scale results in a value smaller than this number, this number will be used instead. The default value is 1000. This can range from 1-100000.</dd> 
<dt><b>net-to-dev-bufsize: 64</b></dt> 
<dd>sets the size of the buffer reading from the network port and writing to the serial device.</dd> 
<dt><b>dev-to-net-bufsize: 64</b></dt> 
<dd>sets the size of the buffer reading from the serial device and writing to the network port.</dd> 
<dt><b>max-connections: 1</b></dt> 
<dd>set the maximum number of connections that can be made on this particular TCP port. If you make more than one connection to the same port, each ports output goes to the device, and the device output goes to all ports simultaneously. See &quot;MULTIPLE CONNECTIONS&quot; below. for details.</dd> 
<dt><b>remaddr: [!]&lt;addr&gt;[;[!]&lt;addr&gt;[;...]]</b></dt> 
<dd>specifies the allowed remote connections, where the addr is a standard address in the form (see &quot;network port&quot; above). Multiple addresses can be separated by semicolons, and you can specify remaddr more than once. If you set the port for an address to zero, ser2net will accept a connection from any port from the given network host. If a &quot;!&quot; is given at the beginning of the address, the address is a &quot;connect back&quot; address. If a connect back address is specified, one of the network connections (see max-connections) is reserved for that address. If data comes in on the device, ser2net will attempt to connect to the address. This works on TCP and UDP.</dd> 
<dt><b>authdir: /usr/share/ser2net/auth</b></dt> 
<dd>The authentication directory for ser2net. The AUTHENTICATION for more details.</dd> 
<dt><b>authdir-admin: /etc/ser2net/auth</b></dt> 
<dd>The authentication directory for ser2net for admin connections. The &quot;ADMIN_CONNECTIONS&quot; for more details.</dd> 
<dt><b>pamauth: &lt;NULL&gt;</b></dt> 
<dd>The PAM service name for ser2net PAM authentication (&lt;NULL&gt; for disabled).</dd> 
<dt><b>pamauth-admin: &lt;NULL&gt;</b></dt> 
<dd>The PAM service name for ser2net admin connection PAM authentication (&lt;NULL&gt; for disabled). See &quot;ADMIN_CONNECTIONS&quot; for more details.</dd> 
<dt><b>mdns-interface: -1</b></dt> 
<dd>The default mDNS interface.</dd> 
<dt><b>mdns-type: &lt;NULL&gt;</b></dt> 
<dd>The default mDNS type.</dd> 
<dt><b>mdns-domain: &lt;NULL&gt;</b></dt> 
<dd>The default mDNS domain.</dd> 
<dt><b>mdns-host: &lt;NULL&gt;</b></dt> 
<dd>The default mDNS host.</dd>
</dl> <h2>ADMIN CONNECTIONS</h2>
<p>There is an admin accepter that you can define for ser2net, it lets you log in, look at status, and change some things. See &quot;ADMIN INTERFACE&quot; in <a href="/docs/linux/man/8-ser2net/">ser2net</a>(8) for detail on how to use it. The format is:</p>
<p>admin: [&amp;&lt;name&gt;]</p><p>accepter: &lt;accepter&gt;
<br/>
options:</p><p>&lt;option name&gt;: &lt;option value&gt;
<br/>
&lt;option name&gt;: &lt;option value&gt;...</p> <p>The following authentications options available are &quot;authdir-admin&quot;, which sets the authentication directory for the admin port and &quot;pamauth-admin&quot; which sets the PAM service name and enables PAM authentication. Both are different than &quot;authdir&quot; resp. &quot;pamauth&quot; for connections, though you can set it to the same value.</p>
<p>In addition, the same mdns option are available for admin ports as are available for connections. And you can set an optional alias that will also set the mdna name.</p>
<p>Like connections, default mdns options work for &quot;mdns-interface&quot;, &quot;mdna-type&quot;, &quot;mdns-domain&quot;, and &quot;mdns-host&quot;. Unlike connections, the &quot;mdns&quot; boolean does not come from the default, you must specify it as an admin option to turn on mdns for the admin port. This is to allow it to be specified separately and maintain backwards compatibility.</p>
 <h2>LEDS</h2>
<p><b>ser2net</b> can flash LEDs during serial activity. To create an LED in version 1, do:</p>
<p>led: &amp;&lt;alias&gt;</p><p>driver: sysfs
<br/>
options:</p><p>&lt;option name&gt;: &lt;option value&gt;
<br/>
&lt;option name&gt;: &lt;option value&gt;</p> <p>In version 2, use:</p>
<p>leds:</p><p>&lt;alias&gt;:</p><p>driver: sysfs
<br/>
options:</p><p>&lt;option name&gt;: &lt;option value&gt;
<br/>
&lt;option name&gt;: &lt;option value&gt;</p>
<p>&lt;alias&gt;:</p><p>driver: sysfs
<br/>
options:</p><p>&lt;option name&gt;: &lt;option value&gt;
<br/>
&lt;option name&gt;: &lt;option value&gt;</p> <p>The only supported driver is sysfs. Supported options are:</p>
<p><i>device: &lt;sysfs device name&gt;</i> <br/> gives the name of the LED in /sys/class/led. These generally have &quot;:&quot; in them, so you will need to put the name in quotes. This is required.</p>
<p><i>duration: &lt;time in ms&gt;</i> <br/> The time in milliseconds to flash the LED. Defaults to 10.</p>
<p><i>state: &lt;number&gt;</i> <br/> The value to set the LED to to enable it. Defaults to 1, but may need to be a different value.</p>
<p><i>mode: transient | solid</i> <br/> Sets the led mode as transient to flash on a bit when triggered or solid for a simple on-off mode. Generally you would use a transient one for I/O activity, <b>led-rx</b> and <b>led-tx,</b> and a solid one for monitoring if a connection is active or not, <b>led-conn.</b></p>
<p>You reference the LED by alias in the connection options section, see that for details. Make sure you have &quot;modprobe ledtrig-transient&quot; done or the triggers will not work, they require the transient trigger.</p>
<p>You also probably need root access to access LED settings.</p>
 <h2>FILENAME, BANNER, AND STRING FORMATTING</h2>
<p>NOTE: yaml has it's own quoting mechanism, see below for more details.</p>
<p>Filenames, banners, open/close strings, closeon strings, and sendon strings may contain normal &quot;C&quot; escape sequences and a large number of other escape sequences, too:</p>

<p>\a - bell
<br/>
\b - backspace
<br/>
\f - form feed
<br/>
\n - newline
<br/>
\r - carriage return
<br/>
\t - tab
<br/>
\v - vertical tab
<br/>
\\ - \
<br/>
\? - ?
<br/>
\' - '
<br/>
\&quot; - &quot;
<br/>
\nnn - octal value for nnn
<br/>
\xXX - hex value for XX
<br/>
\d - The connecting gensio string (serialdev,/dev/ttyS0, etc.)
<br/>
\o - The device as specified on the config line (before DEVICE substitution)
<br/>
\N - The port name
<br/>
\p - The accepter string
<br/>
\B - The serial port parameters (eg 9600N81)
<br/>
\Y -&gt; year
<br/>
\y -&gt; day of the year (days since Jan 1)
<br/>
\M -&gt; month (Jan, Feb, Mar, etc.)
<br/>
\m -&gt; month (as a number)
<br/>
\A -&gt; day of the week (Mon, Tue, etc.)
<br/>
\D -&gt; day of the month
<br/>
\e -&gt; epoc (seconds since Jan 1, 1970)
<br/>
\U -&gt; microseconds in the current second
<br/>
\p -&gt; local port number
<br/>
\I -&gt; remote address of the accepter gensio
<br/>
\H -&gt; hour (24-hour time)
<br/>
\h -&gt; hour (12-hour time)
<br/>
\i -&gt; minute
<br/>
\S -&gt; second
<br/>
\q -&gt; am/pm
<br/>
\P -&gt; AM/PM</p>
<p>In addition, for backwards compatibility because filenames and banners used to have different formatting, \s is the serial port parameters if in a banner and seconds if in a filename. Use of this is discouraged as it may change in the future.</p>
<p>These sequences may be used to make the filename unique per open and identify which port/device the filename was for. Note that in filenames when using \d or \o, everything up to and including last / in the device name is removed, because you can't have a / in a filename. So in a filename /dev/ttyS0 would become just ttyS0.</p>
 <h3>HANDLING QUOTING AND STRING FORMATTING</h3>
<p>yaml will process &quot;\&quot; escape sequences in double quotes, so use of double quotes is note recommended for the above. If you put the values in single quotes, yaml will not process them and instead pass them through where they can be processed by ser2net.</p>
 <h2>SPACES, QUOTING AND PUTTING SPACES IN STRINGS</h2>
<p>YAML and the accepter/connector processing interact when dealing with quoting. By default, YAML ignores the number of spaces between elements separated by spaces. Lines that are indented after an element are considered a continuation of the element, so something like:</p>
<p>connector: serialdev,/dev/ttyUSB0,</p><p>9600n81
<br/>
local nobreak
<br/>
rtscts</p><p>is the same as</p><dl> 
 
<dd>connector: serialdev,/dev/ttyUSB0, 9600n81 local nobreak rtscts</dd>
</dl>
<p>YAML has it's own standard quoting mechanisms, so if you do:</p>
<dl> 
 
<dd>connector: &quot;serialdev,/dev/ttyUSB0,9600n81 local&quot;</dd>
</dl>
<p>the two spaces before &quot;local&quot; will be preserved when passed to the connector processing (though in this case it won't matter because the connector processing will ignore the extra spaces).</p>
<p>If you need a significant space, say in a filename passed to a key, You cannot do:</p>
<dl> 
 
<dd>accepter: ssl(CA=/etc/ser2net/my CA/),tcp,3000</dd>
</dl>
<p>because the accepter processing will split the arguments at the space and won't recognize what &quot;CA/&quot; is. You also cannot do:</p>
<dl> 
 
<dd>accepter: ssl(CA=&quot;/etc/ser2net/my CA/&quot;),tcp,3000</dd>
</dl>
<p>because YAML will remove the quotes, this is functionally equivalent to the previous example. And</p>
<dl> 
 
<dd>accepter: ssl(CA=&quot;/etc/ser2net/my\ CA/&quot;),tcp,3000</dd>
</dl>
<p>also will not work, inside of double quotes YAML will convert &quot;\ &quot; to a space. You have a couple of options. You can do:</p>
<dl> 
 
<dd>accepter: ssl(CA=/etc/ser2net/my\ CA/),tcp,3000</dd>
</dl>
<p>or</p>
<dl> 
 
<dd>accepter: ssl(CA='/etc/ser2net/my\ CA/'),tcp,3000</dd>
</dl>
<p>because outside of quotes YAML will not process the &quot;\ &quot; and it will not process it in single quotes. Or if you have a lot of spaces or colons, too, you can do:</p>
<dl> 
 
<dd>accepter: ssl(CA=&quot;\&quot;/etc/ser2net/my CA/\&quot;&quot;),tcp,3000</dd>
</dl>
<p>because inside the outside quotes YAML will convert the '\&quot;' into a '&quot;' and pass it on to the accepter processing which will interpret the quotes as you would expect.</p>
 <h2>UDP</h2>
<p>UDP handling is a bit different than you might imagine, because it's hard for ser2net to know where to send the data to. To handle this, UDP ports still have the concept of a &quot;connection&quot;. If a UDP port is not connected, then if it receives a packet the remote address for that packet is set to the remote end of the &quot;connection&quot;. It will do all the normal new connection operations. ser2net will accept new connections up to &quot;max-connections&quot; then ignore packets from other addresses until a disconnect occurs.</p>
<p>Unfortunately, there is no easy way to know when to disconnect. You have two basic options:</p>
<ul> <li>Set a timeout, if the remote end isn't heard from before the timeout, then the port is disconnected and something else can connect. This means anything that is using the port must periodically send a packet (empty is fine) to ser2net to keep the connection alive.</li> <li>Use the kickolduser option on the port, any new connection that comes in will replace the previous connection.</li>
</ul>
<p>Note that UDP ports handle multiple connections just like TCP ports, so you can have multiple UDP listeners.</p>
<p>You also have a third option. If you set a remote address (remaddr) with a non-zero port and a connect back port (see discussion on remote addresses above), ser2net will take one of the connections and assign it to that port permanently. This is called a fixed remote address. All the traffic from the device will go to that port. Every fixed remote address on a UDP port has to have a corresponding connection, so if you have 3 fixed remote addresses, you must have at least 3 connections.</p>
 <h2>MULTIPLE CONNECTIONS</h2>
<p>As mentioned earlier, you can set <i>max-connections=&lt;n&gt;</i> on a port to allow more than one connection at a time to the same serial port. These connections will share all the settings. You cannot have two separate TCP ports connect to the same port at the same time.</p>
<p>This has some significant interactions with other features:</p>
<p><i>flow control</i> is not exactly a feature, but more an interaction between the different connections. If a TCP port stops receiving data from ser2net, all TCP ports connected will be flow-controlled. This means a single TCP connection can stop all the others.</p>
<p><i>closeon</i> will close all connections when the closeon sequence is seen.</p>
<p><i>openstr</i> is only sent when the port is unconnected and the first connections is made.</p>
<p><i>closestr</i> is only sent when the last port disconnects and there are no more connections to the port.</p>
<p>Any monitor (&quot;monitor start&quot; from a control connections) will catch input from all network connections.</p>
<p><i>kickolduser</i> will kick off an existing connection if a connection comes in on a port that already has a maximum number of connections. The connection kicked off is arbitrarily chosen and the algorithm is subject to change.</p>
<p><i>tracing</i> will trace data from all network connections.</p>
<p><i>rfc2217</i> (remote telnet serial control) will change the connection settings on the device and will be accepted from any network connection.</p>
<p><i>reconfig on SIGHUP</i> See <a href="/docs/linux/man/8-ser2net/">ser2net</a>(8) &quot;SIGHUP&quot; section for details.</p>
<p><i>ROTATOR</i> will only choose a port if there are no connections at all on the port. Note that the use of a rotator with a port with max-connections &gt; 1 will result in undefined behavior.</p>
<p><i>timeout</i> will be per TCP port and will only disconnect that TCP port on a timeout.</p>
<p><i>telnet_brk_on_sync</i> will send a break for any TCP port that does a sync.</p>
<p><i>showport</i> in the admin interface will show all possible connections, so if you say <i>max-connections=3</i> you will get three entries.</p>
<p><i>showshortport</i> in the admin interface will only show the first live connection, or if no connection is present it will show whatever the first one was the last time a connection was present.</p>
 <h2>AUTHENTICATION AND ENCRYPTION</h2> <h3>TCP WRAPPERS</h3>
<p>ser2net uses the tcp wrappers interface to implement host-based security. See <a href="/docs/linux/man/5-hosts_access/">hosts_access</a>(5) for a description of the file setup. Two daemons are used by ser2net, &quot;ser2net&quot; is for the data ports and &quot;ser2net-control&quot; is for the control ports.</p>
 <h3>ENCRYPTION</h3>
<p>ser2net supports SSL encryption using the ssl gensio. To enable encryption, use an accepter like:</p>
<dl> 
 
<dd>telnet,ssl,tcp,1234</dd>
</dl>
<p>Then you can use gensiot to connect:</p>
<dl> 
 
<dd>gensiot telnet,ssl,&lt;server&gt;,1234</dd>
</dl>
<p>or you can install telnet-ssl and do</p>
<dl> 
 
<dd>telnet -z ssl,secure &lt;server&gt; 1234</dd>
</dl>
<p>The SSL connection is made using the provided keys. In this example ser2net uses the default keys (as set in the default, see those below). You can also set them using (key=&lt;keyfile&gt;,cert=&lt;certfile&gt;) after ssl above, or modify the defaults.</p>
<p>If you do not have genuine certificates from a certificate authority, the connection will fail due to certificate failure. Getting certificates this way is very inconvenient, so there is another way. You can do:</p>
<dl> 
 
<dd>gtlssh-keygen --keydir /etc/ser2net --commonname &quot;`hostname`-ser2net&quot; serverkey ser2net</dd>
</dl>
<p>to generate the default keys in /etc/ser2net (or wherever). The certificate/key will be named /etc/ser2net/ser2net.crt|key.</p>
<p><b>NOTE:</b> If you compile ser2net yourself, by default autoconf sets the system configuration directory (normally /etc) as /usr/etc. This is a major annoyance with autoconf. So if you don't change it, you would need /usr/etc above where it says /etc. However, generally the right way to do this is to add &quot;--sysconfdir=/etc&quot; to the configure command line when you configure ser2net. If a distro has compiled ser2net for you, that should have done that by default, so no worries in that case.</p>
<p>Then copy ser2net.crt over to the user system and provide it to connection commands, like:</p>
<dl> 
 
<dd>gensiot telnet,ssl(CA=ser2net.crt),&lt;server&gt;,1234</dd>
</dl>
<p>or</p>
<dl> 
 
<dd>telnet -z ssl,secure,cacert=ser2net.crt 1234</dd>
</dl>
<p>Then you will have an encrypted connection. Just make sure your certificates are valid.</p>
<p>Note that the &quot;-ser2net&quot; at the end of the key is important because it make the subject name of the certificate more unique. You can really put anything you want for what you provide to keygen, as long as you rename it properly. That will be the subject name of the certificate.</p> <h3>AUTHENTICATION WITH SSL</h3>
<p>ser2net provides a way to authenticate with SSL. It's not the greatest, but it does work. You must enable clientauth on ssl:</p>
<dl> 
 
<dd>telnet,ssl(clientauth),tcp,1234</dd>
</dl>
<p>or set it in the default. Then you must create a certificate with the username as the common name. You can do this with:</p>
<dl> 
 
<dd>gtlssh-keygen --keydir outdir --commonname username keygen keyname</dd>
</dl>
<p>which will generate keyname.crt and keyname.key in outdir. Then put keyname.crt in ser2net's &lt;authdir&gt;/username/allowed_certs. By default &lt;authdir&gt; is /usr/share/ser2net/auth, but you can change that with the authdir default in the ser2net config file or by setting authdir on individual connections (in case you want different ones for different ports). You then must rehash the allowed_certs directory:</p>
<dl> 
 
<dd>gtlssh-keygen rehash &lt;authdir&gt;/username/allowed_certs</dd>
</dl>
<p>Then restart/reload ser2net and use one of these very long lines to telnet into it:</p>
<dl> 
 
<dd>gensiot telnet,ssl(CA=ser2net.crt,cert=username.crt,key=username.key),&lt;server&gt;,1234 <p>telnet -z ssl,secure,cacert=ser2net.crt,cert=username.crt,key=username.key server 1234</p> </dd>
</dl> <h3>AUTHENTICATION WITH CERTAUTH (GTLSSH)</h3>
<p>All of the above is a big pain. Fortunately there is an easier way. gtlssh is a ssh-like program, but runs over TLS and it implements a ssh-like authentication protocol using the certauth gensio.</p>
<p>ser2net supports this authentication system running on top of the ssl and certauth gensios. Those gensios provide the framework for handling authentication, ser2net itself controls it.</p>
<p>This uses the same authdir and allowed keys directory as before, and still requires a server certificate, but the self-signed one generated with gtlssh-keygen works fine without doing anything special. Add certauth to the port line:</p>
<dl> 
 
<dd>telnet,mux,certauth,ssl,tcp,1234</dd>
</dl>
<p>and *make sure* clientauth is disabled for ssl (or ssl will still attempt to authenticate the client). Disabled is the default but in case you changed, the default...</p>
<p>The mux entry is because gtlssh uses the mux gensio to allow multiple channels on the same session. It wasn't there with older (pre 1.2) version of gtlssh, but is required for newer one. gtlssh also has a <b>--nomux</b> option, just in case.</p>
<p>The gtlssh program does its own certificate handling. Look at the gtlssh man page for detail on that. Take the certificate for gtlssh and put it in the authdir/username/allowed_certs directory and reshash it as before. gtlssh will *not* use the common name provided in the certificate, instead it users a username provided by gtlssh. Then connect with gtlssh:</p>
<dl> 
 
<dd>gtlssh --nosctp --telnet username@server 1234</dd>
</dl>
<p>The --nosctp thing keep gtlssh from trying sctp, which will fail because we put tcp in the port line. You could use sctp there and get all its advantages for free! Then --nosctp would no longer be required to avoid the nagging.</p>
<p>The username is optional if it's the same as your current user. If you have not connected to that server/port before, gtlssh will ask you to verify it, much like ssh does. If certificates, IP address, etc. change, gtlssh will tell you about it.</p>
<p>If you do not want to use a certificate (certificates are certainly preferred, but may not always be workable) you can use a password login, too. You must set enable-password in the certauth gensio options for passwords to work. When you connect with gtlssh, if certificate validate fails, you will be prompted for the password. Password authentication can be performed in two different ways. Both are mutually exclusive, depending on whether pamauth is set or not:</p>
<ul> <li>To authenticate using the PAM library set the PAM service name via pamauth option.</li> <li>Put a password in authdir/username/password. If it matches the first line in the password file and pamauth is not set, then authentication will succeed.</li>
</ul> <h3>AUTHENTICATION AND ROTATORS</h3>
<p>Rotators are a special case. BE CAREFUL. A rotator has its own authentication. If you set up authentication on a port that is part of a rotator, that port's authentication is not used. Only the rotator's authentication is used.</p> <h3>ENCRYPTION, AUTHENTICATION, AND DEFAULT CERTIFICATES</h3>
<p><b>ser2net</b> expects default certificates and public keys in /etc/ser2net, and these are set as gensio defaults. This means that any outgoing connection from ser2net, whether in a connector or in a connback, will use these keys. If they aren't there or have expired or something you will get confusing errors about not being able to open the certificates.</p>
<p>To solve this, you can disable the certificates by adding &quot;cert=&quot; to the gensio specification for ssl and certauth on outgoing connections. This will disable the certificates for the specific gensio, and is probably what you want. If you are making connections and authenticating to the remote server, the default certificate and private key are probably not what you want, either.</p> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>If ser2net receives a SIGHUP, it will reread it configuration file and make the appropriate changes. If an inuse port is changed or deleted, the actual change will not occur until the port is disconnected.  </dd>
</dl> <h2>ERRORS</h2>
<p>Almost all error output goes to syslog, not standard output.</p>
 <h2>FILES</h2>
<p>/etc/ser2net/ser2net.yaml, /etc/ser2net/ser2net.key, /etc/ser2net/ser2net.crt, /usr/share/ser2net</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-ser2net/">ser2net</a>(8) <a href="/docs/linux/man/1-telnet/">telnet</a>(1), <a href="/docs/linux/man/5-hosts_access/">hosts_access</a>(5), gensio(5), gtlssh(1), gtlssh-keygen(1)</p>
 <h2>KNOWN PROBLEMS</h2>
<p>If they were known, they would be fixed :).</p>
 <h2>AUTHOR</h2>
<p>Corey Minyard &lt;minyard@acm.org&gt;</p>
