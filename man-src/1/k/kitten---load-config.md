---
title: "kitten-@-load-config(1)"
name: "kitten---load-config"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten---load-config/"
description: "kitten-@-load-config – (Re)load a config file"
---

<p>kitten-@-load-config - (Re)load a config file</p> <h2>Usage</h2>
<table> <tr> <td><code>kitten @ load-config CONF_FILE ...</code></td> <td></td> </tr>
</table> <h2>Description</h2>
<p>(Re)load the specified kitty.conf config files(s). If no files are specified the previously specified config file is reloaded. Note that the specified paths must exist and be readable by the kitty process on the computer that process is running on. Relative paths are resolved with respect to the kitty config directory on the computer running kitty.</p> <h2>Options</h2>
<dl> 
<dt><b>--ignore-overrides</b><i> [=no]</i></dt> 
<dd>By default, any config overrides previously specified at the kitty invocation command line or a previous load-config-file command are respected. Use this option to have them ignored instead.</dd> 
<dt><b>--override, -o</b></dt> 
<dd>Override individual configuration options, can be specified multiple times. Syntax: name=value. For example: <b>-o font_size=20</b></dd> 
<dt><b>--no-response</b><i> [=no]</i></dt> 
<dd>Don't wait for a response indicating the success of the action. Note that using this option means that you will not be notified of failures.</dd> 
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
