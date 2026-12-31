---

title: "vlock(1)"
name: "vlock"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vlock/"
description: "vlock – Virtual Console lock program"
---

<p>vlock – Virtual Console lock program</p> <h2>SYNOPSIS</h2>
<p>vlock [ -hv ]</p><p>vlock [ -acns ] [ -t &lt;timeout&gt; ] [ plugins... ]</p><h2>DESCRIPTION</h2>
<p><b>vlock</b> is a program to lock one or more sessions on the Linux console. This is especially useful for Linux machines which have multiple users with access to the console. One user may lock his or her session(s) while still allowing other users to use the system on other virtual consoles. If desired, the entire console may be locked and virtual console switching disabled.</p>
<p>By default, only the current VC (virtual console) is locked. With the <b>-a,--all</b> option all VCs are locked. The locked VCs cannot be unlocked without the invoker's password or the root password. The root password will always be able to unlock any or all sessions, unless disabled at compile time.</p>
<p>Please note that it is entirely possible to completely lock yourself out of the console with the <b>-a,--all</b> option if you cannot remember your password! Unless you are able to kill vlock by logging in remotely via a serial terminal or network, a hard reset is the only method of ``unlocking'' the display.</p>
<p>When locking the entire console display it is sometimes still possible to kill vlock using the Secure Access Key (SAK) or other commands that are available through the SysRq mechanism. When the <b>-s,--disable-sysrq</b> and <b>-a,--all</b> options are given the SysRq mechanism is disabled while vlock is running. See /usr/src/linux/Documentation/sysrq.txt for more details.</p>
<p>The options <b>-s,--disable-sysrq</b>, and <b>-t,--timeout</b> only work if vlock is compiled with plugin support. See the PLUGINS section for more information.</p> <h2>OPTIONS</h2>
<p><b>-a,--all</b></p>
<dl> 
 
<dd>Lock all console sessions and disable VC switching.</dd>
</dl>
<p><b>-c,--current</b></p>
<dl> 
 
<dd>Lock the current session (this is the default).</dd>
</dl>
<p><b>-s,--disable-sysrq</b></p>
<dl> 
 
<dd>Disable the SysRq mechanism while consoles are locked. This option only works if the <b>-a,--all</b> option given.</dd>
</dl>
<p><b>-t,--timeout &lt;seconds&gt;</b></p>
<dl> 
 
<dd>Specify the timeout for the screensaver plugins. See <a href="/docs/linux/man/5-vlock-plugins/">vlock-plugins</a>(5) for more information.</dd>
</dl>
<p><b>-h,--help</b></p>
<dl> 
 
<dd>Print a brief help message.</dd>
</dl>
<p><b>-v,--version</b></p>
<dl> 
 
<dd>Print the version number.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables can be used to change vlock's behavior:</p>
<p><b>USER</b></p>
<dl> 
 
<dd>If this variable is when <b>vlock</b> is run as root (uid 0) vlock locks the screen as this user instead of root. The root password will still be able to unlock the session, unless disabled at compile time.</dd>
</dl>
<p><b>VLOCK_ALL_MESSAGE</b></p>
<dl> 
 
<dd>If this variable is set and all consoles are locked its contents will be used as the locking message instead of the default message.</dd>
</dl>
<p><b>VLOCK_CURRENT_MESSAGE</b></p>
<dl> 
 
<dd>If this variable is set and only the current consoles is locked its contents will be used as the locking message instead of the default message.</dd>
</dl>
<p><b>VLOCK_MESSAGE</b></p>
<dl> 
 
<dd>If this variable is set its contents will be used as the locking message instead of the default. This overrides the former two variables.</dd>
</dl>
<p><b>VLOCK_PLUGINS</b></p>
<dl> 
 
<dd>If this variable is set it is interpreted as a space separated list of plugins that will be loaded when vlock starts additionally to the ones listed on the command line.</dd>
</dl>
<p><b>VLOCK_TIMEOUT</b></p>
<dl> 
 
<dd>Set this variable to specify the timeout (in seconds) after which the screen saver plugins (if any) will be invoked. If this variable is unset or set to an invalid value or 0 no timeout is used. See <a href="/docs/linux/man/5-vlock-plugins/">vlock-plugins</a>(5) for more information about plugins.</dd>
</dl>
<p><b>VLOCK_PROMPT_TIMEOUT</b></p>
<dl> 
 
<dd>Set this variable to specify the amount of time (in seconds) you will have to enter your password at the password prompt. If this variable is unset or set to an invalid value or 0 no timeout is used. <b>Warning</b>: If this value is too low, you may not be able to unlock your session.</dd>
</dl> <h2>FILES</h2>
<p><b>~/.vlockrc</b></p>
<dl> 
 
<dd>This file is read by <b>vlock</b> on startup if it exists. All the variables mentioned above can be set here.</dd>
</dl> <h2>SECURITY</h2>
<p>See the SECURITY file in the <b>vlock</b> distribution for more information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-vlock-main/">vlock-main</a></b>(8), <b><a href="/docs/linux/man/5-vlock-plugins/">vlock-plugins</a></b>(5)</p> <h2>AUTHORS</h2>
<p>Michael K. Johnson &lt;http://danlj.org/mkj/&gt;</p>
<p>Frank Benkstein &lt;frank-vlock@benkstein.net&gt;</p>
