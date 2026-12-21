---
title: "run0(1)"
name: "run0"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run0/"
description: "run0 – Elevate privileges"
---

<p>run0 – Elevate privileges</p> <h2>SYNOPSIS</h2>
<pre><code>run0 [OPTIONS...] [COMMAND...]</code></pre><h2>DESCRIPTION</h2>
<p><b>run0</b> may be used to temporarily and interactively acquire elevated or different privileges. It serves a similar purpose as <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8), but operates differently in a couple of key areas:</p>

<p>•No execution or security context credentials are inherited from the caller into the invoked commands, as they are invoked from a fresh, isolated service forked off by the service manager.</p>

<p>•Authentication takes place via <b>polkit</b>[1], thus isolating the authentication prompt from the terminal (if possible).</p>

<p>•An independent pseudo-tty is allocated for the invoked command, detaching its lifecycle and isolating it for security.</p>

<p>•No SetUID/SetGID file access bit functionality is used for the implementation.</p>
<p>Altogether this should provide a safer and more robust alternative to the <b>sudo</b> mechanism, in particular in OS environments where SetUID/SetGID support is not available (for example by setting the <i>NoNewPrivileges=</i> variable in <b>systemd-system.conf</b>(5)).</p>
<p>Any session invoked via <b>run0</b> will run through the &quot;systemd-run0&quot; PAM stack.</p>
<p>Note that <b>run0</b> is implemented as an alternative multi-call invocation of <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1). That is, <b>run0</b> is a symbolic link to <b>systemd-run</b> executable file, and it behaves as <b>run0</b> if it is invoked through the symbolic link, otherwise behaves as <b>systemd-run</b>.</p>
<p>Note that TTY isolation as provided by the default value of the <b>--pty</b> option is a core feature of <b>run0</b>. Redirecting terminals must therefore be done with care, avoiding giving such control to untrusted programs.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--unit=</b></p>
<p>Use this unit name instead of an automatically generated one.</p><p>Added in version 256.</p> <p><b>--property=</b></p>
<p>Sets a property of the service unit that is created. This option takes an assignment in the same format as <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)'s <b>set-property</b> command.</p><p>Added in version 256.</p> <p><b>--description=</b></p>
<p>Provide a description for the service unit that is invoked. If not specified, the command itself will be used as a description. See <i>Description=</i> in <b>systemd.unit</b>(5).</p><p>Added in version 256.</p> <p><b>--slice=</b></p>
<p>Make the new .service unit part of the specified slice, instead of user.slice.</p><p>Added in version 256.</p> <p><b>--slice-inherit</b></p>
<p>Make the new .service unit part of the slice the <b>run0</b> itself has been invoked in. This option may be combined with <b>--slice=</b>, in which case the slice specified via <b>--slice=</b> is placed within the slice the <b>run0</b> command is invoked in.</p><p>Example: consider <b>run0</b> being invoked in the slice foo.slice, and the <b>--slice=</b> argument is bar. The unit will then be placed under foo-bar.slice.</p>
<p>Added in version 256.</p> <p><b>--user=</b>, <b>-u</b>, <b>--group=</b>, <b>-g</b></p>
<p>Switches to the specified user/group. If not specified defaults to &quot;root&quot;, unless <b>--area=</b> or <b>--empower</b> are used (see below), in which case this defaults to the invoking user.</p><p>Added in version 256.</p> <p><b>--nice=</b></p>
<p>Runs the invoked session with the specified nice level.</p><p>Added in version 256.</p> <p><b>--chdir=</b>, <b>-D</b></p>
<p>Runs the invoked session with the specified working directory. If not specified defaults to the client's current working directory if switching to the root user, or the target user's home directory otherwise.</p><p>Added in version 256.</p> <p><b>--via-shell</b></p>
<p>Invokes the target user's login shell and runs the specified command (if any) via it.</p><p>Added in version 258.</p> <p><b>-i</b></p>
<p>Shortcut for <b>--via-shell --chdir='~'</b>.</p><p>Added in version 258.</p> <p><b>--setenv=</b><b></b><i>NAME</i><b>[=</b><b></b><i>VALUE</i><b>]</b></p>
<p>Runs the invoked session with the specified environment variable set. This parameter may be used more than once to set multiple variables. When &quot;=&quot; and <i>VALUE</i> are omitted, the value of the variable with the same name in the invoking environment will be used.</p><p>Added in version 256.</p> <p><b>--background=</b><b></b><i>COLOR</i></p>
<p>Change the terminal background color to the specified ANSI color as long as the session lasts. If not specified, the background will be tinted in a reddish tone when operating as root, and in a yellowish tone when operating under another UID, as reminder of the changed privileges. The color specified should be an ANSI X3.64 SGR background color, i.e. strings such as &quot;40&quot;, &quot;41&quot;, ..., &quot;47&quot;, &quot;48;2;...&quot;, &quot;48;5;...&quot;. See <b>ANSI Escape Code (Wikipedia)</b>[2] for details. Set to an empty string to disable.</p><p>Example: &quot;--background=44&quot; for a blue background.</p>
<p>Added in version 256.</p> <p><b>--pty</b>, <b>--pty-late</b>, <b>--pipe</b></p>
<p>Request allocation of a pseudo TTY for the <b>run0</b> session (in case of <b>--pty</b> or <b>--pty-late</b>), or request passing the caller's STDIO file descriptors directly through (in case of <b>--pipe</b>). <b>--pty-late</b> is very similar to <b>--pty</b> but begins the TTY processing only once unit startup is complete, leaving input to any passwords/polkit agents until that time. If neither switch is specified, or if both <b>--pipe</b> and one of <b>--pty</b>/<b>--pty-late</b> are specified, the mode will be picked automatically: if standard input, standard output, and standard error output are all connected to a TTY then a pseudo TTY is allocated (in <b>--pty-late</b> mode unless <b>--no-ask-password</b> is specified in which case <b>--pty</b> is selected), otherwise the relevant file descriptors are passed through directly.</p><p>As mentioned above, TTY isolation as implemented by the default value of this option is crucial for security, so care must be taken when overriding it.</p>
<p><b>--pty</b> and <b>--pipe</b> were added in v257.</p>
<p><b>--pty-late</b> was added in v258.</p> <p><b>--shell-prompt-prefix=</b><b></b><i>STRING</i></p>
<p>Set a shell prompt prefix string. This ultimately controls the <i>$SHELL_PROMPT_PREFIX</i> environment variable for the invoked program, which is typically imported into the shell prompt. By default – if emojis are supported –, a superhero emoji is shown (🦸). This default may also be changed (or turned off) by passing the <i>$SYSTEMD_RUN_SHELL_PROMPT_PREFIX</i> environment variable to <i>run0</i>, see below. Set to an empty string to disable shell prompt prefixing.</p><p>Added in version 257.</p> <p><b>--lightweight=</b><b></b><i>BOOLEAN</i></p>
<p>Controls whether to activate the per-user service manager for the target user. By default (unset or set to <b>auto</b>), if the target user is &quot;root&quot; or a system user the per-user service manager is not activated as effect of the <b>run0</b> invocation, otherwise it is.</p><p>This ultimately controls the <i>$XDG_SESSION_CLASS</i> environment variable <b><a href="/docs/linux/man/8-pam_systemd/">pam_systemd</a></b>(8) respects.</p>
<p>Added in version 258.</p> <p><b>--area=</b><b></b><i>AREA</i></p>
<p>Controls the &quot;area&quot; of the target account to log into. Areas are secondary home directories within the primary home directory of the target user, i.e. logging into area &quot;foobar&quot; of an account translates to <i>$HOME</i> being set to ~/Areas/foobar on login.</p><p>If this option is used, the default user to transition to changes from root to the calling user's (but <b>--user=</b> takes precedence, see above). Or in other words, just specifying an area without a user is a mechanism to create a new session of the calling user, just with a different area.</p>
<p>This ultimately controls the <i>$XDG_AREA</i> environment variable <b><a href="/docs/linux/man/8-pam_systemd/">pam_systemd</a></b>(8) respects.</p>
<p>For details on the area concept see <b>pam_systemd_home</b>(8).</p>
<p>Added in version 258.</p> <p><b>--empower</b></p>
<p>If specified, run0 will elevate the privileges of the selected user (using <b>--user=</b>) or the current user if no user is explicitly selected. Currently this means we give the invoked process all available capabilities and add the &quot;empower&quot; group as a supplemental group (for which all polkit actions are allowed by default), but other privileges may be granted in the future as well when using this option.</p><p>Note that other (unprivileged) processes of the selected user will have privileges over the invoked process. Consider not using this option in an environment where there might be malicious processes running as the selected user.</p>
<p>Added in version 259.</p> <p><b>--same-root-dir</b></p>
<p>Execute the <b>run0</b> session in the same root directory that the <b>run0</b> command is executed in.</p><p>Added in version 259.</p> <p><b>--machine=</b></p>
<p>Execute operation in a local container. Specify a container name to connect to.</p><p>Added in version 256.</p> <p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p>All command line arguments after the first non-option argument become part of the command line of the launched process. If no command line is specified an interactive shell is invoked. The shell to invoke may be controlled through <b>--via-shell</b> - when specified the target user's shell is used - or <b>--setenv=SHELL=...</b>. By default, the <i>originating user's</i> shell is executed if operating locally, or /bin/sh when operating with <b>--machine=</b>.</p>
<p>Note that unlike <b>sudo</b>, <b>run0</b> always spawns shells with login shell semantics, regardless of <b>-i</b>.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned. If <b>run0</b> failed to start the session or the specified command fails, a non-zero return value will be returned.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>As with <b>systemd-run</b>, the session will inherit the system environment from the service manager. In addition, the following environment variables will be set:</p>
<p><i>$TERM</i></p>
<p>Copied from the <i>$TERM</i> of the caller. Can be overridden with <b>--setenv=</b></p><p>Added in version 256.</p> <p><i>$SUDO_USER</i></p>
<p>Set to the username of the originating user.</p><p>Added in version 256.</p> <p><i>$SUDO_UID</i></p>
<p>Set to the numeric UNIX user id of the originating user.</p><p>Added in version 256.</p> <p><i>$SUDO_GID</i></p>
<p>Set to the primary numeric UNIX group id of the originating session.</p><p>Added in version 256.</p> <p><i>$SHELL_PROMPT_PREFIX</i></p>
<p>By default, set to the superhero emoji (if supported), but may be overridden with the <i>$SYSTEMD_RUN_SHELL_PROMPT_PREFIX</i> environment variable (see below), or the <b>--shell-prompt-prefix=</b> switch (see above).</p><p>Added in version 257.</p> <p>The following variables may be passed to <b>run0</b>:</p>
<p><i>$SYSTEMD_RUN_SHELL_PROMPT_PREFIX</i></p>
<p>If set, overrides the default shell prompt prefix that <b>run0</b> sets for the invoked shell (the superhero emoji). Set to an empty string to disable shell prompt prefixing.</p><p>Added in version 257.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1), <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8), <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1), <b><a href="/docs/linux/man/8-pam_systemd/">pam_systemd</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>polkit</dd>
</dl>
<p>https://www.freedesktop.org/wiki/Software/polkit</p>
<dl> 
<dt> 2.</dt> 
<dd>ANSI Escape Code (Wikipedia)</dd>
</dl>
<p>https://en.wikipedia.org/wiki/ANSI_escape_code#SGR_(Select_Graphic_Rendition)_parameters</p>
