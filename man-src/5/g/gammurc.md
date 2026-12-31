---
title: "gammurc(5)"
name: "gammurc"
section: "5"
letter: "g"
url: "/docs/linux/man/5-gammurc/"
description: "gammurc – gammu(1) configuration file"
---

<p>gammurc – <a href="/docs/linux/man/1-gammu/">gammu</a>(1) configuration file</p> <h2>SYNOPSIS</h2>
<p>On Linux, MacOS X, BSD and other Unix-like systems, the config file is searched in following order:</p><dl> 
<dt>1.</dt> 
<dd><b>$XDG_CONFIG_HOME/gammu/config</b></dd> 
<dt>2.</dt> 
<dd><b>~/.config/gammu/config</b></dd> 
<dt>3.</dt> 
<dd><b>~/.gammurc</b></dd> 
<dt>4.</dt> 
<dd><b>/etc/gammurc</b></dd>
</dl><p>On Microsoft Windows:</p><dl> 
<dt>1.</dt> 
<dd><b>%PROFILE%\Application Data\gammurc</b></dd> 
<dt>2.</dt> 
<dd><b>.\gammurc</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>Gammu requires configuration to be able to properly talk to your phone. Gammu Utility reads configuration from a config file. It's location is determined on runtime, see above for search paths.</p>
<p>You can use gammu-config or gammu-detect to generate configuration file or start from Fully documented example.</p>
<p>For hints about configuring your phone, you can check Gammu Phone Database &lt;&lt;https://wammu.eu/phones/&gt;&gt; to see what user users experienced.</p>
<p>This file use ini file syntax, see INI file format.</p>
<p>Configuration file for gammu can contain several sections - <b>[gammu]</b>, <b>[gammu1]</b>, <b>[gammuN]</b>, ... Each section configures one connection setup and in default mode gammu tries all of them in numerical order. You can also specify which configuration section to use by giving it's number (<b>[gammu]</b> has number 0) as a parameter to Gammu Utility and it will then use only this section.</p> <dl> 
<dt><b>[gammu]</b></dt> 

</dl><p>This section is read by default unless you specify other on command line.</p> <h3>Device connection parameters</h3> <dl> 
<dt><b>Connection</b></dt> 
<dd>Protocol which will be used to talk to your phone. <p>For Nokia cables you want to use one of following:</p> </dd>
</dl> <dl> 
<dt><b><b>fbus</b></b></dt> 
<dd>serial FBUS connection</dd> 
<dt><b><b>dlr3</b></b></dt> 
<dd>DLR-3 and compatible cables</dd> 
<dt><b><b>dku2</b></b></dt> 
<dd>DKU-2 and compatible cables</dd> 
<dt><b><b>dku5</b></b></dt> 
<dd>DKU-5 and compatible cables</dd> 
<dt><b><b>mbus</b></b></dt> 
<dd>serial MBUS connection</dd>
</dl>
<p>If you use some non original cable, you might need to append <b>-nodtr</b> (eg. for ARK3116 based cables) or <b>-nopower</b>, but Gammu should be able to detect this automatically.</p>
<p>For non-Nokia phones connected using cable you generally want:</p> <dl> 
<dt><b><b>at</b></b></dt> 
<dd>generic AT commands based connection</dd>
</dl>
<p>You can optionally specify speed of the connection, eg. <b>at19200</b>, but it is not needed for modern USB cables.</p>
<p>For IrDA connections use one of following:</p> <dl> 
<dt><b><b>irdaphonet</b></b></dt> 
<dd>Phonet connection for Nokia phones.</dd> 
<dt><b><b>irdaat</b></b></dt> 
<dd>AT commands connection for most of phones (this is not supported on Linux).</dd> 
<dt><b><b>irdaobex</b></b></dt> 
<dd>OBEX (IrMC or file transfer) connection for most of phones.</dd> 
<dt><b><b>irdagnapbus</b></b></dt> 
<dd>GNapplet based connection for Symbian phones, see Gnapplet Protocol.</dd>
</dl>
<p>For Bluetooth connection use one of following:</p> <dl> 
<dt><b><b>bluephonet</b></b></dt> 
<dd>Phonet connection for Nokia phones.</dd> 
<dt><b><b>bluefbus</b></b></dt> 
<dd>FBUS connection for Nokia phones.</dd> 
<dt><b><b>blueat</b></b></dt> 
<dd>AT commands connection for most of phones.</dd> 
<dt><b><b>blueobex</b></b></dt> 
<dd>OBEX (IrMC or file transfer) connection for most of phones.</dd> 
<dt><b><b>bluerfgnapbus</b></b></dt> 
<dd>GNapplet based connection for Symbian phones, see Gnapplet Protocol.</dd> 
<dt><b><b>blues60</b></b></dt> 
<dd>Connection to Series60 applet in S60 phones, see Series60 Remote Protocol. <p>Added in version 1.29.90.</p>  </dd>
</dl>
<p>Added in version 1.36.7: Gammu now supports connecting using proxy command.</p>

