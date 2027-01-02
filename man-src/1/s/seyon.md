---
title: "seyon(1)"
name: "seyon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seyon/"
description: "Seyon – X11 Telecommunications Package."
---

<p>Seyon – X11 Telecommunications Package.</p>
 <h2>SYNOPSIS</h2>
<pre><code>seyon [-option ...] [-toolkit_option ...] [-- -emulator_option ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>Seyon</i> is a complete full-featured telecommunications package for the <i>X Window System</i>. Some of its features are:</p>

<dl> 
 
<dd>* Dialing directory that supports an unlimited number of entries. The directory is fully mouse-driven and features call progress monitoring, dial timeout, automatic redial, multi-number dialing, and circular redial queue. Each item in the dialing directory can be configured with its own baud rate, bit mask, and script file. The dialing directory uses a plain-text phone book that can be edited from withen Seyon. Seyon also supports manual dialing.</dd> 
 
<dd>* Terminal emulation window supporting DEC VT02, Tektronix 4014, and ANSI. Seyon delegates its terminal emulation to xterm, so all the familiar xterm functions such as the scroll-back buffer, cut-and-paste utility, and visual bell are availabe through Seyon's terminal emulation window. Using xterm also means that Seyon has a more complete emulation of VT102 than other any Unix or DOS telecommunications program. Other terminal emulation programs can also be used with Seyon to suit the user's need; for example, color xterm can be used to provide emulation for color ANSI (popular on many BBS systems), and xvt can be used if memory is a bit tight.</dd> 
 
<dd>* Script language to automate tedious tasks such as logging into remote hosts. Seyon's script interpreter uses plain-text files and has a syntax similar to that of sh, with a few extra addtions. It supports many familiar statements such as conditional branching by <i>if</i>-<i>else</i> and looping by <i>goto</i>. Scripts may be assigned to items in the dialing directory for automatic execution after a connection is made.</dd> 
 
<dd>* Unlimited number of slots for external file transfer protocols. Protocols are activated from a mouse-driven transfer console that uses a plain-text file, editable from withen Seyon, for protocol configuration. Seyon prompts the user for filenames only if the chosen protocol requires filenames or if the transfer operation is an upload, for which Seyon also accepts wildcards. Multiple download directories can be specified for the different transfer slots.</dd> 
 
<dd>* Support for Zmodem auto-download. Seyon detects incoming Zmodem signature and automatically activates a user-specified zmodem protocol to receive incoming files. Zmodem transfers can thus be completely automatic and require no user intervention.</dd> 
 
<dd>* Translation modes. Seyon can perfrom useful trasnlations on the user's input. From example, Seyon can translate backspace to delete (useful on may Unix systems), newline to carriage return (useful on many BBS hosts), and my favorite, meta key tranlation: to send keys pressed while the meta (ALT) key is held down as an escape (ESC) followed by the key press. The latter mode simulates the meta key on hosts that do not support 8-bit-clean connections and makes possible the use of the meta key in programs like Emacs on such hosts.</dd> 
 
<dd>* Other features: interactive setting of program parameters, on-line help, software (XONN/XOFF) and hardware (RTS/CTS) flow control, session capture to a file, and temporary running of a local shell in the terminal emulation window.  </dd>
</dl>
<p>Seyon is intended to be both simple and extensively configurable. Almost every aspect of Seyon can be configured via the resources to suit the user's taste.</p>
 <h2>OPTIONS</h2>
<p>Besides the toolkit options, Seyon recognizes the following command-line switches:</p>

<dl> 
<dt><b>-modems</b><i> &lt;device-list&gt;</i></dt> 
<dd>Overrides the resource <i>modems</i>. Refer to the description of that resource below. Unlike the resource, however, the list here has to be quoted if it consists of more than one entry.</dd> 
<dt><b>-emulator</b><i> &lt;terminal-emulation-program&gt;</i></dt> 
<dd>Instructs Seyon to use the specified program as the terminal emulator. If Seyon fails to execute that program, it will fall back to xterm. If this option is not given, Seyon will try to use seyon-emu, which should be a link to your favorite terminal emulation program. Seyon will fall back to xterm in this case as well if it fails to execute seyon-emu.</dd> 
<dt><b>--</b></dt> 
<dd>This switch instructs Seyon to pass the rest of the command-line to the terminal emulation program. All options following this switch will be passed blindly to the emulator. This switch cannot be combined with -noemulator.</dd> 
<dt><b>-nodefargs</b></dt> 
<dd>Seyon usually invokes the terminal emulation program with some options to set the application name and window and icon titles (those are -name Seyon -T &quot;Seyon Terminal Emulator&quot; -n Terminal). If this switch is given, Seyon will not pass those options to the emulator. This is to accommodate terminal emulation programs that use a different command-line syntax than xterm -- like xvt, cmdtool, shelltool, ..etc. You can use the '--' switch to pass your own options to the emulator.</dd> 
<dt><b>-noemulator</b></dt> 
<dd>This option is valid only if Seyon is invoked from withen a terminal emulation program in the foreground of an interactive shell session. If given, Seyon will not launch a new terminal emulator, but will use the existing one instead. You cannot use the '--' switch if this option is given.</dd> 
<dt><b>-script</b><i> &lt;script-file&gt;</i></dt> 
<dd>Causes Seyon to automatically executes the specified script after the startup script is run. The specified script file will be looked for according to the rule mentioned under the description of the resource <i>scriptDirectory</i> below.</dd> 
<dt><b>-entries</b><i> &lt;entries-list&gt;</i></dt> 
<dd>Overrides the resource <i>defaultPhoneEntries</i>. Refer to the description of that resource below. Unlike the resource, however, the list here has to be quoted if it consists of more than one entry.</dd> 
<dt><b>-dial</b>, <b>-nodial</b></dt> 
<dd>Overrides the resource <i>dialAutoStart</i> and sets it to 'on' and If both <i>-dial</i> and <i>-nodial</i> are specified on the command-line, the override value will be set according to the last of the two on the command-line.  </dd>
</dl> <h2>RESOURCES</h2>
<p>Besides the toolkit resources, Seyon defines the following proprietry resources:</p>

<dl> 
<dt><b>autoZmodem</b><i> (boolean)</i></dt> 
<dd>Specifies whether Seyon is to look for Zmodem auto-download signature. If enabled, Seyon will detect incoming Zmodem signature and execute the action given by the resource autoZmodemAction (typically to start a local rz). Otherwise, Zmodem signature will be ignored. <i>Default value: on</i></dd> 
<dt><b>autoZmodemAction</b><i> (string)</i></dt> 
<dd>Specifies a simple or compound action that will be executed when Zmodem auto-download signature is detected. This action will be executed only if the resource autoZmodem is enabled (see above). Refer to the section entitled <i>SeQuickKeys</i> for a description of available actions. <i>Default value: ShellCommand($rz);</i></dd> 
<dt><b>backspaceTranslation</b><i> (boolean)</i></dt> 
<dd>Whether to translate user's backspace to delete. When the remote host is a Unix system, it's better to set this to <i>on</i>, since many Unix systems are not happy with backspace. <i>Default value: off</i></dd> 
<dt><b>captureFile</b><i> (string)</i></dt> 
<dd>The name of capture file. Seyon will write session captures to this file when capture is enabled. This file will be placed in Seyon's default directory. The capture file will not be overwritten by successive capture sessions. Seyon will merely apped new capture to its end. <i>Default value: capture</i></dd> 
<dt><b>connectString</b><i> (string)</i></dt> 
<dd>The modem connect string. This the string response the modem gives when a connection is made after dialing. <i>Default value: CONNECT</i></dd> 
<dt><b>defaultBits</b><i> (int)</i></dt> 
<dd>The default number of bits (character size). Seyon will set the number of bits to this value on startup and will use it for items in the dialing directory for which no such parameter is given. Valid values are 5, 6, 7, and 8. <i>Default value: 8</i></dd> 
<dt><b>defaultBPS</b><i> (string)</i></dt> 
<dd>The default baud rate. Seyon will set the baud rate to this value on startup and will use it for items in the dialing directory for which no baud rate is given. <i>Default value: 9600</i></dd> 
<dt><b>defaultDirectory</b><i> (string)</i></dt> 
<dd>Seyon's default directory. When looking for its files, Seyon will first try this default directory, then the current directory. Seyon will also put the capture file in this directory. <i>Default value: ~/.seyon</i></dd> 
<dt><b>defaultParity</b><i> (int)</i></dt> 
<dd>The default parity. Seyon will set the parity to this value on startup and will use it for items in the dialing directory for which no such parameter is given. Valid values are 0 (no parity), 1 (odd parity), and 2 (even parity). <i>Default value: 0</i></dd> 
<dt><b>defaultPhoneEntries</b><i> (int array)</i></dt> 
<dd>This resource specifies a list of numbers corresponding to the order the entries in the dialing directory appear at. Seyon will highlight (select) those entries on startup and whenever you click ``Default'' from the dialing directory. This is useful if there is a set of entries that you most frequesntly dial that want to be highlghted automatically instead of doing that every time by hand. You can override this resource by the <i>-entries</i> command-line switch. Unlike the command-line switch, however, the list here should not be quoted. Phonebook entries numbering starts at one. <i>No default value.</i></dd> 
<dt><b>defaultStopBits</b><i> (int)</i></dt> 
<dd>The default number of stop bits. Seyon will set the number of stop bits to this value on startup and will use it for items in the dialing directory for which no such parameter is given. Valid values are 1 and 2. <i>Default value: 1</i></dd> 
<dt><b>dialAutoStart</b><i> (boolean)</i></dt> 
<dd>This resource specifies that Seyon should start dialing the entries specified by the resource <i>defaultPhoneEntries</i> (or its override command-line switch) on startup. Seyon will commence dialing those entries after executing the startup script and any script specified at the command line. A more convenient way of automatic dialing on startup is to use the override command-line switch <i>-dial</i>, which overrides this resource and enables. If the resource is enabled, it can be disabled at the command line by the override switch <i>-nodial</i>. Refer to the description of these switches above. <i>Default value: off</i></dd> 
<dt><b>dialCancelString</b><i> (string)</i></dt> 
<dd>The string Seyon sends to the modem to cancel dialing while in progress. <i>Default value: ^M</i></dd> 
<dt><b>dialDelay</b><i> (int)</i></dt> 
<dd>How long in seconds Seyon should wait after no connection is made withen <i>dialTimeOut</i> before ciculating to the next number. <i>Default value: 10</i></dd> 
<dt><b>dialDirFormat</b><i> (string)</i></dt> 
<dd>This is a format string that specifies the layout of the dialing direcotry. The default is '%-15s %-15s %6s %1c%1c%1c %1c%1c %s' (no quotes). Briefly: the fields represent the host name, number, the baud rate, bits, parity, stop bits, whether there is a custom prefix, suffix, and the script name. You can understand more what each field refers to by comparing with dialing directory, fields that use the current setting (via the keyword CURRENT) are designated by a question mark. Notice that you cannot change the order the items in the dialing directory appear at, only the format. For example, if the numbers you call are all 7-digits, your host names are short, you never use baud rates above 9600, and you like dashes between the baud rate, bits, parity, and stop bits fields, then you may prefer to use the format string '%-10s %-8s %5s-%1c-%1c-%1c %1c%1c %s', which would be narrower than the default format. <i>Default value: %-15s %-15s %6s %1c%1c%1c %1c%1c %s</i></dd> 
<dt><b>dialPrefix</b><i> (string)</i></dt> 
<dd>The string Seyon sends to the modem before the phone number. To use pulse dialing, set this resource to .IR ATDP . <i>Default value: ATDT</i></dd> 
<dt><b>dialRepeat</b><i> (int)</i></dt> 
<dd>How many times Seyon should try dialing a number. Seyon will give up on dialing a number if no connection is made after this many tries. <i>Default value: 5</i></dd> 
<dt><b>dialSuffix</b><i> (string)</i></dt> 
<dd>The string Seyon sends to the modem after the phone number. This string has to contain a carraige return or the number will never get sent to the mode. <i>Default value: ^M</i></dd> 
<dt><b>dialTimeOut</b><i> (int)</i></dt> 
<dd>How long in seconds Seyon should wait for a connection to made after dialing is complete. Seyon will cancel the dialing if no connection is made withen this period. <i>Default value: 45</i></dd> 
<dt><b>exitConfirm</b><i> (boolean)</i></dt> 
<dd>Whether Seyon should prompt for hanguping up before exiting. If off-line and the resource ignoreModemDCD is set to 'off', Seyon will not prompt for hanging up upon exiting even if this resource is set to <i>Default value: on</i></dd> 
<dt><b>funMessages</b><i> (string array)</i></dt> 
<dd>The fun messages to be displayed when Seyon has no other important information to show. This should be a list of double-quoted [funny] sentences. <i>Default value: varies, version-dependent</i></dd> 
<dt><b>funMessagesInterval</b><i> (int)</i></dt> 
<dd>The temporal interval in seconds between successive fun messages. <i>Default value: 15</i></dd> 
<dt><b>idleGuard</b><i> (boolean)</i></dt> 
<dd>If set to on, Seyon will send a string to the remote host whenever the terminal session is idle (no keyboard input) for a given amount of time. The resources <i>idleGuardInterval</i> and <i>idleGuardString</i> specify the above time interval and the string to be sent to the remote host when idle. It is useful to enable this features to keep the session alive when one is away from the computer for a while (e.g. to prevent auto-logout). <i>Default value: off</i></dd> 
<dt><b>idleGuardInterval</b><i> (int)</i></dt> 
<dd>The amount of time in seconds Seyon is to consider the session idle when there is no keyboard activity at the terminal for that long. Seyon will send a string to the remote host every such interval as long as the session is idle. <i>Default value: 300</i></dd> 
<dt><b>idleGuardString</b><i> (string)</i></dt> 
<dd>The string to be sent to the remote host when the session is idle. This string will be sent at a regular interval as long as the sesiion remains idle. Note that the current translations will be used in sending this string; for example, if backspaceTranslation is enabled, then the default string &lt;Space&gt;&lt;BS&gt; will be sent as &lt;Space&gt;&lt;DEL&gt;. <i>Default value: \s^H</i> (space then backspace)</dd> 
<dt><b>ignoreModemDCD</b><i> (boolean)</i></dt> 
<dd>If this resource is set to 'on', the modem DCD (Data Carrier Detect) status will be ignored. Some of the consequences of setting this to ´on´ is that Seyon will always prompt for hangup (if the resource <i>exitConfirm</i> is set to 'on') even if the modem DCD status indicates that it is off-line, and dialing will be attempted even if the modem DCD status indicates that it is on-line. It is highly recommended that you keep this set to 'off' unless your modem does not honor the DCD line. Consult your modem's manual for more details. <i>Default value: off</i></dd> 
<dt><b>hangupBeforeDial</b><i> (boolean)</i></dt> 
<dd>When set to <i>on</i>, Seyon will hangup the line (if connected) before dialing the phone number. Otherwise, the number will be dialed without hanging up, and it is the user's responsibility to ensure that the line is clear (no connection) when dialing. <i>Default value: on</i></dd> 
<dt><b>hangupConfirm</b><i> (boolean)</i></dt> 
<dd>Whether Seyon should ask for confirmation before hanging up the phone <i>Default value: on</i></dd> 
<dt><b>hangupViaDTR</b><i> (boolean)</i></dt> 
<dd>When enabled, Seyon will hangup up the modem by dropping DTR. This is much quicker than hanging up by sending a Hayes-like hangup string to the modem and waiting to allow for escape guard time. However, some modems and serial drivers choke on dropping DTR and others just don't hangup when DTR is dropped, so in these cases it should be disabled. If disabled, Seyon will hangup the modem by sending the string specified by the resource modemAttentionString, followed by that specified by the resource modemHangupString. <i>Default value: off</i></dd> 
<dt><b>metaKeyTranslation</b><i> (boolean)</i></dt> 
<dd>Whether to transmit keys pressed while the meta (ALT) key is held down as an escape (ESC) followed by the key press. Most hosts do not support 8-bit sessions, and hence do not recognize the meta key. Therefore, this translation mode has to be enabled when connected to such hosts to take advantage of the meta key in programs that make use of it like Emacs. <i>Default value: on</i></dd> 
<dt><b>modemAttentionString</b><i> (string)</i></dt> 
<dd>The string to send to the modem to get its attention (switch to command mode). This string will be sent to the modem before the hangup string when hangupViaDTR is disabled. <i>Default value: +++</i></dd> 
<dt><b>modemHangupString</b><i> (string)</i></dt> 
<dd>The hangup string to send to the modem when hangupViaDTR is disabled. Default value: ATH^M</dd> 
<dt><b>modems</b><i> (string)</i></dt> 
<dd>A list of modem devies to use. Seyon will try modems in this list one after the other until it finds an available modem or the list is exhausted. <i>No default value.</i></dd> 
<dt><b>modemStatusInterval</b><i> (int)</i></dt> 
<dd>This resource controls the amount of time (in seconds) between updates to the modem status toggles (including the clock). The default is five seconds, but you can set it to one second (or any other number) if you want the toggles to be updated more frequently. Even if you set this to a large number, Seyon is intellegent enough to update the toggles after each connect or hangup. <i>Default value: 5</i></dd> 
<dt><b>modemVMin</b><i> (int)</i></dt> 
<dd>This resource specifies the minimum number of characters that should be in the buffer before the read process is satified. The read process will wait until that number of incoming characters is in the buffer or 0.1 second has elapsed between the receiption of two characters before displaying the data in the buffer. This results in the data being displayed in chunks and speeds up the terminal display. The speedup would be most noticeable on slow machnes with fast modems. <p>Leave this resource at its default (1) or set it at a low value (6) if you have a slow modem (e.g. 2400bps). Otherwise you might set it to the maximum value, which is platform-dependent but generally 255. If you set it to any number greater than the maximum value, it will be truncated to the maximum value. <i>Default value: 1</i></p> </dd> 
<dt><b>newlineTranslation</b><i> (string)</i></dt> 
<dd>When the Enter key is pressed, newline character (\n) is generated. This resource determines what to translate this character to. Three modes are possible: no translation (newline), carriage return (\r), and carriage return / line feed. Unix systems usually expect newline or carrage return, DOS systems expect carraige return or carriage return / line feed. The three keywords corresponding to the above modes are <i>nl</i>, <i>cr</i>, and <i>cr/lf</i>. <i>Default value: cr</i></dd> 
<dt><b>noConnectStringX</b><i> [X = 1-4] (string)</i></dt> 
<dd>The response strings given by the modem when connection fails. <i>Default values: NO CARRIER</i>, <i>NO DIALTONE</i>, <i>BUSY</i>, <i>VOICE</i> (respectively)</dd> 
<dt><b>phonelistFile</b><i> (string)</i></dt> 
<dd>The name of the phone list (dialing directory) file. See the included example to learn how this file should be formatted. <i>Default value: phonelist</i></dd> 
<dt><b>postConnectAction</b><i> (string)</i></dt> 
<dd>Specifies a simple or compound action that will be executed after a connection to a remote host is made. This action will be executed before running any script attached to that host in the dialing directory. All actions here have to be synchronous. Refer to the section entitled <i>SeQuickKeys</i> below for a description of available actions. <i>Default value: Beep();</i></dd> 
<dt><b>protocolsFile</b><i> (string)</i></dt> 
<dd>The name of the protocols file. This file tells Seyon what file transfer protocols are available. The user will be promted with a list based on this file when file transfer is to be initiated. <i>Default value: protocols</i>  </dd> 
<dt><b>quickKey?</b></dt> 
<dd>Refer to the section entitled <i>SeQuickKeys</i> below.  </dd> 
<dt><b>rtsctsFlowControl</b><i> (boolean)</i></dt> 
<dd>Whether Seyon should turn on RTS/CTS hardware flow control. Make sure the modem is set to use this as well. <i>Default value: off</i></dd> 
<dt><b>scriptDirectory</b><i> (string)</i></dt> 
<dd>Seyon's script directory. When looking for scripts, Seyon will first try this script directory, then the current directory. <i>Default value: defaultDirectory</i></dd> 
<dt><b>showFunMessages</b><i> (boolean)</i></dt> 
<dd>Whether to display funny messages when Seyon has no other important information to show. Seyon will display those messages at an interval specified by the <i>funMessagesInterval</i> resource when there is no other important information to convey to the user. To disable the display of fun messages, this resource has be set to off. <i>Default value: on</i></dd> 
<dt><b>startupAction</b><i> (string)</i></dt> 
<dd>Specifies a simple or compound action that will be executed on startup. This action is executed prior to running any script (in case the -script switch is given) or dialing any entry of the dialing directory (in case the -dial switch is given or the resource dialAutoStart is enabled). You can make Seyon open the dialing directory automatically on startup by using the simple action ``OpenWidnow(Dial);'' as a constituent of this complex action stack. Note that running the startup script is just a special case of this resource. Refer to the section entitled <i>SeQuickKeys</i> for a description of available actions. <i>Default value: RunScript(startup);</i></dd> 
<dt><b>startupFile</b><i> (string)</i></dt> 
<dd>Seyon's startup file. Seyon will execute all commands in this file upon startup. This file can have any commands acceptable as script commands. The most useful command to put here is the <i>set</i> command, to set the various communications parameters. <i>Default value: startup</i></dd> 
<dt><b>stripHighBit</b><i> (boolean)</i></dt> 
<dd>Whether to strip the high (eights) bit from incoming characters. If set to on, the high bit of all incoming characters will be stripped, which will make an 8-N-1 setting behave like 7-N-1, even though eight bits are used for each character. <i>Default value: off</i></dd> 
<dt><b>xonxoffFlowControl</b><i> (boolean)</i></dt> 
<dd>Whether Seyon should turn on XON/XOFF software flow control. <i>Default value: off</i>  </dd>
</dl> <h2>SEQUICKKEYS</h2>
<p>Seyon allows the user to have custom buttons, called SeQuickKeys (z quickies), to which actions can be attached. SeQuickKeys provide a convenient way via which the user can invoke frequently-used operations by a singe mouse click. SeQuickKeys are specified through the resources quickKeyX, where X is an integer corresponding to the order at which that SeQuickKey is to appear on the command center. Relevant subparts of that resource are <i>visible</i>, <i>action</i>, and <i>label</i>. Here is an example:</p>

<dl> 
 
<dd> <pre>Seyon*quickKey3.visible: on</pre> </dd> 
 
<dd> <pre>Seyon*quickKey3.action: FileTransfer(1,file); Beep(); </pre> </dd> 
 
<dd> <pre>Seyon*quickKey3.label: Upload</pre>  </dd>
</dl>
<p>The first line specifies that SeQuickKey3 should be visible. The second line specifies the action bound to the SeQuickKey (in this case, a compound action), and the third line specifies the label for that SeQuickKey's button. Other subparts can also be specified in a similar fashion (e.g. background, foreground, ..etc.)</p>
<p>Actions can be either simple or compound. A compound action consists of a stack of simple actions and can be used as simple mini-script. <i>Examples:</i></p>

<pre>• Set(idleGuard,on); DialEntries(Default);
• Echo(&quot;Uploading files...&quot;); Transmit(rz); \
      FieTransfer(1,&quot;*.ico $HOME/acct.wks&quot;); Echo(Done);
• OpenWindow(Dial); DialEntries(&quot;2 5 6&quot;);
• Echo(&quot;Goodbye..&quot;); Hangup(); Quit();
• Set(baud,9600); ManualDial(&quot;555-5555&quot;);
• Echo(&quot;Will upload...&quot;); ShellCommand(&quot;$sz *.wks&quot;);
• Set(parity,0); RunScript(login.scr); Echo(Finished);</pre>

<p>The following is a list of actions Seyon currently supports. Asterisks designate asynchronoous actions. Brackets designate optional arguments.</p>

<dl> 
 
<dd>Beep (); Rings the bell making a short beep.  </dd> 
<dt><b>CloseWindow</b><i>(window [,...]);</i></dt> 
<dd>Closes (dismisses) the given windows. Currenly the only valid argument to this action is Dial, which corresponds to the dialing idrectory window. <i>Example:</i> CloseWindow(Dial);  </dd> 
<dt><b>DialEntries</b><i>(entries-list);</i><b>*</b></dt> 
<dd>Dials entries in the dialing directory corresponding by order to the given list. Entries will be dialed as if the user had selected them on the dialing directory. Entries will be dialed without opening the dialing directory. You can use the action ``OpenWindow(Dial);'' and stack the two actions in a compound action if you want the dialing directory to be opened. <p>The list must be quoted if it consists of more than one entry, and entries should be separated by white space, not commas. If the list consists of just the word ``Default'', then the entries given by the resource defaultPhoneEntries will be dialed, refer to the description of that resource for more details.</p> <p>The most common use of this action is attach frequesntly-dialed hosts to SeQuickKeys, making dialing those hosts a one-click operation. If this action is not the last in a compound action stack, actions specified by the resource postConnectAction may not work properly. <i>Examples:</i> DialEntries(2); DialEntries(&quot;2 4 5&quot;); DialEntries(Default);</p>  </dd> 
<dt><b>DivertFile</b><i>([file]);</i><b>*</b></dt> 
<dd>Sends the given file to the remote host as a text upload. If the optional argument ``file'' is not specified, Seyon will pop up a dialog box asking for the file name. In the latter case this action is similar to clicking Divert from the Misc window. <i>Examples:</i> DivertFile(&quot;/tmp/acct.wks&quot;); DivertFile();  </dd> 
<dt><b>Echo</b><i>([string]);</i></dt> 
<dd>Echos the given string to the terminal. Does not send it to the modem (use Transmit for that). If the string consists of more than one word, it must be quoted. Note that unlike the shell command of the same name, this command does not accepts the switch -n but always appends newline to the string. If the argument is omitted, an empty line will be echoed. <i>Examples:</i> Echo(Hello); Echo(&quot;Hello there&quot;); Echo();  </dd> 
<dt><b>FileTransfer</b><i>(entry, [file-list]);</i><b>*</b></dt> 
<dd>Executes the transfer protocol corresponding by order in the trasfer console (protocols file) to ``entry''. If that protocol requires a file name and file-list is omitted, Seyon will pop up a dialog box asking for the file. Otherwise file-list will be passed to that protocol. The list must be quotes if it consists of more than one word and items in it should be separated by white space. It can contain wild cards and shell variables. <i>Examples:</i> FileTransfer(1); FileTransfer(2,acct.wks); FileTransfer(2,&quot;*.wks $HOME/acct.wks&quot;);  </dd> 
<dt><b>Hangup</b><i>();</i></dt> 
<dd>Disconnects the line. Does not pop up a confirmation box.  </dd> 
<dt><b>IconifyWindow</b><i>(window [,...]);</i></dt> 
<dd>Iconifies the given windows. Valid arguments to this action are Main, Dial, and Term, corresponding respectively to the command center, dialing directory, and terminal emulator windows. When the argument is Term, this action will work only if the terminal emulator sets the envirenment variable WINDOWID, like xterm does. <i>Examples:</i> IconifyWindow(Main,Dial,Term); IconifyWindow(Dial);  </dd> 
<dt><b>ManualDial</b><i>([number]);</i><b>*</b></dt> 
<dd>Dials a number as if the Manual button had been clicked from the dialing directory. If ``number'' is specified, it will be dialed directly and no dialog box will be popped up asking for the number. <i>Examples:</i> ManualDial(555-5555); ManualDial();  </dd> 
<dt><b>Message</b><i>([string]);</i></dt> 
<dd>Echos the given string to the message box of Seyon's command center (main window). If the string consists of more than one word, it must be quoted. If the argument is omitted, an empty line will be echoed. <i>Examples:</i> Message(Hello); Message(&quot;Hello there&quot;); Message();  </dd> 
<dt><b>OpenWindow</b><i>(window [,...]);</i></dt> 
<dd>Opens each of the given windows by popping it if closed or de-iconifying it if in an iconic state. Valid arguments to this action are Main, Dial, and Term, corresponding respectively to the command center, dialing directory, and terminal emulator windows. When the argument is Term, this action will work only if the terminal emulator sets the envirenment variable WINDOWID, like xterm does. <i>Examples:</i> OpenWindow(Main,Dial,Term); OpenWindow(Dial);  </dd> 
<dt><b>Quit</b><i>();</i></dt> 
<dd>Exits Seyon completely and returns to the shell. Does not pop up a confirmation box.  </dd> 
<dt><b>RunScript</b><i>([script-name]);</i><b>*</b></dt> 
<dd>Executes the script given by the file script-name. The script will be executed as if the user had selected it via the Script button. If script-name is omitted, a dialog box will be popped up asking for the script name. This is a very versatile action, as many remote and local commands or series of commands can be performed by attaching appropriate scripts to SeQuickKeys. <i>Examples:</i> RunScript(login.scr); RunScript();  </dd> 
<dt><b>Set</b><i>(parameter, value);</i></dt> 
<dd>Sets the specified parameter to the given value. Can be used to set the various communications parameters. Available parameters are listed under the script command ``set''. <i>Examples:</i> Set(baud,9600); Set(parity,0); Set(idleGuard,off).  </dd> 
<dt><b>ShellCommand</b><i>(shell-command);</i><b>*</b></dt> 
<dd>Executes the given shell command via the user's shell pointed to by the SHELL environment variable, or /bin/sh if that environment variable is not set. Note that the command must be quoted if it consists of more than one word. If the first non-space letter of the command is the character ``$'', then standard input and standard output will be redirected to to the modem. This action can be used to execute any external program from withen Seyon. <i>Example:</i> ShellCommand(ls); ShellCommand(&quot;$cd $HOME; sz -vv *.wks&quot;);  </dd> 
<dt><b>Transmit</b><i>(string);</i></dt> 
<dd>Transmits the given string to the remote host. The string must be quoted if it consists of more than one word. The string is transmitted as is (no case conversions are performed). No newline character or carriage return is appended to the string, use the prefix characters for that (e.g. ^M, ^J). See the discripttion of the script command ``transmit'' for more details. <i>Example:</i> Transmit(ls^M); Transmit(&quot;ls -CF^M&quot;);  </dd>
</dl> <h2>SCRIPT LANGUAGE</h2>
<p>Script files can automate some tedious tasks such as logging into a system. A script file is an ascii text file and may be entered or edited using any standard text editor.</p>
<p>The script file is read line by line. Empty lines (consisting of white space only) are ignored. Comments are lines whose first non-space character is a pound sign (#).</p>
<p>The script processor reads each script line, ignoring leading white space, into <i>words</i>. A word is defined as either:</p>

<dl> 
 
<dd>• a sequence of characters delimited by white space, or</dd> 
 
<dd>• a sequence of characters enclosed in single or double quotes.  </dd>
</dl>
<p>The first word of a script file is considered the <i>command word</i>. If the last character of the command word is a colon (:), the line is considered to be a <i>label</i> (the object of a <i>goto</i> statement). Otherwise, it is assumed to be a script command and is interpreted as such. Command words are case insensative.</p>
<p>Some commands take one or more arguments. Each argument is parsed as a single word as defined above. If blanks are required in an argument, the argument must be quoted using single or double quotes.</p>

 <h3>Script Command List</h3>
<p>Below is the description of all commands that may be used in the Seyon script language:</p>

<dl> 
<dt><b>capture on|off</b><i> (currently may not work)</i></dt> 
<dd>The command <i>capture on</i> will enable capture. All characters received during <i>waitfor</i> processing will be appended to the capture file. The command <i>capture off</i> will close the capture file. This setting does not currently extend to terminal mode. This may be offered in a later release.  </dd> 
<dt><b>debug on|off</b></dt> 
<dd>If the argument is <i>on</i>, all subsequent command lines processed will be displayed on the local screen. The exception to this is lines containing a <i>transmit</i> command. These lines will just print <i>TRANSMIT...</i>, so that passwords, etc. can be protected. If the argument is <i>off</i>, scripts will execute quietly (this is the default setting).  </dd> 
<dt><b>dial</b><i> &lt;number&gt;</i></dt> 
<dd>Dial the specified number. Seyon supports generic &quot;Hayes&quot; compatible modems for dialing. Note that this command requires an actual phone number. The phonebook is not used for this function.  </dd> 
<dt><b>echo</b><i> &lt;string&gt;</i></dt> 
<dd>Echos the given string to the terminal. Does not send it to the modem (use <i>transmit</i> for that). If the string contains spaces, it must be quoted. Note that unlike the shell command of the same name, this command does not accepts the switch -n but always appends newline to the string.  </dd> 
<dt><b>exit</b></dt> 
<dd>Terminates the script file prior to the end of file. Returns to terminal mode.  </dd> 
<dt><b>flush</b></dt> 
<dd>Flushes the modem, i.e. discards data written to the modem but not transmitted and data received but not read.  </dd> 
<dt><b>goto</b><i> &lt;label&gt;</i></dt> 
<dd>Goes to the specified label in the script file and continues execution from that point. The label may either precede or follow the actual <i>goto</i> statement. A label is any <i>command word</i> whose last character is a colon (:).  </dd> 
<dt><b>hanup</b></dt> 
<dd>Hangups up the line and disconnects from the remote host.  </dd> 
<dt><b>if</b>, <b>else</b>, <b>endif</b></dt> 
<dd><i>Syntax:</i> <pre><i>if</i> &lt;condition&gt;
        &lt;statements&gt;
[<i>else</i>
        &lt;statements&gt;]
<i>endif</i></pre> <p>Conditionally executes statements based on specified condition. Seyon supports the following conditions:</p>  </dd>
<dd><i>waitfor</i>: true if the last <i>waitfor</i> command was successful.</dd> 
 
<dd><i>linked</i>: true if this script was executed from the dialing directory. <p>Conditions may be negated using the prefix <i>not</i> or the character <i>!</i>:</p>  </dd> 
 
<dd><i>!waitfor</i>: true If the last <i>waitfor</i> command timed out.</dd> 
 
<dd><i>not waitfor</i>: same as <i>!waitfor</i> above <p>The <i>else</i> and <i>endif</i> keywords must appear on their own lines. <i>If</i> statements may not be nested.</p>  </dd></dl>
<dl> 
<dt><b>pause</b><i> &lt;time&gt;</i></dt> 
<dd>Suspends execution of the script for the specified number of seconds. This is usually used for timing considerations; for example, waiting a couple of seconds after receiving the <i>connect</i> message and typing ^C to CompuServe.  </dd> 
<dt><b>purge</b></dt> 
<dd>Reads and discards all data coming from the modem for the duration of one second.  </dd> 
<dt><b>quit</b></dt> 
<dd>Terminates the script and exits the whole program (returns to the shell).   </dd> 
<dt><b>redial</b></dt> 
<dd>Redials the last number dialed using the <i>dial</i> command.  </dd> 
<dt><b>send_break</b></dt> 
<dd>Sends a BREAK signal to te remote host.  </dd> 
<dt><b>set</b><i> &lt;parameter&gt; &lt;value&gt;</i></dt> 
<dd>Sets the specified parameter to the given value. Can be used to set the various communications parameters for each host. The follwoing is a list of the <i>set</i> keywords that Seyon recognizes. Keywords marked with an asterisk set the current parameter only, not the default one. Refer to the corresponig resource (in parentheses below) for details of the function of each keyword.  </dd>
<dd>  <p><i>baud</i>* (defaultBPS)</p> </dd> 
 
<dd><i>bits</i>* (defaultBits)</dd> 
 
<dd><i>parity</i>* (defaultParity)</dd> 
 
<dd><i>stopBits</i>* (defaultStopBits)</dd> 
 
<dd><i>stripHighBit</i> (stripHighBit)</dd> 
 
<dd><i>newlineTranslation</i> (newlineTranslation)</dd> 
 
<dd><i>del</i> (backspaceTranslation)</dd> 
 
<dd><i>meta_tr</i> (metaKeyTranslation)</dd> 
 
<dd><i>xoff</i> (xonxoffFlowControl)</dd> 
 
<dd><i>rtscts</i> (rtsctsFlowControl)</dd> 
 
<dd><i>autozm</i> (zmodemAutoDownload)</dd> 
 
<dd><i>idleGuard</i> (idleGuard) <p>Boolean keywords accept <i>on</i> or <i>off</i> as their argument, other keywords accept the same arguments as the corresponding resources.</p>  </dd></dl>
<dl> 
<dt><b>shell</b><i> &lt;shell-command&gt;</i></dt> 
<dd>Executes the given shell command via the user's shell pointed to by the SHELL environment variable, or /bin/sh if the environment variable SHELL is not set. Note that the command must be quoted if it consists of more than one word. If the first non-space letter of the command is the character '$', then standard input and standard output will be redirected to to the modem. This command can be used to execute any external program from withen Seyon. <i>Example:</i> shell &quot;cd /usr/dl; rz -vv&quot;.  </dd> 
<dt><b>transmit</b><i> &lt;text&gt;</i></dt> 
<dd>Transmits the specified text to the remote host. The text argument should be quoted (using single or double quotes) if there are spaces to be transmitted. The text is transmitted as is (no case conversions are performed). <p><i>Prefix characters:</i></p> </dd>
<dd>^ is the Control character prefix: the next character is made into a control character. For example, ^M is <i>carriage return</i> (0x0D) and ^J is <i>newline</i> (0x0A).</dd> 
 
<dd>\ is quote prefix: the next character is transmitted verbatim. For example, \^ would transmit a literal ^.  </dd></dl>
<dl> 
<dt><b>tty on|off</b></dt> 
<dd>This command specifies whether or not characters received from the modem will be displayed on the local terminal. Since the only time that the script processor looks at the receive queue is during <i>waitfor</i> processing, the displays may look a bit erratic. Use the <i>tty off</i> command to disable local display of received characters during script processing.  </dd> 
<dt><b>waitfor</b><i> &lt;text&gt; [timeout]</i></dt> 
<dd>Waits for the specified text to appear from the modem. The text argument should be quoted (using single or double quotes) if there are spaces to be transmitted. <p>Special characters are interpreted the same as for <i>transmit</i>. If the timeout argument is specified, Seyon will wait that number of seconds for the string to appear. If no timeout is given, Seyon defaults to 30 seconds.</p> <p>During <i>waitfor</i> processing, characters received (up to and including the last character found in the text or in the timeout) can be captured to a disk file (if <i>capture on</i> is specified), and/or displayed to the screen (if <i>tty on</i> is specified).</p>  </dd> 
<dt><b>when</b><i> [&lt;string-to-expect&gt; &lt;string-to-send&gt;]</i></dt> 
<dd>Sends string-to-send whenever it encounters string-to-expect while waiting in a <i>waitfor</i> command, whatever the number if times string-to-expect is encountered. <p>This is is useful if the order of prompts expected is not known before hand. For example, some BBS systems (notably PCBoard) change the prompts depeding on the time of call, and a complete script for such boards cannot be written using <i>waitfor</i> only.</p> <p>As many number of <i>when</i> commands as desired can be specified. A <i>when</i> command with no arguments clears all outstanding <i>when</i> commands. <i>waitfor</i> commands take precedence over <i>when</i> commands if they expect the same string.</p> <p>A typical use of this command would be:</p>  <pre>        when &quot;Continue?&quot;       &quot;y^M&quot;
        when &quot;More?&quot;           &quot;n^M&quot;
        waitfor &quot;BBS Command?&quot;
        when</pre> <p>The above script keeps sending &quot;y^M&quot; to every Continue?&quot; prompt and &quot;n^M&quot; to every &quot;More?&quot; prompt until the the string &quot;BBS Command?&quot; is encountered. The lasy <i>when</i> clears all outstanding <i>when</i> commands.</p>  </dd>
</dl> <h2>FILES</h2>
<p>The default Seyon files are <i>startup</i>, <i>phonelist</i>, and <i>protocols</i>. These have to be in the current directory, Seyon's default directory (<i>~/.seyon</i>), or the user's home directory. The default script directory is Seyon's default directory. All of these files and directories can be overridden by setting the appropriate resources. See the description of those resources as well as the description of the files above.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-xterm/">xterm</a>(1), <a href="/docs/linux/man/1-resize/">resize</a>(1)</p>
 <h2>COPYRIGHT</h2>
<p>Seyon is Copyright (c) 1992-1993 of Muhammad M. Saggaf. Seyon is not public domain. Permission is granted to use and distribute Seyon freely for any use and to sell it at any price without reference to the copyright owner provided that in all above cases Seyon is intact and is not made part of any program either in whole or in part and that this copyright notice is included with Seyon. Permission is also granted to modify the source as long as the modified source is not distributed without prior consent of the author.</p>
 <h2>BUGS</h2>
<p>The script command 'set port' is not supported in this release. If the action DialEntries is not the last in a compound action stack, actions specified by the resource postConnectAction may not work properly.</p>
<p>If Seyon is hung, it can be made to exit cleanly by killing its main process by signal 15 (SIGTERM) from another shell. Seyon's main process is the one that has the lowest PID (Process ID) number. For example, if ps shows:</p>

<pre>         1100 p0 S     0:04 seyon -noemulator
         1101 p0 S     0:00 seyon -noemulator
         1102 p0 S     0:38 seyon -noemulator</pre>
<p>Then ``kill -15 1100'' or ``kill 1100'' would cause Seyon clean up and exit gracefully.</p>
 <h2>AUTHOR</h2>
<p>Muhammad M. Saggaf, alsaggaf@mit.edu. Snail Mail: Muhammad Saggaf, Box 9863, Dhahran 31311, SAUDI ARABIA. I apologize that I may not be able to respond to all correspondence I receive.</p>
<p>xcomm 2.2 was written by Eric Coe and Larry Gensch.</p>
 <h2>ACKNOWLEDGEMENT</h2>
<p>David Boyce for helpuful suggestions, the Imake file, and patches for clean build under gcc -Wall; Joaquim Jorge for the lex/yacc parsing routines contributed by him; and the many people who sent me patches for various platforms: Fred Appleman (SVR4), atae@spva.dnet.nasa.gov (Ultrix), Alain Hebert (SVR3.2), Peter Davies (Sun Sparc), Eric Schmidt (Apollo), David Sanderson (AIX), Jonathan Bayer (Sun), Jeff Johnson (SVR4), Glenn Geers (SVR4-Esix), Tony Vincent-Sun-Vienna (Solaris), Bob Smith (SunOS 3.x and sgtty interface). (pardon me if I forgot to mention you). I'm also thankful to all the nice people who sent me suggestions or bug reports.</p>
<p>The MultiList widget used in the dialing directory is written by the Free Widget Foundation. You can get it and other FWF widgets by ftp from a.cs.uiuc.edu.</p>
