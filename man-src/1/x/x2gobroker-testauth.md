---
title: "x2gobroker-testauth(1)"
name: "x2gobroker-testauth"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x2gobroker-testauth/"
description: "x2gobroker-testauth – Session Broker for X2Go (Authentication Test Utility)"
---

<p>x2gobroker-testauth – Session Broker for X2Go (Authentication Test Utility)</p> <h2>SYNOPSIS</h2>
<pre><code>x2gobroker-testauth
[ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gobroker-testauth</b> is an authentication test utility for X2Go Session Broker.</p>
<p>WARNING: please know that the credentials you use for testing the broker authentication will get revealed in your shell's history file (e.g. <i>~/.bash_history</i>).</p> <h2>COMMON OPTIONS</h2>
<p><b>x2gobroker-testauth</b> displays some help on command line options:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display a help with all available command line options and exit.</dd>
</dl> <h2>REQUIRED OPTIONS</h2>
<p>At least the username is required. The password option can be omitted, you will be queried interactively, if no password is specified on the command line.</p>
<dl> 
<dt><b>-u, --user, --username</b></dt> 
<dd>Username part of the credentials you want to test.</dd> 
<dt><b>-p, --password</b></dt> 
<dd>Password part of the credentials (be sure you want to reveal those on the command line before doing it!!!)</dd>
</dl> <h2>MISC OPTIONS</h2>
<p><b>x2gobroker-testauth</b> also accepts the following miscellaneous options:</p>
<dl> 
<dt><b>-d, --debug</b></dt> 
<dd>Enable debugging code.</dd> 
<dt><b>-C, --config FILENAME</b></dt> 
<dd>Specify an alternative configuration file name, default is: <i>/etc/x2go/x2gobroker.conf</i>.</dd> 
<dt><b>-b, --backend BACKEND</b></dt> 
<dd>Specify another configured/enabled backend configuration to test authentication against, default is: the <i>inifile</i> backend.</dd>
</dl> <h2>FILES</h2>
<p>/etc/x2go/x2gobroker.conf, /etc/x2go/broker/* (configuration files)</p>
<p>/etc/default/x2gobroker-daemon (environment for X2Go Session Broker when run as standalone daemon)</p>
<p>/var/log/x2gobroker/* (log files of X2Go Session Broker)</p> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/x2gobroker</b></p> <h2>AUTHOR</h2>
<p>This manual has been written for the X2Go project by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt;.</p>
