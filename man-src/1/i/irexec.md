---

title: "irexec(1)"
name: "irexec"
section: "1"
letter: "i"
url: "/docs/linux/man/1-irexec/"
description: "irexec – run programs with one button press"
---

<p><b>irexe</b>c - run programs with one button press</p> <h2>SYNOPSIS</h2>
<pre><code>irexec [options] [config_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>irexec</b> executes commands on an IR signal decoded by lircd, the LIRC daemon. It uses an lircrc config file where the <i> config = </i> entries are executed. E. g., given the following config file snippet</p>
<pre>    begin
        prog   = irexec
        button = KEY_RED
        config = echo &quot;KEY_RED&quot;
    end</pre>
<p><b>irexec</b> will echo <i>KEY_RED</i> on the terminal when the corresponding button is pushed on a remote. The command is an arbitrary shell command executed asynchronously - <b>irexec</b> does not wait for it to complete.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>config_file</b></dt> 
<dd>lircrc configuration file. <b>irexec</b> only uses entries with <i>prog = irexec</i>. The path defaults to <i>~/.config/lircrc</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage summary</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Display version</dd> 
<dt><b>-d, --daemon</b></dt> 
<dd>Make irexec fork to background. In this case a config file should be given on the command line as irexec won't be able to find any home directory.</dd> 
<dt><b>-D, --loglevel</b> [<i>level</i>]</dt> 
<dd>Determine the amount of logging information. [<i>level</i>] can be a symbolic syslog level: <i>error</i>, <i>warning</i>, <i>info</i>, <i>notice</i> or <i>debug</i>. lirc also defines three additional levels <i>trace</i>, <i>trace</i> and <i>trace2</i> which gives even more messages (<i>trace2</i> bringing the most). However, in the log these messages are marked as <i>debug</i>. By default, no logging is done.</dd> 
<dt><b>-n, --name</b> &lt;<i>name</i>&gt;</dt> 
<dd>Use this program name instead of the default <i>irexec</i> as identifier in the lircd.conf file.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LIRC_SOCKET_PATH</b></dt> 
<dd>Path to the lircd socket irexec reads from, defaults to /var/run/lirc/lircd.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.config/lircrc</b></dt> 
<dd>Default config file</dd> 
<dt><b>/etc/lirc/lircrc</b></dt> 
<dd>Config file used by the systemd irexec service.</dd> 
<dt><b>~/.cache/irexec.log</b></dt> 
<dd>Debug log. Setting the XDG_CACHE_HOME environment variable relocates this file to $XDG_CACHE_HOME/irexec.log</dd>
</dl> <h2>NOTES</h2>
<p>For versions up to 0.9.1 <b>irexec</b> used to wait until the executed program terminated. Old configuration files thus often includes a '&amp;' appended to the command string to avoid being stuck in the command. This is not required in 0.9.2+ which cannot wait for command completion.</p>
<p>irexec should run as a service. The contrib directory contains a .desktop file which could be dropped in ~/.local/autostart. Doing so creates a service which can be handled by regular desktop tools such as <i>gnome-tweak-tool</i> on all major desktops. If running restricted commands such as powering off the machine is required, <a href="/docs/linux/man/8-sudo/">sudo</a>(8) can be used to allow regular users to run such commands.</p>
<p>An alternative is to use the irexec.service systemd service which runs as root (and can run in parallel with the desktop service). Running as root has severe security implications. See the Configuration Guide in the html documentation.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>lircrc(5)</b></dt> 
<dd>The lircrc configuration file.</dd>
</dl>
