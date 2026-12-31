---

title: "card_eventmgr(1)"
name: "card_eventmgr"
section: "1"
letter: "c"
url: "/docs/linux/man/1-card_eventmgr/"
description: "card_eventmgr – PCSC-Lite Event Manager"
---

<p>card_eventmgr – PCSC-Lite Event Manager</p> <h2>SYNTAX</h2>
<p><b>card_eventmgr</b> [<b>debug</b>] [[<b>no</b>]<b>daemon</b>] [<b>timeout=<i>&lt;msecs&gt;</i></b>] [<b>config_file=<i>&lt;filename&gt;</i></b>] [<b>kill</b>] [<b>pidfile=<i>&lt;pidfile&gt;</i></b>]</p> <h2>DESCRIPTION</h2>
<p><b>card_eventmgr</b> is a smart card monitoring tool that listen to the status of the card reader and dispatch actions on several events. <b>card_eventmgr</b> can be used for several actions: like screen lock on card removal.</p>
<p>Three events are supported: card insertion, card removal and timeout on removed card. Actions are specified in a configuration file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>debug</b></dt> 
<dd>Enable debugging output.</dd> 
<dt>[<b>no</b>]<b>daemon</b></dt> 
<dd>Runs in background if daemon or in foreground if nodaemon (default). If debug is unset, the program detaches itself from the tty.</dd> 
<dt><b>timeout=</b><i>&lt;msecs&gt;</i></dt> 
<dd>Set polling timeout in milliseconds. Defaults to 1000 (1 second).</dd> 
<dt><b>config_file=</b><i>&lt;configuration file&gt;</i></dt> 
<dd>Sets de configuration file. Default value is <i>/etc/pam_pkcs11/card_eventmgr.conf</i>.</dd> 
<dt><b>pidfile=</b><i>&lt;pidfile&gt;</i></dt> 
<dd>Store the <b>card_eventmgr</b> process ID (pid) in the file <i>pidfile</i>.</dd> 
<dt><b>kill</b></dt> 
<dd>Read a process id from <i>pidfile</i> and kill that process. You must use the argument <b>pidfile=</b><i>&lt;pidfile&gt;</i> to use <b>kill</b>.</dd>
</dl> <h2>FILES</h2>
<p><i>/etc/pam_pkcs11/card_eventmgr.conf</i></p> <h2>EXAMPLES</h2>
<p>To run this program the standard way type:</p>
<p> <br/> card_eventmgr</p>
<p>Alternatively you can specify options:</p>
<p> <br/> card_eventmgr debug nodaemon timeout=500 config_file=$HOME/.card_eventmgr.conf</p>
<p>If you want to start and stop card_eventmgr automatically in an X11 session you can create a <i>~/.xsession</i> file containing: <br/> # start the card autolock <br/> card_eventmgr pidfile=$HOME/.card_eventmgr.pid</p>
<p> <br/> # start Gnome or something else <br/> /usr/bin/x-session-manager</p>
<p> <br/> # kill the card autolock <br/> card_eventmgr kill pidfile=$HOME/.card_eventmgr.pid</p> <h2>BUGS</h2>
<p>Some applications like <b>xscreensaver-command</b> may fail due to external events (eg: try to unlock an unlocked session). In this case, the command incorrectly returns error code.</p> <h2>AUTHORS</h2>
<p>Juan Antonio Martinez &lt;jonsito@teleline.es&gt; <br/> Ludovic Rousseau &lt;ludovic.rousseau@free.fr&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-pam_pkcs11/">pam_pkcs11</a></b>(8), <b><a href="/docs/linux/man/1-pkcs11_eventmgr/">pkcs11_eventmgr</a></b>(1), README.eventmgr, PAM-PKCS11 User Manual</p>
