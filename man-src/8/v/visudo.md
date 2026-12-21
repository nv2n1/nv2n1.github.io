---
title: "visudo(8)"
name: "visudo"
section: "8"
letter: "v"
url: "/docs/linux/man/8-visudo/"
description: "visudo – edit the sudoers file"
---

<p><code>visudo</code> – edit the sudoers file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>visudo</code></td> <td>[<code>-chIOPqsV</code>] [[<code>-f</code>] <var>sudoers</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>visudo</code> edits the <i>sudoers</i> file in a safe fashion, analogous to <a href="/docs/linux/man/8-vipw/">vipw</a>(8). <code>visudo</code> locks the <i>sudoers</i> file against multiple simultaneous edits, performs basic validity checks, and checks for syntax errors before installing the edited file. If the <i>sudoers</i> file is currently being edited you will receive a message to try again later.</p>
<p>If the <i>sudoers</i> file does not exist, it will be created unless the editor exits without writing to the file.</p>
<p><code>visudo</code> parses the <i>sudoers</i> file after editing and will not save the changes if there is a syntax error. Upon finding an error, <code>visudo</code> will print a message stating the line number(s) where the error occurred and the user will receive the “What now?” prompt. At this point the user may enter ‘<code>e</code>’ to re-edit the <i>sudoers</i> file, ‘<code>x</code>’ to exit without saving the changes, or ‘<code>Q</code>’ to quit and save changes. The ‘<code>Q</code>’ option should be used with extreme caution because if <code>visudo</code> believes there to be a syntax error, so will <code>sudo</code>. If ‘<code>e</code>’ is typed to edit the <i>sudoers</i> file after a syntax error has been detected, the cursor will be placed on the line where the error occurred (if the editor supports this feature).</p>
<p>There are two <i>sudoers</i> settings that determine which editor <code>visudo</code> will run.</p>
<dl> 
<dt>editor</dt> 
<dd>A colon (‘<code>:</code>’) separated list of editors allowed to be used with <code>visudo</code>. <code>visudo</code> will choose the editor that matches the user's <code>SUDO_EDITOR</code>, <code>VISUAL</code>, or <code>EDITOR</code> environment variable if possible, or the first editor in the list that exists and is executable. <code>sudo</code> does not preserve the <code>SUDO_EDITOR</code>, <code>VISUAL</code>, or <code>EDITOR</code> environment variables unless they are present in the <i>env_keep</i> list or the <i>env_reset</i> option is disabled in the <i>sudoers</i> file. The default editor path is /usr/bin/editor which can be set at compile time via the <code>--with-editor</code> configure option.</dd> 
<dt>env_editor</dt> 
<dd>If set, <code>visudo</code> will use the value of the <code>SUDO_EDITOR</code>, <code>VISUAL</code>, or <code>EDITOR</code> environment variables before falling back on the default editor list. <code>visudo</code> is typically run as root so this option may allow a user with <code>visudo</code> privileges to run arbitrary commands as root without logging. An alternative is to place a colon-separated list of “safe” editors in the <i>editor</i> variable. <code>visudo</code> will then only use <code>SUDO_EDITOR</code>, <code>VISUAL</code>, or <code>EDITOR</code> if they match a value specified in <i>editor</i>. If the <i>env_reset</i> flag is enabled, the <code>SUDO_EDITOR</code>, <code>VISUAL</code>, and/or <code>EDITOR</code> environment variables must be present in the <i>env_keep</i> list for the <i>env_editor</i> flag to function when <code>visudo</code> is invoked via <code>sudo</code>. The default value is <i>on</i>, which can be set at compile time via the <code>--with-env-editor</code> configure option.</dd>
</dl>
<p>The options are as follows:</p>
<dl> 
<dt><code>-c</code>, <code>--check</code></dt> 
<dd>Enable <i>check-only</i> mode. The existing <i>sudoers</i> file (and any other files it includes) will be checked for syntax errors. If the path to the <i>sudoers</i> file was not specified, <code>visudo</code> will also check the file ownership and permissions (see the <code>-O</code> and <code>-P</code> options). A message will be printed to the standard output describing the status of <i>sudoers</i> unless the <code>-q</code> option was specified. If the check completes successfully, <code>visudo</code> will exit with a value of 0. If an error is encountered, <code>visudo</code> will exit with a value of 1.</dd> 
<dt><code>-f</code> <var>sudoers</var>, <code>--file</code>=<var>sudoers</var></dt> 
<dd>Specify an alternate <i>sudoers</i> file location, see below. As of version 1.8.27, the <i>sudoers</i> path can be specified without using the <code>-f</code> option.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Display a short help message to the standard output and exit.</dd> 
<dt><code>-I</code>, <code>--no-includes</code></dt> 
<dd>Disable the editing of include files unless there is a pre-existing syntax error. By default, <code>visudo</code> will edit the main <var>sudoers</var> file and any files included via <i>@include</i> or <i>#include</i> directives. Files included via <i>@includedir</i> or <i>#includedir</i> are never edited unless they contain a syntax error.</dd> 
<dt><code>-O</code>, <code>--owner</code></dt> 
<dd>Enforce the default ownership (user and group) of the <i>sudoers</i> file. In edit mode, the owner of the edited file will be set to the default. In check mode (<code>-c</code>), an error will be reported if the owner is incorrect. This option is enabled by default if the <i>sudoers</i> file was not specified.</dd> 
<dt><code>-P</code>, <code>--perms</code></dt> 
<dd>Enforce the default permissions (mode) of the <i>sudoers</i> file. In edit mode, the permissions of the edited file will be set to the default. In check mode (<code>-c</code>), an error will be reported if the file permissions are incorrect. This option is enabled by default if the <i>sudoers</i> file was not specified.</dd> 
<dt><code>-q</code>, <code>--quiet</code></dt> 
<dd>Enable <i>quiet</i> mode. In this mode details about syntax errors are not printed. This option is only useful when combined with the <code>-c</code> option.</dd> 
<dt><code>-s</code>, <code>--strict</code></dt> 
<dd>Enable <i>strict</i> checking of the <i>sudoers</i> file. If an alias is referenced but not actually defined or if there is a cycle in an alias, <code>visudo</code> will consider this a syntax error. It is not possible to differentiate between an alias and a host name or user name that consists solely of uppercase letters, digits, and the underscore (‘<code>_</code>’) character.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print the <code>visudo</code> and <i>sudoers</i> grammar versions and exit.</dd>
</dl>
<p>A <i>sudoers</i> file may be specified instead of the default, /etc/sudoers. The temporary file used is the specified <i>sudoers</i> file with “.tmp” appended to it. In <i>check-only</i> mode only, ‘<code>-</code>’ may be used to indicate that <i>sudoers</i> will be read from the standard input. Because the policy is evaluated in its entirety, it is not sufficient to check an individual <i>sudoers</i> include file for syntax errors.</p> <h3>Debugging and sudoers plugin arguments</h3>
<p><code>visudo</code> versions 1.8.4 and higher support a flexible debugging framework that is configured via <i>Debug</i> lines in the sudo.conf(5) file.</p>
<p>Starting with <code>sudo</code> 1.8.12, <code>visudo</code> will also parse the arguments to the <i>sudoers</i> plugin to override the default <i>sudoers</i> path name, user-ID, group-ID, and file mode. These arguments, if present, should be listed after the path to the plugin (i.e., after sudoers.so). Multiple arguments may be specified, separated by white space. For example:</p> <pre>Plugin sudoers_policy sudoers.so sudoers_mode=0400</pre> <p>The following arguments are supported:</p>
<dl> 
<dt>sudoers_file=pathname</dt> 
<dd>The <i>sudoers_file</i> argument can be used to override the default path to the <i>sudoers</i> file.</dd> 
<dt>sudoers_uid=user-ID</dt> 
<dd>The <i>sudoers_uid</i> argument can be used to override the default owner of the sudoers file. It should be specified as a numeric user-ID.</dd> 
<dt>sudoers_gid=group-ID</dt> 
<dd>The <i>sudoers_gid</i> argument can be used to override the default group of the sudoers file. It must be specified as a numeric group-ID (not a group name).</dd> 
<dt>sudoers_mode=mode</dt> 
<dd>The <i>sudoers_mode</i> argument can be used to override the default file mode for the sudoers file. It should be specified as an octal value.</dd>
</dl>
<p>For more information on configuring sudo.conf(5), refer to its manual.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables may be consulted depending on the value of the <i>editor</i> and <i>env_editor</i> <i>sudoers</i> settings:</p>
<dl> 
<dt><code>SUDO_EDITOR</code></dt> 
<dd>Invoked by <code>visudo</code> as the editor to use</dd> 
<dt><code>VISUAL</code></dt> 
<dd>Used by <code>visudo</code> if <code>SUDO_EDITOR</code> is not set</dd> 
<dt><code>EDITOR</code></dt> 
<dd>Used by <code>visudo</code> if neither <code>SUDO_EDITOR</code> nor <code>VISUAL</code> is set</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/sudo.conf</dt> 
<dd>Sudo front-end configuration</dd> 
<dt>/etc/sudoers</dt> 
<dd>List of who can run what</dd> 
<dt>/etc/sudoers.tmp</dt> 
<dd>Default temporary file used by visudo</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>In addition to reporting <i>sudoers</i> syntax errors, <code>visudo</code> may produce the following messages:</p>
<dl> 
<dt>sudoers file busy, try again later.</dt> 
<dd>Someone else is currently editing the <i>sudoers</i> file.</dd> 
<dt>/etc/sudoers: Permission denied</dt> 
<dd>You didn't run <code>visudo</code> as root.</dd> 
<dt>you do not exist in the passwd database</dt> 
<dd>Your user-ID does not appear in the system passwd database.</dd> 
<dt>Warning: {User,Runas,Host,Cmnd}_Alias referenced but not defined</dt> 
<dd>Either you are trying to use an undeclared {User,Runas,Host,Cmnd}_Alias or you have a user or host name listed that consists solely of uppercase letters, digits, and the underscore (‘<code>_</code>’) character. In the latter case, you can ignore the warnings (<code>sudo</code> will not complain). The message is prefixed with the path name of the <i>sudoers</i> file and the line number where the undefined alias was used. In <code>-s</code> (strict) mode these are errors, not warnings.</dd> 
<dt>Warning: unused {User,Runas,Host,Cmnd}_Alias</dt> 
<dd>The specified {User,Runas,Host,Cmnd}_Alias was defined but never used. The message is prefixed with the path name of the <i>sudoers</i> file and the line number where the unused alias was defined. You may wish to comment out or remove the unused alias.</dd> 
<dt>Warning: cycle in {User,Runas,Host,Cmnd}_Alias</dt> 
<dd>The specified {User,Runas,Host,Cmnd}_Alias includes a reference to itself, either directly or through an alias it includes. The message is prefixed with the path name of the <i>sudoers</i> file and the line number where the cycle was detected. This is only a warning unless <code>visudo</code> is run in <code>-s</code> (strict) mode as <code>sudo</code> will ignore cycles when parsing the <i>sudoers</i> file.</dd> 
<dt>ignoring editor backup file</dt> 
<dd>While processing a <i>@includedir</i> or <i>#includedir</i>, a file was found with a name that ends in ‘<code>~</code>’ or <i>.bak</i>. Such files are skipped by <code>sudo</code> and <code>visudo</code>.</dd> 
<dt>ignoring file name containing '.'</dt> 
<dd>While processing a <i>@includedir</i> or <i>#includedir</i>, a file was found with a name that contains a ‘<code>.</code>’ character. Such files are skipped by <code>sudo</code> and <code>visudo</code>.</dd> 
<dt>unknown defaults entry &quot;name&quot;</dt> 
<dd>The <i>sudoers</i> file contains a <i>Defaults</i> setting not recognized by <code>visudo</code>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-vi/">vi</a>(1), sudo.conf(5), <a href="/docs/linux/man/5-sudoers/">sudoers</a>(5), <a href="/docs/linux/man/8-sudo/">sudo</a>(8), <a href="/docs/linux/man/8-vipw/">vipw</a>(8)</p> <h2>AUTHORS</h2>
<p>Many people have worked on <code>sudo</code> over the years; this version consists of code written primarily by:</p>
<p>Todd C. Miller</p>
<p>See the CONTRIBUTORS.md file in the <code>sudo</code> distribution (https://www.sudo.ws/about/contributors/) for an exhaustive list of people who have contributed to <code>sudo</code>.</p> <h2>CAVEATS</h2>
<p>There is no easy way to prevent a user from gaining a root shell if the editor used by <code>visudo</code> allows shell escapes.</p> <h2>BUGS</h2>
<p>If you believe you have found a bug in <code>visudo</code>, you can either file a bug report in the sudo bug database, https://bugzilla.sudo.ws/, or open an issue at https://github.com/sudo-project/sudo/issues. If you would prefer to use email, messages may be sent to the sudo-workers mailing list, https://www.sudo.ws/mailman/listinfo/sudo-workers (public) or &lt;sudo@sudo.ws&gt; (private).</p>
<p>Please do not report security vulnerabilities through public GitHub issues, Bugzilla or mailing lists. Instead, report them via email to &lt;Todd.Miller@sudo.ws&gt;. You may encrypt your message with PGP if you would like, using the key found at https://www.sudo.ws/dist/PGPKEYS.</p> <h2>SUPPORT</h2>
<p>Limited free support is available via the sudo-users mailing list, see https://www.sudo.ws/mailman/listinfo/sudo-users to subscribe or search the archives.</p> <h2>DISCLAIMER</h2>
<p><code>visudo</code> is provided “AS IS” and any express or implied warranties, including, but not limited to, the implied warranties of merchantability and fitness for a particular purpose are disclaimed. See the LICENSE.md file distributed with <code>sudo</code> or https://www.sudo.ws/about/license/ for complete details.</p>