<p>You can also proxy the connection using shell command, for example to different host. This can be done using proxy connections:</p> <dl> 
<dt><b><b>proxyphonet</b></b></dt> 
<dd>Phonet connection for Nokia phones.</dd> 
<dt><b><b>proxyfbus</b></b></dt> 
<dd>FBUS connection for Nokia phones.</dd> 
<dt><b><b>proxyat</b></b></dt> 
<dd>AT commands connection for most of phones.</dd> 
<dt><b><b>proxyobex</b></b></dt> 
<dd>OBEX (IrMC or file transfer) connection for most of phones.</dd> 
<dt><b><b>proxygnapbus</b></b></dt> 
<dd>GNapplet based connection for Symbian phones, see Gnapplet Protocol.</dd> 
<dt><b><b>proxys60</b></b></dt> 
<dd>Connection to Series60 applet in S60 phones, see Series60 Remote Protocol.</dd>
</dl>
<p><b>See also:</b></p> <p>Configuring Gammu FAQ</p><dl> 
<dt><b>Device</b></dt> 
<dd>Added in version 1.27.95.  <p>Device node or address of phone. It depends on used connection.</p> <p>For <b>cables</b> or emulated serial ports, you enter device name (for example <b>/dev/ttyS0</b>, <b>/dev/ttyACM0</b>, <b>/dev/ircomm0</b>, <b>/dev/rfcomm0</b> on Linux, <b>/dev/cuad0</b> on FreeBSD or <b>COM1:</b> on Windows). The special exception are DKU-2 and DKU-5 cables on Windows, where the device is automatically detected from driver information and this parameters is ignored.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Some USB modems expose several interfaces, in such cases Gammu works best with &quot;User&quot; one, you can find more information on &lt;&lt;http://www.dd-wrt.com/wiki/index.php/Mobile_Broadband&gt;&gt;.</p><p>For <b>USB</b> connections (currently only fbususb and dku2 on Linux), you can specify to which USB device Gammu should connect. You can either provide vendor/product IDs or device address on USB:</p> 
<pre>Device = 0x1234:0x5678  # Match device by vendor and product id
Device = 0x1234:-1      # Match device by vendor id
Device = 1.10           # Match device by usb bus and device address
Device = 10             # Match device by usb device address
Device = serial:123456  # Match device by serial string
</pre>
<p><b>Note:</b></p> <p>On Linux systems, you might lack permissions for some device nodes. You might need to be member of some group (eg. <b>plugdev</b> or <b>dialout</b>) or or add special udev rules to enable you access these devices as non-root.</p><p>For Nokia phones you can put following file (also available in sources as <b>contrib/udev/69-gammu-acl.rules</b>) as <b>/etc/udev/rules.d/69-gammu-acl.rules</b>:</p> 
<pre>#
# udev rule to give users access to USB device to be used by Gammu
#
ACTION!=&quot;add|change&quot;, GOTO=&quot;gammu_acl_rules_end&quot;
KERNEL!=&quot;ttyACM[0-9]*&quot;, GOTO=&quot;gammu_acl_rules_end&quot;
SUBSYSTEM!=&quot;tty&quot;, GOTO=&quot;gammu_acl_rules_end&quot;
# Nokia devices
ATTRS{manufacturer}==&quot;Nokia&quot;, TAG+=&quot;uaccess&quot;
# Example for Sony Ericsson J108i Cedar
# ATTRS{idVendor}==&quot;0fce&quot;, ATTRS{idProduct}==&quot;d14e&quot;, TAG+=&quot;uaccess&quot;
LABEL=&quot;gammu_acl_rules_end&quot;
</pre>
<p>In case your USB device appears as the serial port in the system (eg. <b>/dev/ttyACM0</b> on Linux or <b>COM5:</b> on Windows), just use same setup as with serial port.</p>
<p>For <b>Bluetooth</b> connection you have to enter Bluetooth address of your phone (you can list Bluetooth devices in range on Linux using <b>hcitool scan</b> command). Optionally you can also force Gammu to use specified channel by including channel number after slash.</p>
<p>Before using Gammu, your device should be paired with computer or you should have set up automatic pairing.</p>
<p>For <b>Proxy</b> connections, you need to specify command which should be executed. It is supposed to pass bidirectional communication from Gammu to the device. This can happen for example over network.</p>
<p>For <b>IrDA</b> connections, this parameters is not used at all.</p>
<p>If IrDA does not work on Linux, you might need to bring up the interface and enable discovery (you need to run these commands as root):</p> 
<pre>ip l s dev irda0 up          # Enables irda0 device
sysctl net.irda.discovery=1  # Enables device discovery on IrDA
</pre>
<p><b>Note:</b></p> <p>Native IrDA is not supported on Linux, you need to setup virtual serial port for it (eg. <b>/dev/ircomm0</b>) and use it same way as cable. This can be usually achieved by loading modules <b>ircomm-tty</b> and <b>irtty-sir</b>:</p> 
<pre>modprobe ircomm-tty
modprobe irtty-sir
</pre>
<p><b>See also:</b></p> <p>Configuring Gammu FAQ</p><dl> 
<dt><b>Port</b></dt> 
<dd>Deprecated since version 1.27.95: Please use <b>Device</b> instead.  <p>Alias for <b>Device</b>, kept for backward compatibility.</p> </dd>
</dl><dl> 
<dt><b>Model</b></dt> 
<dd>Do not use this parameter unless really needed! The only use case for this is when Gammu does not know your phone and misdetects it's features. <p>The only special case for using model is to force special type of OBEX connection instead of letting Gammu try the best suited for selected operation:</p> </dd>
</dl> <dl> 
<dt><b><b>obexfs</b></b></dt> 
<dd>force using of file browsing service (file system support)</dd> 
<dt><b><b>obexirmc</b></b></dt> 
<dd>force using of IrMC service (contacts, calendar and notes support)</dd> 
<dt><b><b>obexnone</b></b></dt> 
<dd>none service chosen, this has only limited use for sending file (<b>gammu sendfile</b> command)</dd> 
<dt><b><b>mobex</b></b></dt> 
<dd>m-obex service for Samsung phones</dd>
</dl>
<dl> 
<dt><b>Use_Locking</b></dt> 
<dd>On Posix systems, you might want to lock serial device when it is being used using UUCP-style lock files. Enabling this option (setting to yes) will make Gammu honor these locks and create it on startup. On most distributions you need additional privileges to use locking (eg. you need to be member of uucp group). <p>This option has no meaning on Windows.</p> </dd>
</dl><h3>Connection options</h3> <dl> 
<dt><b>SynchronizeTime</b></dt> 
<dd>If you want to set time from computer to phone during starting connection.</dd>
</dl><dl> 
<dt><b>StartInfo</b></dt> 
<dd>This option allows one to set, that you want (setting <b>yes</b>) to see message on the phone screen or phone should enable light for a moment during starting connection. Phone will not beep during starting connection with this option. This works only with some Nokia phones.</dd>
</dl><h3>Debugging options</h3> <dl> 
<dt><b>LogFile</b></dt> 
<dd>Path to file where information about communication will be stored. <p><b>Note:</b></p> </dd>
</dl> <p>For most debug levels (excluding <b>errors</b>) the log file is overwritten on each execution.</p><dl> 
<dt><b>LogFormat</b></dt> 
<dd>Determines what all will be logged to <b>LogFile</b>. Possible values are:</dd>
</dl> <dl> 
<dt><b><b>nothing</b></b></dt> 
<dd>no debug level</dd> 
<dt><b><b>text</b></b></dt> 
<dd>transmission dump in text format</dd> 
<dt><b><b>textall</b></b></dt> 
<dd>all possible info in text format</dd> 
<dt><b><b>textalldate</b></b></dt> 
<dd>all possible info in text format, with time stamp</dd> 
<dt><b><b>errors</b></b></dt> 
<dd>errors in text format</dd> 
<dt><b><b>errorsdate</b></b></dt> 
<dd>errors in text format, with time stamp</dd> 
<dt><b><b>binary</b></b></dt> 
<dd>transmission dump in binary format</dd>
</dl>
<p>For debugging use either <b>textalldate</b> or <b>textall</b>, it contains all needed information to diagnose problems.</p><dl> 
<dt><b>Features</b></dt> 
<dd>Custom features for phone. This can be used as override when values coded in <b>common/gsmphones.c</b> are bad or missing. Consult <b>include/gammu-info.h</b> for possible values (all <b>GSM_Feature</b> values without leading <b>F_</b> prefix). Please report correct values to Gammu authors.</dd>
</dl><h3>Locales and character set options</h3> <dl> 
<dt><b>GammuCoding</b></dt> 
<dd>Forces using specified codepage (for example <b>1250</b> will force CP-1250 or <b>utf8</b> for UTF-8). This should not be needed, Gammu detects it according to your locales.</dd>
</dl><dl> 
<dt><b>GammuLoc</b></dt> 
<dd>Path to directory with localisation files (the directory should contain <b>LANG/LC_MESSAGES/gammu.mo</b>). If gammu is properly installed it should find these files automatically.</dd>
</dl><h3>Advanced options</h3>
<p>Advanced options are used to alter default logic, when using these options the user is responsible for ensuring any settings are correct for the target device and that they produce the desired behaviour.</p> <dl> 
<dt><b>atgen_setCNMI</b></dt> 
<dd>For configurations using the generic AT command protocol it is possible to override the default indicators used when a new SMS message is received. <p>The value for the setting is a comma delimited list of single digits corresponding to the values for the <b>AT+CNMI</b> modem command. If a digit is not provided, or if the provided digit is outside of the acceptable range for the device the default value is used.</p> <p>For example setting <b>atgen_setcnmi = ,,2</b> would set the third parameter of the CNMI command to the value 2, leaving the rest of the parameters at default, and <b>atgen_setcnmi = 1,,,1</b> would set the first and fourth parameters respectively.</p> </dd>
</dl><h3>Other options</h3> <dl> 
<dt><b>DataPath</b></dt> 
<dd>Additional path where to search for data files. The default path is configured on build time (and defaults to <b>/usr/share/data/gammu</b> on Unix systems). Currently it is used only for searching files to upload to phone using <b>gammu install</b>.</dd>
</dl><h2>EXAMPLES</h2>
<p>There is more complete example available in Gammu documentation, see Gammu Utility.</p> <h3>Connection examples</h3>
<p>Gammu configuration for Nokia phone using DLR-3 cable:</p> 
<pre>[gammu]
device = /dev/ttyACM0
connection = dlr3
</pre>
<p>Gammu configuration for Sony-Ericsson phone (or any other AT compatible phone) connected using USB cable:</p> 
<pre>[gammu]
device = /dev/ttyACM0
connection = at
</pre>
<p>Gammu configuration for Sony-Ericsson (or any other AT compatible phone) connected using bluetooth:</p> 
<pre>[gammu]
device = B0:0B:00:00:FA:CE
connection = blueat
</pre>
<p>Gammu configuration for phone which needs to manually adjust Bluetooth channel to use channel 42:</p> 
<pre>[gammu]
device = B0:0B:00:00:FA:CE/42
connection = blueat
</pre>
<h3>Working with multiple phones</h3>
<p>Gammu can be configured for multiple phones (however only one connection is used at one time, you can choose which one to use with <b>gammu -s</b> parameter). Configuration for phones on three serial ports would look like following:</p> 
<pre>[gammu]
device = /dev/ttyS0
connection = at
[gammmu1]
device = /dev/ttyS1
connection = at
[gammmu2]
device = /dev/ttyS2
connection = at
</pre>
<h3>Connecting to remote phone</h3>
<p>Added in version 1.36.7.</p>

