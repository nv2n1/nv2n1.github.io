---

title: "shellinaboxd(1)"
name: "shellinaboxd"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shellinaboxd/"
description: "shellinaboxd – publish command line shell through AJAX interface"
---

<p>shellinaboxd – publish command line shell through AJAX interface</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>shellinaboxd</b></dt> 
<dd>[ <b>-b</b> | <b>--background</b>[<b>=</b><i>pidfile</i>] ] [ <b>-c</b> | <b>--cert=</b><i>certdir</i> ] [ <b>--cert-fd=</b><i>fd</i> ] [ <b>--css=</b><i>filename</i> ] [ <b>--cgi</b>[<b>=</b><i>portrange</i>] ] [ <b>-d</b> | <b>--debug</b> ] [ <b>-f</b> | <b>--static-file=</b><i>url</i>:<i>file</i> ] [ <b>-g</b> | <b>--group=</b><i>gid</i> ] [ <b>-h</b> | <b>--help</b> ] [ <b>--linkify</b>=[<b>none</b>|<b>normal</b>|<b>aggressive</b>] ] [ <b>--localhost-only</b> ] [ <b>--no-beep</b> ] [ <b>-n</b> | <b>--numeric</b> ] [ <b>--pidfile=</b><i>pidfile</i> ] [ <b>-p</b> | <b>--port=</b><i>port</i> ] [ <b>-s</b> | <b>--service=</b><i>service</i> ] [ <b>-t</b> | <b>--disable-ssl</b> ] [ <b>--disable-ssl-menu</b> ] [ <b>-q</b> | <b>--quiet</b> ] [ <b>-u</b> | <b>--user=</b><i>uid</i> ] [ <b>--user-css=</b><i>styles</i> ] [ <b>-v</b> | <b>--verbose</b> ] [ <b>--version</b> ]</dd>
</dl><h2>DESCRIPTION</h2>
<p>The <b>shellinaboxd</b> daemon implements a webserver that listens on the specified <i>port</i>. The web server publishes one or more <i>services</i> that will be displayed in a VT100 emulator implemented as an AJAX web application. By default, the port is 4200 and the default service URL is <i>http://localhost:4200/</i>.</p>
<p>If no particular <i>service</i> was requested, the server launches <b>/bin/login</b> querying the user for their username and password. It then starts the user's default login shell.</p>
<p>Any modern JavaScript and CSS enabled browser will be able to access the published <i>service</i> without requiring additional plugins.</p> <h2>OPTIONS</h2>
<p>The following command line parameters control the operation of the daemon:</p>
<dl> 
<dt><b>-b</b> | <b>--background</b>[<b>=</b><i>pidfile</i>]</dt> 
<dd>Launch <b>shellinaboxd</b> as a background daemon process. Optionally, write the process id to <i>pidfile</i>.</dd> 
<dt><b>-c</b> | <b>--cert=</b><i>certdir</i></dt> 
<dd>If built with SSL/TLS support enabled, the daemon will look in <i>certdir</i> for any certificates. If unspecified, this defaults to the current working directory. <p>If the browser negotiated a <b>Server Name Identification</b> the daemon will look for a matching <i>certificate-<b><i>SERVERNAME</i></b>.pem</i> file. This allows for virtual hosting of multiple server names on the same IP address and port.</p> <p>If no <b>SNI</b> handshake took place, it falls back on using the certificate in the <i>certificate.pem</i> file.</p> <p>The administrator should make sure that there are matching certificates for each of the virtual hosts on this server, and that there is a generic <i>certificate.pem</i> file.</p> <p>If no suitable certificate is installed, <b>shellinaboxd</b> will attempt to invoke <b>/usr/bin/openssl</b> and create a new self-signed certificate. This only succeeds if, after dropping privileges, <b>shellinaboxd</b> has write permissions for <i>certdir</i>.</p> <p>Most browsers show a warning message when encountering a self-signed certificate and then allow the user the option of accepting the certificate. Due to this usability problem, and due to the perceived security implications, the use of auto-generated self-signed certificates is intended for testing or in intranet deployments, only.</p> </dd> 
<dt><b>--cert-fd=</b><i>fd</i></dt> 
<dd>Instead of providing a <b>--cert</b> directory, it is also possible to provide a filedescriptor <i>fd</i> where the certificate and key can be retrieved. While this option disables <b>SNI</b> support, it does offer an alternative solution for securely providing the private key data to the daemon.</dd> 
<dt><b>--css=</b><i>filename</i></dt> 
<dd>Sometimes, it is not necessary to replace the entire style sheet using the <b>--static-file</b> option. But instead a small incremental change should be made to the visual appearance of the terminal. The <b>--css</b> option provides a means to append additional style rules to the end of the default <b>styles.css</b> sheet. More than one <b>--css</b> option can be given on the same command line.</dd> 
<dt><b>--cgi</b>[<b>=</b><i>portrange</i>]</dt> 
<dd>Instead of running <b>shellinaboxd</b> as a permanent process, it can be demand-loaded as a CGI web server extension. When doing so, it will spawn a server that lives for the duration of the user's session. If an optional <i>portrange</i> of the form <b>MINPORT-MAXPORT</b> has been provided, the server limits itself to these port numbers. They should be configured to pass through the firewall. <p>The <b>--cgi</b> option is mutually exclusive with the <b>--background</b>, <b>--pidfile</b> and <b>--port</b> options.</p> <p>In order to be useful as a CGI script, the <b>shellinaboxd</b> binary probably will have to be made <b>setuid-root</b>. This is currently a discouraged configuration. Use with care.</p> </dd> 
<dt><b>-d</b> | <b>--debug</b></dt> 
<dd>Enables debugging mode, resulting in lots of log messages on <i>stderr</i>. This option is mutually exclusive with <b>--quiet</b> and <b>--verbose</b>.</dd> 
<dt><b>-f</b> | <b>--static-file=</b><i>url</i>:<i>file</i></dt> 
<dd>The daemon serves various built-in resources from URLs underneath the <i>service</i> mount points. One or more <b>--static-file</b> options allow for overriding these resources with customized externally provided <i>files</i>. The <i>url</i> can either be an absolute or a relative path. In the former case, it overrides exactly one built-in resource for one specific <i>service</i>, whereas in the latter case it overrides resources for each defined <i>service</i>. <p>The following resources are available for customization:</p> </dd>
</dl> <dl> 
<dt><b>beep.wav</b></dt> 
<dd>audio sample that gets played whenever the terminal BEL is sounded.</dd> 
<dt><b>favicon.ico</b></dt> 
<dd>favicon image file that is displayed in the browser's navigation bar.</dd> 
<dt><b>ShellInABox.js</b></dt> 
<dd>JavaScript file implementing the AJAX terminal emulator.</dd> 
<dt><b>styles.css</b></dt> 
<dd>CSS style file that controls the visual appearance of the terminal.</dd> 
<dt><b>print-styles.css</b></dt> 
<dd>CSS style file that controls the visual appearance of printed pages when using the VT100 transparent printing feature.</dd>
</dl>
<p>It is not recommended to override the root HTML page for a particular <i>service</i>. Instead, move the service to an anonymous URL and serve a <i>static-file</i> that references the <i>service</i> in an <i>&lt;iframe&gt;</i>.</p>
<p>Instead of a <i>file</i>, it is possible to provide the name of a directory. This turns <b>shellinaboxd</b> into a simple web server that publishes all of the files in that particular directory. This option can be helpful when publishing a more complex root HTML page.</p> <dl> 
<dt><b>-g</b> | <b>--group=</b><i>gid</i></dt> 
<dd>When started as <b>root</b>, the server drops most privileges at start up. Unless overridden by the <b>--group</b> option, it switches to <b>nogroup</b>. <p>When already running as an unprivileged user, group changes are not possible.</p> <p>If running with SSL/TLS support enabled, the certificates must be accessible to the unprivileged user and/or group that the daemon runs as.</p> </dd> 
<dt><b>-h</b> | <b>--help</b></dt> 
<dd>Display a brief usage message showing the valid command line parameters.</dd> 
<dt><b>--linkify</b>=[<b>none</b>|<b>normal</b>|<b>aggressive</b>]</dt> 
<dd>the daemon attempts to recognize URLs in the terminal output and makes them clickable. This is not necessarily a fool-proof process and both false negatives and false positives are possible. By default, only URLs starting with a well known protocol of <b>http://</b>, <b>https://</b>, <b>ftp://</b>, or <b>mailto:</b> are recognized. In <b>aggressive</b> mode, anything that looks like a hostname, URL or e-mail address is recognized, even if not preceded by a protocol.</dd> 
<dt><b>--localhost-only</b></dt> 
<dd>Normally, <b>shellinaboxd</b> listens on all available network interfaces. When operating behind a reverse-proxy that is not always desirable. This command line option tells the daemon to only listen on the loopback interface.</dd> 
<dt><b>--no-beep</b></dt> 
<dd>not only are audible signals undesired in some working environments, but browser support for media playback is often buggy, too. Setting this option suppresses all audio playback and enables the visual bell by default.</dd> 
<dt><b>-n</b> | <b>--numeric</b></dt> 
<dd>When running in <b>--verbose</b> mode, the daemon prints an <i>Apache</i>-style log file to <i>stderr</i>. By default, host names of peers get resolved before logging them. As DNS look-ups can be expensive, it is possible to request logging of numeric IP addresses, instead.</dd> 
<dt><b>--pidfile=</b><i>pidfile</i></dt> 
<dd>The <b>shellinaboxd</b> daemon can be configured to store its process identifier in <i>pidfile</i>.</dd> 
<dt><b>-p</b> | <b>--port=</b><i>port</i></dt> 
<dd>Unless overridden by this option, the web server listens on port 4200 for incoming HTTP and HTTPS requests. <p><b>shellinaboxd</b> can distinguish between SSL/TLS requests and unencrypted requests. It also knows how to negotiate <b>Server Name</b> <b>Identification</b>, allowing the use of a single port for all types of requests even when virtual hosting.</p> </dd> 
<dt><b>-s</b> | <b>--service=</b><i>service</i></dt> 
<dd>One or more services can be registered on different URL paths: <br/> <i>SERVICE</i> := &lt;url-path&gt; ':' <i>APPLICATION</i> <br/> <p>There is a pre-defined <i>application</i>, 'LOGIN', which causes the daemon to invoke <b>/bin/login</b> requesting the user's name and password, and starting his login shell. This is the default option for the <b>root</b> user, if no <b>--service</b> was defined. Starting <b>/bin/login</b> requires <b>root</b> privileges.</p> <p>There is another pre-defined <i>application</i>, 'SSH'. Instead of invoking <b>/bin/login</b>, it calls <b>ssh</b>. This is the default option for unprivileged users, if no <b>--service</b> was defined. This operation is available to both privileged and regular users. If the optional <i>host</i> parameter is omitted, <b>shellinaboxd</b> connects to <b>localhost</b>.</p> <p>Alternatively, an <i>application</i> can be specified by providing a <i>user</i> description, a working directory, and a command line: <br/> <i>APPLICATION</i> := 'LOGIN' | 'SSH' [ ':' &lt;host&gt; ] | <i>USER</i> ':' <i>CWD</i> ':' <i>CMD</i></p> <p> <br/> The keyword 'AUTH' indicates that the <i>user</i> information should be requested interactively, instead of being provided as part of the <i>service</i> description: <br/> <i>USER</i> := 'AUTH' | &lt;username&gt; ':' &lt;groupname&gt;</p> <p>The working directory can either be given as an absolute path, or it can be the user's home directory: <br/> <i>CWD</i> := 'HOME' : &lt;dir&gt;</p> <p>The command that <b>shellinaboxd</b> executes can either be specified as the 'SHELL' keyword, denoting the user's default login shell, or an arbitrary command line: <br/> <i>CMD</i> := 'SHELL' : &lt;cmdline&gt;</p> <p>The &lt;cmdline&gt; supports expansion of variables of the form ${VAR}. Supported variables are:</p> </dd>
</dl> <dl> 
<dt><b>${columns}</b></dt> 
<dd>number of columns.</dd> 
<dt><b>${gid}</b></dt> 
<dd>numeric group id.</dd> 
<dt><b>${group}</b></dt> 
<dd>group name.</dd> 
<dt><b>${home}</b></dt> 
<dd>home directory.</dd> 
<dt><b>${lines}</b></dt> 
<dd>number of rows.</dd> 
<dt><b>${peer}</b></dt> 
<dd>name of remote peer.</dd> 
<dt><b>${realip}</b></dt> 
<dd>value of HTTP header field 'X-Real-IP'.</dd> 
<dt><b>${uid}</b></dt> 
<dd>numeric user id.</dd> 
<dt><b>${url}</b></dt> 
<dd>the URL that serves the terminal session.</dd> 
<dt><b>${user}</b></dt> 
<dd>user name.</dd>
</dl>
<p>Other than the environment variables of <b>$TERM</b>, <b>$COLUMNS,</b> <b>$LINES,</b> <b>$SHELLINABOX_PEERNAME,</b> <b>$SHELLINABOX_REALIP</b> and <b>$SHELLINABOX_URL,</b> services can have environment variables passed to them, by preceding the &lt;cmdline&gt; with space separated variable assignments of the form <i>KEY</i>=<i>VALUE</i>.</p>
<p>The &lt;cmdline&gt; supports single and double quotes, as well as backslashes for escaping characters in the familiar fashion.</p>
<p>Please note that when invoking <b>shellinaboxd</b> from a command line shell, additional quoting might be required to prevent the shell from expanding the variables prior to passing them to the daemon.</p>
<p>If no explicit <b>--service</b> has been requested, <b>shellinaboxd</b> defaults to attaching the default service to the root directory of the web server. For <b>root</b>, this is <b>/bin/login</b>, and for unprivileged users, this is <b>ssh localhost</b>. This is equivalent to saying <b>--service=/:LOGIN</b>, or <b>--service=/:SSH</b>, respectively.</p>
<p>Please note that for SSH service to work properly, we need a running ssh server on local system with enabled password authentication. If we are using &lt;host&gt; parameter, same conditions must be true on that remote system.</p>
 <dl> 
