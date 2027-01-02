---
title: "thd(1)"
name: "thd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-thd/"
description: "thd – triggerhappy global hotkey daemon"
---

<p>thd -- triggerhappy global hotkey daemon</p> <h2>SYNOPSIS</h2>
<pre><code>thd [--help] [--user name] [--listevents] [--dump] [--socket socket] [--triggers config] [--daemon] [--pidfile file] [--uinput device][--ignore event] [--deviceglob pattern] [devices...]</code></pre><h2>DESCRIPTION</h2>
<p>Triggerhappy is a hotkey daemon that operates on a system wide scale. It watches all configured input devices for key, switch or button events and can launch arbitrary commands specified by the administrator. In contrast to hotkey services provided by desktop environments, Triggerhappy is especially suited to hardware related switches like volume or wifi control; it works independently from a specific user being logged in and is also suitable for embedded systems that do not a graphical user interface.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Shows usage instructions</dd> 
<dt><b>--listevents</b></dt> 
<dd>Prints a list of all known event names.</dd> 
<dt><b>--triggers</b> <i>conf</i></dt> 
<dd>Read trigger definitions from <i>conf</i>, which can either be a file or a directory. If a directory is specified, all its files matching the pattern *.conf are loaded.</dd> 
<dt><b>--dump</b></dt> 
<dd>Dump all recognized events to STDOUT. This can also be utilized to create a skeleton trigger configuration by redirecting the printed configuration lines to a configuration file, adding the desired command and activating the generated line by removing the comment mark &quot;#&quot; at its beginning:  <pre>  thd --dump /dev/input/event* | grep ^# &gt; /etc/triggerhappy/triggers.d/skeleton.conf
    </pre> </dd> 
<dt><b>--socket</b> <i>file</i></dt> 
<dd>Open a unix domain socket at <i>file</i>; this socket can be used to send commands to the running daemon (by using the program th-cmd), e.g. for adding or removing devices.</dd> 
<dt><b>--daemon</b></dt> 
<dd>Run as a background daemon and detach from the terminal.</dd> 
<dt><b>--pidfile</b> <i>file</i></dt> 
<dd>Write PID to <i>file</i>.</dd> 
<dt><b>--uinput</b> <i>device</i></dt> 
<dd>Open uinput file (probably <i>/dev/input/uinput</i>) to generate synthetic events.</dd> 
<dt><b>--ignore</b> <i>eventname</i></dt> 
<dd>Ignore key and switch event labeled <i>eventname</i>. This can be used to suppress the FN key on some notebooks which only generates events sometimes and might screw up key combinations.</dd> 
<dt><b>--normalize</b></dt> 
<dd>Normalize REL and ABS events. If this option is enabled, the values of axis movement events are mapped to the three values -1, 0 and 1, depending on the sign of the value reported by the kernel.</dd> 
<dt><b>--user</b> <i>name</i></dt> 
<dd>Change to user id <i>name</i> after opening files. This usually prevents thd from opening additional input devices, unless they are opened by the th-cmd program and their file descriptor are passed to the daemon.</dd> 
<dt><b>--deviceglob</b> <i>pattern</i></dt> 
<dd>Open device files matching the glob <i>pattern</i>.</dd>
</dl>
<p>Additional command line arguments are considered filenames of input devices.</p> <h2>CONFIGURATION</h2> <h3>Configuring event handlers</h3>
<p>The hotkey bindings used by Triggerhappy are set in the configuration file specified by <b>--triggers</b>. Each line consists of three segments: The symbolic name of the key or event name to react on, the value carried by the expected event, and of course the command to be launched.</p>
<p>The event names can be identified by operating the desired key or switch while running the triggerhappy daemon with the option <b>--dump</b>.</p>
<p>Key events carry the value <i>1</i> for a key being pressed and transmit the payload <i>0</i> when it is released; holding the key down constantly yields events with a value of <i>2</i>.</p>
<p>The command can include any number of arguments. Please include the full path to avoid trouble through different $PATH settings for the daemon and your interactive session.</p>
<p>The three fields are separated by an arbitrary number of whitespaces, while anything behind a # character is ignored and considered a comment.</p> <h2>EXAMPLE</h2> <h3>Starting the daemon</h3>
<p><b>thd --dump /dev/input/event*</b></p>
<p>Dump all events processable by thd to the console; this is useful to find out the correct event name for a specific key.</p>
<p><b>thd --triggers /etc/triggerhappy/triggers.d/ /dev/input/event*</b></p>
<p>Read from all currently connected input devices and process events according to the files in <i>/etc/triggerhappy/triggers.d/</i>.</p>
<p><b>thd --triggers /etc/triggerhappy/triggers.conf --socket /var/run/thd.socket</b></p>
<p>Do not open any input devices yet, but bind the socket <i>/var/run/thd.socket</i> for th-cmd to connect to.</p> <h3>Configuration files</h3>
<p>Any number of event handlers can be placed in the configuration file:</p>

<pre>    # /etc/triggerhappy/triggers.d/suspend.conf
    #
    # Suspend the system
    KEY_SLEEP                   1       /usr/sbin/hibernate-ram
    KEY_SLEEP+KEY_LEFTSHIFT     1       /usr/sbin/hibernate-disk
    # /etc/triggerhappy/triggers.d/audio.conf
    # Change mixer volume when pressing the appropriate keys (or holding them)
    KEY_VOLUMEUP    1      /usr/bin/amixer set Master 5%+
    KEY_VOLUMEUP    2      /usr/bin/amixer set Master 5%+
    KEY_VOLUMEDOWN  1      /usr/bin/amixer set Master 5%-
    KEY_VOLUMEDOWN  2      /usr/bin/amixer set Master 5%-
</pre>
<p>In more complex situations, triggerhappy can provide multiple modes that map a single event to different keys; triggers are bound to a specific mode by appending its name to the event name:</p>

<pre>    KEY_KPPLUS@media    1       /usr/bin/mpc next
    KEY_KPMINUS@media   1       /usr/bin/mpc prev
</pre>
<p>These two lines will only cause mpc to be called if the triggerhappy daemon is in &quot;media&quot; mode. Changing the mode can be achieved by placing a special trigger inside the configuration:</p>

<pre>    KEY_F12@            1       @media
    KEY_F12@media       1       @
</pre>
<p>These two lines make the F12 key toggle between the (nameless) default mode and the newly defined media mode.</p>
<p>Triggers with &quot;@&quot; appended are only executed if the specified mode is active; all other triggers are enabled in every mode.</p>
<p>When launched with the option <b>--uinput</b>, triggerhappy can be used to generate synthetic events. A virtual input device is created which emits specified key presses once a special trigger is reached:</p>

<pre>    KEY_KPASTERISK      1       &lt;KEY_VOLUMEDOWN
</pre>
<p>By prepending a keycode with the special character '&lt;', other applications will receive a press and release of the corresponding key. This is especially useful to remap or mirror events generated by devices exclusively serviced by the triggerhappy daemon.</p>
<p>It is possible to create handlers that only react to specific devices: to achieve such behaviour, add the input device using <b>th-cmd</b> and supply it with a tag; this tag can then be used to limit the scope of a trigger to this device:</p>

<pre>    &lt;remote&gt;KEY_ENTER   1       /usr/bin/mpc stop
</pre>
<p>Defining the hotkey in this way will only trigger the handler if the event is received from a device tagged &quot;remote&quot;.</p> <h2>AUTHOR</h2>
<p>Stefan Tomanek &lt;stefan.tomanek+th@wertarbyte.de&gt;</p>
