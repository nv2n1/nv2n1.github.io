---
title: "kitten-@-run(1)"
name: "kitten---run"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten---run/"
description: "kitten-@-run – Run a program on the computer in which kitty is running and get the output"
---

<p>kitten-@-run - Run a program on the computer in which kitty is running and get the output</p> <h2>Usage</h2>
<table> <tr> <td><code>kitten @ run CMD ...</code></td> <td></td> </tr>
</table> <h2>Description</h2>
<p>Run the specified program on the computer in which kitty is running. When STDIN is not a TTY it is forwarded to the program as its STDIN. STDOUT and STDERR from the the program are forwarded here. The exit status of this invocation will be the exit status of the executed program. If you wish to just run a program without waiting for a response, use @ launch --type=background instead.</p> <h2>Options</h2>
<dl> 
<dt><b>--env</b></dt> 
<dd>Environment variables to set in the child process. Can be specified multiple times to set different environment variables. Syntax: name=value. Using name= will set to empty string and just name will remove the environment variable.</dd> 
<dt><b>--allow-remote-control</b><i> [=no]</i></dt> 
<dd>The executed program will have privileges to run remote control commands in kitty.</dd> 
<dt><b>--remote-control-password</b></dt> 
<dd>Restrict the actions remote control is allowed to take. This works like <b>remote_control_password. You can specify a password and list of actions just as for</b> <b>remote_control_password. For example::</b>  <p> <br/> --remote-control-password '&quot;my passphrase&quot; get-* set-colors'</p> <p>This password will be in effect for this window only. Note that any passwords you have defined for <b>remote_control_password in</b> <i>kitty.conf are also in effect. You can override them by using the same password here. You can also disable all</i> <b>remote_control_password global passwords for this window, by using::</b></p>  <p> <br/> --remote-control-password '!'</p> <p>This option only takes effect if <b>--allow-remote-control is also specified. Can be specified multiple times to create multiple passwords. This option was added to kitty in version 0.26.0</b></p> </dd> 
<dt><b>--help, -h</b><i> [=no]</i></dt> 
<dd>Show help for this command</dd>
</dl> <h2>Global options</h2>
<dl> 
<dt><b>--to</b></dt> 
<dd>An address for the kitty instance to control. Corresponds to the address given to the kitty instance via the <b>--listen-on option or the</b> <b>listen_on setting in</b> <i>kitty.conf. If not specified, the environment variable</i> <b>KITTY_LISTEN_ON is checked. If that is also not found, messages are sent to the controlling terminal for this process, i.e. they will only work if this process is run within a kitty window.</b></dd> 
<dt><b>--password</b></dt> 
<dd>A password to use when contacting kitty. This will cause kitty to ask the user for permission to perform the specified action, unless the password has been accepted before or is pre-configured in <i>kitty.conf. To use a blank password specify</i> <b>--use-password as always.</b></dd> 
<dt><b>--password-file</b><i> [=rc-pass]</i></dt> 
<dd>A file from which to read the password. Trailing whitespace is ignored. Relative paths are resolved from the kitty configuration directory. Use - to read from STDIN. Use fd:num to read from the file descriptor num. Used if no <b>--password is supplied. Defaults to checking for the</b> <i>rc-pass file in the kitty configuration directory.</i></dd> 
<dt><b>--password-env</b><i> [=KITTY_RC_PASSWORD]</i></dt> 
<dd>The name of an environment variable to read the password from. Used if no <b>--password-file is supplied. Defaults to checking the environment variable</b> <b>KITTY_RC_PASSWORD.</b></dd> 
<dt><b>--use-password</b><i> [=if-available]</i></dt> 
<dd>If no password is available, kitty will usually just send the remote control command without a password. This option can be used to force it to always or never use the supplied password. If set to always and no password is provided, the blank password is used. <p>Choices: if-available, always, never</p> </dd>
</dl>