<dt><b>-t</b> | <b>--disable-ssl</b></dt> 
<dd>By default, <b>shellinaboxd</b> redirectes all incoming HTTP requests to their equivalent HTTPS URLs. If promoting of connections to encrypted SSL/TLS sessions is undesired, this behavior can be disabled. <p>This option is also useful during testing or for deployment in trusted intranets, if SSL certificates are unavailable.</p> </dd> 
<dt><b>--disable-ssl-menu</b></dt> 
<dd>If the user should not be able to switch between HTTP and HTTPS modes, this choice can be removed from the context menu. The user can still make this choice by directly going to the appropriate URL.</dd> 
<dt><b>-q</b> | <b>--quiet</b></dt> 
<dd>Suppresses all messages to <i>stderr</i>. This option is mutually exclusive with <b>--debug</b> and <b>--verbose</b>.</dd> 
<dt><b>-u</b> | <b>--user=</b><i>uid</i></dt> 
<dd>If started as <b>root</b>, the server drops privileges by changing to <b>nobody</b>, unless the <i>uid</i> has been overridden by this option. <p>For more details, refer to the description of the <b>--group</b> option.</p> </dd> 
<dt><b>--user-css=</b><i>styles</i></dt> 
<dd>The visual appearance of the terminal emulator can be customized through user-selectable style sheets. These style sheets will show up as options in the right-click context menu of the terminal emulator. <p>Styles sheet make up either independently selectable on/off options, or multiple style sheets can be grouped together. When forming a group, only one member of the group can be active at any given time. This is used for multiple-choice options.</p> <p>Multiple independent groups are separated by semicolons: <br/> <i>STYLES</i> := <i>GROUP</i> { ';' <i>GROUP</i> }*</p> <p>The members of a group are separated by commas: <br/> <i>GROUP</i> := <i>OPTION</i> { ',' OPTION }*</p> <p>Groups with exactly one member are used for options that can be independently turned on and off.</p> <p>Options include a human readable label that will be shown in the context menu, followed by the name of the CSS file. They also must include an indicator showing whether the option should initially be turned on or turned off. Within a group, exactly one option should be turned on: <br/> <i>OPTION</i> := &lt;label&gt; ':' [ '-' | '+' ] &lt;css-file&gt;</p> <p>The user's selection of options will be persisted in a cookie. This means, the default settings of options as passed on the command line only takes effect the very first time the user visits the terminal emulator in his browser. On all subsequent visits, the user's preferences take precedence.</p> </dd> 
<dt><b>--user-css-dir=</b><i>directory</i></dt> 
<dd>The directory <i>directory</i> is scanned for files ending '.css', which are added to the list of user-selectable style sheet options. Filenames are of the form: <br/> &lt;ID&gt; ( '+' | '_' ) &lt;option name&gt; '.css' <br/> <p>Any options with identical IDs will be put into the same option group. Options that should be turned on by default should use the '+' delimiter and any others '_'. The characters ':', ',', and ';' are invalid within option names.</p> </dd> 
<dt><b>-v</b> | <b>--verbose</b></dt> 
<dd>Enables logging of <i>Apache</i>-style log file to <i>stderr</i>. This option is mutually exclusive with <b>--debug</b> and <b>--quiet</b>.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the version number of the binary and exits.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>There are no configuration files or permanent settings for <b>shellinaboxd</b>.</p>
<p>A small number of run-time configuration options are available from a context menu that becomes available when clicking the right mouse button. These options get persisted in a browser cookie.</p>
<p>Many sites already have a web server running and would like to integrate <b>shellinaboxd</b> into their existing site. This is most commonly done by means of a reverse-proxy entry for the main web server. For <i>Apache</i> this would require adding an option such as: <br/> <br/> &lt;Location /shell&gt; <br/> ProxyPass http://localhost:4200/ <br/> Order allow,deny <br/> Allow from all <br/> &lt;/Location&gt; <br/>
</p>
<p>If you are using a different web server, refer to that server's documentation on how to configure reverse proxy operations.</p>
<p>When using a reverse proxy, the <b>--localhost-only</b> option would normally be enabled as well. In addition, the <b>--disable-ssl</b> might also be considered depending on the exact configuration details of the reverse proxy.</p> <h2>EXAMPLES</h2>
<dl> 
<dt><b>shellinaboxd</b></dt> 
<dd>Attaches a web-enabled login shell to <i>https://localhost:4200/</i>. If the user connected without SSL, the session will automatically be promoted. Unless SSL certificates can be found in the current directory, the daemon will automatically generate suitable self-signed certificates. If the command was invoked by a non-<b>root</b> user, the daemon uses <b>ssh</b> instead of <b>/bin/login</b> for the session.</dd> 
<dt><b>shellinaboxd -t</b></dt> 
<dd>Attaches a web-enabled login shell to <i>http://localhost:4200/</i> with SSL/TLS support disabled.</dd> 
<dt><b>shellinaboxd -t -f beep.wav:/dev/null</b></dt> 
<dd>Runs all services with the audible-bell permanently disabled.</dd> 
<dt><b>shellinaboxd -s /:SSH:example.org</b></dt> 
<dd>The terminal connects to a <b>ssh</b> session on <i>example.org</i>.</dd> 
<dt><b>shellinaboxd -t -s /:AUTH:HOME:/bin/bash</b></dt> 
<dd>Interactively request the user's name and password prior to launching a Bourne shell. This command can be run by unprivileged users. But if doing so, it only allows this particular user to log in.</dd> 
<dt><b>shellinaboxd -c certificates -u shellinabox -g shellinabox</b></dt> 
<dd>If the <b>certificates</b> directory exists and is writable by the <b>shellinabox</b> user and group, self-signed SSL certificates will be generated in this directory. This might require creating an appropriately named user first. Running this command as <b>root</b> allows any user on the system to log in at <b>http://localhost:4200/</b>. Sessions will automatically be promoted to SSL/TLS.</dd> 
<dt><b>shellinaboxd -t -s /:LOGIN -s /who:nobody:nogroup:/:w</b></dt> 
<dd>In addition to the login shell at <i>http://localhost:4200</i>, show a list of currently logged in users when accessing <i>http://localhost:4200/who</i>. This command must be run as <b>root</b> in order to be able to change to <b>nobody:nogroup</b> as requested by the service description.</dd> 
<dt><b>shellinaboxd -t -s '/:root:root:/:wy60 -c /bin/login'</b></dt> 
<dd>Instead of the standard <b>ANSI/VT100</b> terminal, publish a <b>Wyse 60(Tm)</b> terminal. Again, this command should be run as <b>root</b>.</dd> 
<dt><b>shellinaboxd --css white-on-black.css</b></dt> 
<dd>Loads the <b>white-on-black.css</b> style sheet from the current directory and appends it to the built-in <b>styles.css</b> sheet. This causes the terminal to always render white text on a black background.</dd> 
<dt><b>shellinaboxd --user-css Normal:+black-on-white.css,Reverse:-white-on-black.css</b></dt> 
<dd>Allow the user to select whether they want text to be rendered normally or in reverse video. This command line option adds a new entry to the right-click context menu.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>The daemon returns a non-zero exit code in case of failure. With the exception of a small number of common error cases that are handled explicitly, most errors result in printing a <i>&quot;Check failed&quot;</i> message. This does not typically indicate a bug in the program but is instead its normal way of reporting errors.</p>
<p>Common failure conditions are reusing a port that is already in use, lack of sufficient privileges to run a service, failure to find SSL/TLS certificates, and failure to write newly generated certificates to the certification directory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1), <b><a href="/docs/linux/man/1-last/">last</a></b>(1), <b><a href="/docs/linux/man/1-login/">login</a></b>(1), <b><a href="/docs/linux/man/1-sh/">sh</a></b>(1), <b><a href="/docs/linux/man/5-shells/">shells</a></b>(5), <b>openssl</b>(1SSL), <b><a href="/docs/linux/man/1-w/">w</a></b>(1), <b>wy60</b>(1), <b><a href="/docs/linux/man/1-xterm/">xterm</a></b>(1).</p> <h2>SECURITY</h2>
<p>The daemon uses privilege separation techniques to allow it to drop privileges early. It is aware of setuid flags and restricts some operations when launched as a setuid application.</p>
<p>Despite these safety features, a bug could conceivably lead to a determined attacker gaining elevated privileges. It is therefore strongly discouraged to set the setuid flag on the binary.</p>
<p>The expected deployment would be from a system <i>rc</i> script launched by <b>/sbin/init</b>. For extra security, the <b>--group</b> and <b>--user</b> options should be used to change to a dedicated user.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2010 by Markus Gutschke &lt;<i>markus@shellinabox.com</i>&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA 02111-1307 USA</p>
<p>In addition to these license terms, the author grants the following additional rights:</p>
<p>If you modify this program, or any covered work, by linking or combining it with the OpenSSL project's OpenSSL library (or a modified version of that library), containing parts covered by the terms of the OpenSSL or SSLeay licenses, the author grants you additional permission to convey the resulting work. Corresponding Source for a non-source form of such a combination shall include the source code for the parts of OpenSSL used as well as that of the covered work.</p>
<p>You may at your option choose to remove this additional permission from the work, or from any part of it.</p>
<p>If you would like to negotiate different licensing terms that are compatible for integration with other projects, please contact the author.</p>
<p>If the OpenSSL system libraries can be found at run-time, they will be invoked by <b>shellinaboxd</b> to provide SSL/TLS support. The OpenSSL and SSLeay licenses require the following notices:</p>
<p>This product includes software developed by the OpenSSL Project for use in the OpenSSL Toolkit. (http://www.openssl.org/)</p>
<p>This product includes cryptographic software written by Eric Young (eay@cryptsoft.com)</p> <h2>BUGS</h2>
<p>Due to browser limitations, some features might not be available to users of all browers.</p>
<p>Konqueror does not allow for reliable interception of <i>CTRL</i> keys. If you press a key together with the <i>CTRL</i> modifier, it continues performing the browser's predefined behavior for this particular key combination. In most cases, it also fails to report the correct key to the terminal emulator. As a work-around, pressing both the <i>CTRL</i> and the <i>WINDOWS</i> key sometimes works.</p>
<p>Some browsers, most notably IE on Windows, disallow interception of <i>ALT</i> keys and always interpret these keys as menu accelerators. As a work-around, many UNIX applications allow pressing <i>ESC</i>, instead of <i>ALT</i>.</p>
<p>When using non-US keyboard layouts, some browser do not allow for reliably determining shifted <i>ALT</i> keys. Please report these cases if they turn out to be a problem, as work-arounds might be possible.</p>
<p>Access to the native clipboard is typically not possible. Instead, an internal clipboard accessible from the right-button context menu is used for all but IE.</p>
<p>Some browsers restrict the number of concurrent connections to a server. This restricts how many AJAX terminals can be opened simultaneously. If this becomes a problem, users can typically reconfigure their browsers to raise the limit.</p>
<p>There have been reports of the VLC plugin on Linux/x86_64 crashing Firefox when the browser page gets reloaded. Setting the <b>--no-beep</b> option eliminates all references to VLC and thus appears to work around this crash.</p>
