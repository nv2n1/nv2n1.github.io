---

title: "dovecot(1)"
name: "dovecot"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dovecot/"
description: "dovecot – A secure and highly configurable IMAP and POP3 server"
---

<p><b>dovecot</b> - A secure and highly configurable IMAP and POP3 server</p> <h2>SYNOPSIS</h2>
<p>dovecot [-Fp] [-c config-file]</p><p>dovecot -a [-c config-file]</p><p>dovecot -n [-c config-file]</p><p>dovecot --build-options</p><p>dovecot --help</p><p>dovecot --hostdomain</p><p>dovecot --version</p><p>dovecot reload</p><p>dovecot stop</p><h2>DESCRIPTION</h2>
<p>Dovecot is an open source IMAP and POP3 server for Linux/UNIX-like systems, written with security primarily in mind. Dovecot is an excellent choice for both small and large installations. It's fast, simple to set up, requires no special administration and it uses very little memory.</p> <h2>OPTIONS</h2>
<p><b>-a</b></p> <p>Dump all configuration settings to stdout and exit successfully. The same as <i>doveconf -a</i>.</p> 

<p><b>-c</b> <i>config-file</i></p> <p>Start <b>dovecot</b> with an alternative configuration.</p> 

<p><b>-F</b></p> <p>Run <b>dovecot</b> in foreground, do not daemonize.</p> 

<p><b>-n</b></p> <p>Dump non-default settings to stdout and exit successfully. The same as <i>doveconf -n</i>.</p> 

<p><b>-p</b></p> <p>Prompt for the ssl key password for the configured <i>ssl_server_key</i> on startup.</p> 

<p><b>--build-options</b></p> <p>Show Dovecot's build options and exit successfully.</p> 

<p><b>--help</b></p> <p>Print a usage message to stdout and exit successfully.</p> 

<p><b>--hostdomain</b></p> <p>Shows the current <i>host</i>.<i>domain</i> name of the system. If the domain lookup should fail for some reason, only the hostname will be shown.</p> 

<p><b>--version</b></p> <p>Show Dovecot's version and exit successfully.</p> 
 <h2>COMMANDS</h2>
<p><b>reload</b></p> <p>Force <b>dovecot</b> to reload its configuration.</p> 

<p><b>stop</b></p> <p>Shutdown <b>dovecot</b> and all its child processes.</p> 

<p>When <i>shutdown_clients</i> is set to <b>no</b>, existing sessions will continue to use the old settings, after a <b>dovecot reload</b>. Also all sessions will keep alive after a <b>dovecot stop</b>.</p>
<p>By default all active sessions will be shut down.</p> <h2>SIGNALS</h2>
<p>Dovecot handles the following <i>signals</i> as described:</p>
<p><b>HUP</b></p> <p>Force <b>dovecot</b> to reload its configuration.</p> 

<p><b>INT</b></p> <p>Shutdown <b>dovecot</b> and all its child processes.</p> 

<p><b>TERM</b></p> <p>Shutdown <b>dovecot</b> and all its child processes.</p> 

<p><b>USR1</b></p> <p>Force <b>dovecot</b> to reopen all configured log files (<i>log_path</i>, <i>info_log_path</i> and <i>debug_log_path</i>).</p> 

<p>The <i>signals</i> <b>ALARM</b> and <b>PIPE</b> are ignored.</p> <h2>FILES</h2>
<p><i>/etc/dovecot/dovecot.conf</i></p> <p>Dovecot's main configuration file.</p> 

<p><i>/etc/dovecot/conf.d/</i>.conf*</p> <p>Configuration files of different services and settings.</p> 
 <h2>REPORTING BUGS</h2>
<p>Report bugs, including <i>doveconf -n</i> output, to the Dovecot Mailing List <i>⟨dovecot@dovecot.org⟩</i>. Information about reporting bugs is available at: <i>⟨https://dovecot.org/bugreport.html⟩</i></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-doveadm/">doveadm</a>(1)</p>
