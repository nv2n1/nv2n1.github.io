---
title: "lshd(8)"
name: "lshd"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lshd/"
description: "lshd – secsh (SSH2) server"
---

<p>lshd – secsh (SSH2) server</p> <h2>SYNOPSIS</h2>
<pre><code>lshd [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>CAUTION! The information in this manpage may be invalid or outdated. For authorative</b> <b>information on lsh, please see it's Texinfo manual (see the</b> <i>SEE ALSO</i> <b>section).</b></p>
<p>lshd is a server for the SSH-2 (secsh) protocol.</p> <h2>OPTIONS</h2>
<dl> 
<dt>Miscellaneous options:</dt> 
 
<dt><b>-h</b>, <b>--host-key</b>=<i>Key</i> file</dt> 
<dd>Location of the server's private key.</dd> 
<dt><b>--interface</b>=<i>interface</i></dt> 
<dd>Listen on this network interface.</dd> 
<dt><b>-p</b>, <b>--port</b>=<i>Port</i></dt> 
<dd>Listen on this port.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print huge amounts of debug information</dd> 
<dt><b>--log-file</b>=<i>File</i> name</dt> 
<dd>Append messages to this file.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress all warnings and diagnostic messages</dd> 
<dt><b>--trace</b></dt> 
<dd>Detailed trace</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose diagnostic messages</dd> 
<dt>Algorithm selection:</dt> 

</dl>
<p><b>-c</b>, <b>--crypto</b>=<i>Algorithm</i></p>
<p><b>--hostkey-algorithm</b>=<i>Algorithm</i></p>
<dl> 
<dt><b>--list-algorithms</b></dt> 
<dd>List supported algorithms.</dd>
</dl>
<p><b>-m</b>, <b>--mac</b>=<i>Algorithm</i></p>
<dl> 
<dt><b>-z</b>, <b>--compression</b>[=<i>Algorithm</i>]</dt> 
<dd>Default is zlib.</dd> 
<dt><b>--banner-file</b>=<i>File</i> name</dt> 
<dd>Banner file to send before handshake.</dd> 
<dt>Keyexchange options:</dt> 
 
<dt><b>--dh-keyexchange</b></dt> 
<dd>Enable DH support (default).</dd> 
<dt><b>--no-dh-keyexchange</b></dt> 
<dd>Disable DH support.</dd> 
<dt><b>--no-srp-keyexchange</b></dt> 
<dd>Disable experimental SRP support (default).</dd> 
<dt><b>--srp-keyexchange</b></dt> 
<dd>Enable experimental SRP support.</dd> 
<dt>User authentication options:</dt> 
 
<dt><b>--kerberos-passwords</b></dt> 
<dd>Recognize kerberos passwords, using the helper program &quot;/usr/local/sbin/lsh-krb-checkpw&quot;. This option is experimental.</dd> 
<dt><b>--login-auth-mode</b></dt> 
<dd>Enable a telnet like mode (accept none-authentication and launch thelogin-shell, making it responsible for authenticating the user).</dd> 
<dt><b>--login-shell</b>=<i>Program</i></dt> 
<dd>Use this program as the login shell for all users. (Experimental)</dd> 
<dt><b>--no-kerberos-passwords</b></dt> 
<dd>Don't recognize kerberos passwords (default behaviour).</dd> 
<dt><b>--no-login-auth-mode</b></dt> 
<dd>Disable login-auth-mode (default).</dd> 
<dt><b>--no-password</b></dt> 
<dd>Disable password user authentication.</dd> 
<dt><b>--no-publickey</b></dt> 
<dd>Disable publickey user authentication.</dd> 
<dt><b>--no-root-login</b></dt> 
<dd>Don't allow root to login (default).</dd> 
<dt><b>--password</b></dt> 
<dd>Enable password user authentication (default).</dd> 
<dt><b>--password-helper</b>=<i>Program</i></dt> 
<dd>Use the named helper program for password verification. (Experimental).</dd> 
<dt><b>--publickey</b></dt> 
<dd>Enable publickey user authentication (default).</dd> 
<dt><b>--root-login</b></dt> 
<dd>Allow root to login.</dd> 
<dt>Offered services:</dt> 
 
<dt><b>--no-pty-support</b></dt> 
<dd>Disable pty allocation.</dd> 
<dt><b>--no-tcpip-forward</b></dt> 
<dd>Disable tcpip forwarding.</dd> 
<dt><b>--no-x11-forward</b></dt> 
<dd>Disable x11 forwarding.</dd> 
<dt><b>--pty-support</b></dt> 
<dd>Enable pty allocation (default).</dd> 
<dt><b>--subsystems</b>=<i>List</i> of subsystem names and programs</dt> 
<dd>For example `sftp=/usr/sbin/sftp-server,foosystem=/usr/bin/foo' (experimental).</dd> 
<dt><b>--tcpip-forward</b></dt> 
<dd>Enable tcpip forwarding (default).</dd> 
<dt><b>--x11-forward</b></dt> 
<dd>Enable x11 forwarding (default).</dd> 
<dt>Options controlling daemonic mode and related options:</dt> 
 
<dt><b>--daemonic</b></dt> 
<dd>Run in the background, redirect stdio to /dev/null, and chdir to /.</dd> 
<dt><b>--enable-core</b></dt> 
<dd>Dump core on fatal errors (disabled by default).</dd> 
<dt><b>--no-daemonic</b></dt> 
<dd>Run in the foreground, with messages to stderr (default).</dd> 
<dt><b>--no-pid-file</b></dt> 
<dd>Don't use any pid file. Default in non-daemonic mode.</dd> 
<dt><b>--no-syslog</b></dt> 
<dd>Don't use syslog (by default, syslog is used when running in daemonic mode).</dd> 
<dt><b>--pid-file</b>=<i>file</i> name</dt> 
<dd>Create a pid file. When running in daemonic mode, the default is /var/run/lshd.pid.</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print program version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p> <h2>FILES</h2>
<p>lshd doesn't use any traditional configuration file, but must have a random seed file and the server key. By default</p>
<p>/var/spool/lsh/yarrow-seed-file</p>
<p>is used as random seed file (see <b>ENVIRONMENT</b> for changing this) and</p>
<p>/etc/lsh_host_key</p>
<p>is the default key file.</p>
<p>/var/run/lshd.pid</p>
<p>is used to store the process id of the server by default.</p>
<p>Authorized keys are stored in the directory</p>
<p>$HOME/.lsh/authorized_keys_sha1/</p>
 <h2>DIAGNOSTICS</h2>
<p>Log messages are normally sent to <a href="/docs/linux/man/3-syslog/">syslog</a>(3) when running in daemonic mode.</p>
<p>See the <b>--verbose</b> , <b>--trace</b> and <b>--debug</b> options.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-lsh@gnu.org&gt;.</p>

 <h2>ENVIRONMENT</h2>
<p><b>LSH_YARROW_SEED_FILE</b> may be used to specify the random seed file.</p>
<p>lshd mimics OpenSSH behaviour with respect to <b>SSH_CLIENT</b> and <b>SSH_TTY</b> for processes it starts where applicable.</p>
 <h2>COPYING</h2>
<p>The lsh suite of programs is distributed under the GNU General Public License; see the COPYING and AUTHORS files in the source distribution for details.</p> <h2>AUTHOR</h2>
<p>The lsh program suite is written mainly by Niels Möller &lt;nisse@lysator.liu.se&gt;.</p>
<p>This man-page was originally written by J.H.M. Dassen (Ray) &lt;jdassen@wi.LeidenUniv.nl&gt;. It was modified and updated for lsh 2.0 by Pontus Freyhult &lt;pont_lsh@soua.net&gt;</p> <h2>SEE ALSO</h2>
<p><b>lsftp</b>(1), <b>lsh</b>(1), <b>lsh-authorize</b>(1), <b>lsh-keygen</b>(1), <b>lsh-make-seed</b>(1), <b>lsh-upgrade</b>(1), <b>lsh-upgrade-key</b>(1), <b>lsh-writekey</b>(1), <b>secsh</b>(5), <b><a href="/docs/linux/man/8-sftp-server/">sftp-server</a></b>(8), <b>syslogd</b>(8)</p>
<p>The full documentation for <b>lsh</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lsh</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lsh</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