<p>You can connect using Gammu to phone running on different host. This can be achieved using proxy connection, which executes command to forward bi-directional communication with the phone.</p> 
<pre>[gammu]
device = ssh root@my.router /usr/local/bin/myscript /dev/ttyUSB0
connection = proxyat
</pre>
<p>You can find sample script which can be used on the remote side in <b>contrib/proxy/gammu-backend</b>.</p> <h3>Fully documented example</h3>
<p>You can find this sample file as <b>docs/config/gammurc</b> in Gammu sources.</p> 
<pre>; This is a sample ~/.gammurc file.
; In Unix/Linux  copy it into your home directory and name it .gammurc
;                or into /etc and name it gammurc
; In Win32       copy it into directory with Gammu.exe and name gammurc
; More about parameters later
; Anything behind ; or # is comment.
; -----------------------------------------------------------------------------
[gammu]
device = com8:
connection = irdaphonet
; Do not use model configuration unless you really need it
;model = 6110
;synchronizetime = yes
;logfile = gammulog
;logformat = textall
;use_locking = yes
;gammuloc = locfile
;startinfo = yes
;gammucoding = utf8
;usephonedb = yes
[gammu1]
device = com8:
;model = 6110
connection = fbusblue
;synchronizetime = yes
;logfile = gammulog
;logformat = textall
;use_locking = yes
;gammuloc = locfile
;startinfo = yes
;gammucoding = utf8
; Step 1. Please find required Connection parameter and look into assigned
; with it device type. With some Connection you must set concrete model
; ================================================================ cables =====
; New Nokia protocol for FBUS/DAU9P
;    Connection &quot;fbus&quot;, device type serial
; New Nokia protocol for DLR3/DLR3P
;    Connection &quot;fbusdlr3&quot;/&quot;dlr3&quot;, device type serial
; New Nokia protocol for DKU2 (and phone with USB converter on phone mainboard
;                              like 6230)
;    Connection &quot;dku2phonet&quot;/&quot;dku2&quot;, device type dku2 on Windows
;    Connection &quot;fbususb&quot; on Linux
; New Nokia protocol for DKU5 (and phone without USB converter on phone
;                              mainboard like 5100)
;    Connection &quot;dku5fbus&quot;/&quot;dku5&quot;, device type dku5
; New Nokia protocol for PL2303 USB cable (and phone without USB converter
;                                          on phone mainboard like 5100)
;    Connection &quot;fbuspl2303&quot;, device type usb
; Old Nokia protocol for MBUS/DAU9P
;    Connection &quot;mbus&quot;, device type serial
; Variants:
; You can modify a bit behaviour of connection using additional flags
; specified just after connection name like connection-variant.
; If you're using ARK3116 cable (or any other which does not like dtr
; handling), you might need -nodtr variant of connection, eg. dlr3-nodtr.
; If cable you use is not powered over DTR/RTS, try using -nopower variant of
; connection, eg. fbus-nopower.
; -----------------------------------------------------------------------------
; AT commands for DLR3, DKU5 or other AT compatible cable (8 bits, None
; parity, no flow control, 1 stop bit). Used with Nokia, Alcatel, Siemens, etc.
;    Connection &quot;at19200&quot;/&quot;at115200&quot;/.., device type serial
; AT commands for DKU2 cable
;    Connection &quot;dku2at&quot;, device type dku2
; ============================================================== infrared =====
; Nokia protocol for infrared with Nokia 6110/6130/6150
;    Connection &quot;fbusirda&quot;/&quot;infrared&quot;, device type serial
; Nokia protocol for infrared with other Nokia models
;    Connection &quot;irdaphonet&quot;/&quot;irda&quot;, device type irda
; -----------------------------------------------------------------------------
; AT commands for infrared. Used with Nokia, Alcatel, Siemens, etc.
;    Connection &quot;irdaat&quot;, device type irda
; -----------------------------------------------------------------------------
; OBEX for infrared
;    Connection &quot;irdaobex&quot;, device type irda.
; ============================================================= Bluetooth =====
; Nokia protocol with serial device set in BT stack (WidComm, other) from
; adequate service and Nokia 6210
;    Connection &quot;fbusblue&quot;, device type serial
; Nokia protocol with serial device set in BT stack (WidComm, other) from
; adequate service and other Nokia models
;    Connection &quot;phonetblue&quot;, device type serial
; -----------------------------------------------------------------------------
; Nokia protocol for Bluetooth stack with Nokia 6210
;    Connection &quot;bluerffbus&quot;, device type BT
; Nokia protocol for Bluetooth stack with DCT4 Nokia models, which don't inform
; about services correctly (6310, 6310i with firmware lower than 5.50, 8910,..)
;    Connection &quot;bluerfphonet&quot;, device type BT
; Nokia protocol for Bluetooth stack with other DCT4 Nokia models
;    Connection &quot;bluephonet&quot;, device type BT
; -----------------------------------------------------------------------------
; AT commands for Bluetooth stack and 6210 / DCT4 Nokia models, which don't
; inform about BT services correctly (6310, 6310i with firmware lower
; than 5.50, 8910,..)
;    Connection &quot;bluerfat&quot;, device type BT
; AT commands for Bluetooth stack with other phones (Siemens, other Nokia,etc.)
;    Connection &quot;blueat&quot;, device type BT
; -----------------------------------------------------------------------------
; OBEX for Bluetooth stack with DCT4 Nokia models, which don't inform about
; BT services correctly (6310, 6310i with firmware lower than 5.50, 8910,...)
;    Connection &quot;bluerfobex&quot;, device type BT
; OBEX for Bluetooth stack with other phones (Siemens, other Nokia, etc.)
;    Connection &quot;blueobex&quot;, device type BT.
; -----------------------------------------------------------------------------
;    Connection &quot;bluerfgnapbus&quot;, device type BT, model &quot;gnap&quot;
;    Connection &quot;irdagnapbus&quot;, device type irda, model &quot;gnap&quot;
; Step2. According to device type from Step1 and used OS set Port parameter
; -----------------------------------------------------------------------------
; Port type | &quot;Port&quot; parameter in Windows/DOS | &quot;Port&quot; parameter in Linux/Unix
; ----------|---------------------------------|--------------------------------
; serial    | &quot;com*:&quot;                         | &quot;/dev/ttyS*&quot;
;           | (example &quot;com1:&quot;)               | (example &quot;/dev/ttyS1&quot;)
;           |                                 | or &quot;/dev/tts/**&quot; (with DevFS)
;           |                                 | virtual serial ports like
;           |                                 | &quot;/dev/ircomm*&quot; or &quot;/dev/rfcomm*&quot;
; ----------|---------------------------------|--------------------------------
; irda      | ignored (can be empty)          | ignored (can be empty)
; ----------|---------------------------------|--------------------------------
; BT        | Bluetooth device address (example &quot;00:11:22:33:44:55&quot;).
;           | Optionally you can also include channel after slash
;           | (example &quot;00:11:22:33:44:55/12&quot;). Can be also empty.
; ----------|---------------------------------|--------------------------------
; dku2      | ignored (can be empty)          | /dev/ttyUSB* or /dev/ttyACM*
; ----------|---------------------------------|--------------------------------
; dku5      | ignored (can be empty)          | connection with it not possible
; ----------|---------------------------------|--------------------------------
; usb       | connection with it not possible | &quot;/dev/ttyUSB*&quot;
; Step3. Set other config parameters
; -----------------------------------------------------------------------------
; Parameter name  | Description
; ----------------|------------------------------------------------------------
; Model           | Should not be used unless you have a good reason to do so.
;                 | If Gammu doesn't recognize your phone model, put it here.
;                 | Example values: &quot;6110&quot;, &quot;6150&quot;, &quot;6210&quot;, &quot;8210&quot;
; SynchronizeTime | if you want to set time from computer to phone during
;                 | starting connection. Do not rather use this option when
;                 | when to reset phone during connection (in some phones need
;                 | to set time again after restart)
; GammuLoc        | name of localisation file
; StartInfo       | this option allows one to set, that you want (setting &quot;yes&quot;)
;                 | to see message on the phone screen or phone should enable
;                 | light for a moment during starting connection. Phone
;                 | WON'T beep during starting connection with this option.
; GammuCoding     | forces using specified codepage (in win32 - for example
;                 | &quot;1250&quot; will force CP1250) or UTF8 (in Linux - &quot;utf8&quot;)
; ----------------|------------------------------------------------------------
; Logfile         | Use, when want to have logfile from communication.
; Logformat       | What debug info and format should be used:
;                 |   &quot;nothing&quot; - no debug level (default)
;                 |   &quot;text&quot;    - transmission dump in text format
;                 |   &quot;textall&quot; - all possible info in text format
;                 |   &quot;errors&quot;  - errors in text format
;                 |   &quot;binary&quot;  - transmission dump in binary format
; ----------------|------------------------------------------------------------
; Features        | Custom features for phone. This can be used as override
;                 | when values coded in common/gsmphones.c are bad or
;                 | missing. Consult include/gammu-info.h for possible values
;                 | (all Feature values without leading F_ prefix).
;                 | Please report correct values to Gammu authors.
; ----------------|------------------------------------------------------------
; Use_Locking     | under Unix/Linux use &quot;yes&quot;, if want to lock used device
;                 | to prevent using it by other applications. In win32 ignored
; vim: et ts=4 sw=4 sts=4 tw=78 spell spelllang=en_us
</pre>
<h2>Author</h2>
<p>Michal Čihař &lt;michal@cihar.com&gt;</p> <h2>Copyright</h2>
<p>2009-2015, Michal Čihař &lt;michal@cihar.com&gt;</p>
