---
title: "kitten-ssh(1)"
name: "kitten-ssh"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-ssh/"
description: "kitten-ssh – kitten Documentation"
---

<p>kitten-ssh - kitten Documentation</p> <h2>Overview</h2> <ul> <li>Automatic Shell integration on remote hosts</li> <li>Easily clone local shell/editor config on remote hosts</li> <li>Automatic <b>re-use of existing connections</b> to avoid connection setup latency</li> <li>Make the kitten binary available in the remote host <b>on demand</b></li> <li>Easily <b>change terminal colors</b> when connecting to remote hosts</li> <li>Automatically <b>forward the kitty remote control socket</b> to configured hosts</li>
</ul><p>Added in version 0.25.0: Automatic shell integration, file transfer and reuse of connections</p>

<p>Added in version 0.30.0: Automatic forwarding of remote control sockets</p>

<p>The ssh kitten allows you to login easily to remote hosts, and automatically setup the environment there to be as comfortable as your local shell. You can specify environment variables to set on the remote host and files to copy there, making your remote experience just like your local shell. Additionally, it automatically sets up Shell integration on the remote host and copies the kitty terminfo database there.</p>
<p>The ssh kitten is a thin wrapper around the traditional ssh &lt;https://man.openbsd.org/ssh&gt; command line program and supports all the same options and arguments and configuration. In interactive usage scenarios it is a drop in replacement for <b>ssh</b>. To try it out, simply run:</p> 
<pre>kitten ssh some-hostname-to-connect-to
</pre>
<p>You should end up at a shell prompt on the remote host, with shell integration enabled. If you like it you can add an alias to it in your shell's rc files:</p> 
<pre>alias s=&quot;kitten ssh&quot;
</pre>
<p>So now you can just type <b>s hostname</b> to connect.</p>
<p>If you define a mapping in <b>kitty.conf</b> such as:</p> 
<pre>map f1 new_window_with_cwd
</pre>
<p>Then, pressing <b>F1</b> will open a new window automatically logged into the same host using the ssh kitten, at the same directory.</p>
<p>The ssh kitten can be configured using the <b>~/.config/kitty/ssh.conf</b> file where you can specify environment variables to set on the remote host and files to copy from the local to the remote host. Let's see a quick example:</p> 
<pre># Copy the files and directories needed to setup some common tools
copy .zshrc .vimrc .vim
# Setup some environment variables
env SOME_VAR=x
# COPIED_VAR will have the same value on the remote host as it does locally
env COPIED_VAR=_kitty_copy_env_var_
# Create some per hostname settings
hostname someserver-*
copy env-files
env SOMETHING=else
hostname someuser@somehost
copy --dest=foo/bar some-file
copy --glob some/files.*
</pre>
<p>See below for full details on the syntax and options of <b>ssh.conf</b>. Additionally, you can pass config options on the command line:</p> 
<pre>kitten ssh --kitten interpreter=python servername
</pre>
<p>The <b>--kitten</b> argument can be specified multiple times, with directives from <b>ssh.conf</b>. These override the final options used for the matched host, as if they had been appended to the end of the matching section for that host in <b>ssh.conf</b>. They apply only to the host being SSHed to by this invocation, so any <b>hostname</b> directives are ignored.</p>
<p><b>Warning:</b></p> <p>Due to limitations in the design of SSH, any typing you do before the shell prompt appears may be lost. So ideally don't start typing till you see the shell prompt. 😇</p><h2>A real world example</h2>
<p>Suppose you often SSH into a production server, and you would like to setup your shell and editor there using your custom settings. However, other people could SSH in as well and you don't want to clobber their settings. Here is how this could be achieved using the ssh kitten with <b>zsh</b> and <b>vim</b> as the shell and editor, respectively:</p> 
<pre># Have these settings apply to servers in my organization
hostname myserver-*
# Setup zsh to read its files from my-conf/zsh
env ZDOTDIR=$HOME/my-conf/zsh
copy --dest my-conf/zsh/.zshrc .zshrc
copy --dest my-conf/zsh/.zshenv .zshenv
# If you use other zsh init files add them in a similar manner
# Setup vim to read its config from my-conf/vim
env VIMINIT=$HOME/my-conf/vim/vimrc
env VIMRUNTIME=$HOME/my-conf/vim
copy --dest my-conf/vim .vim
copy --dest my-conf/vim/vimrc .vimrc
</pre>
<h2>How it works</h2>
<p>The ssh kitten works by having SSH transmit and execute a POSIX sh (or <b>optionally</b> Python) bootstrap script on the remote host using an <b>interpreter</b>. This script reads setup data over the TTY device, which kitty sends as a Base64 encoded compressed tarball. The script extracts it and places the <b>files</b> and sets the <b>environment variables</b> before finally launching the <b>login shell</b> with <b>shell</b> <b>integration</b> enabled. The data is requested by the kitten over the TTY with a random one time password. kitty reads the request and if the password matches a password pre-stored in shared memory on the localhost by the kitten, the transmission is allowed. If your local OpenSSH &lt;https://www.openssh.com/&gt; version is &gt;= 8.4 then the data is transmitted instantly without any roundtrip delay.</p>
<p><b>Note:</b></p> <p>When connecting to BSD hosts, it is possible the bootstrap script will fail or run slowly, because the default shells are crippled in various ways. Your best bet is to install Python on the remote, make sure the login shell is something POSIX sh compliant, and use <b>python</b> as the <b>interpreter</b> in <b>ssh.conf</b>.</p><p><b>Note:</b></p> <p>This may or may not work when using terminal multiplexers, depending on whether they passthrough the escape codes and if the values of the environment variables <b>KITTY_PID</b> and <b>KITTY_WINDOW_ID</b> are correct in the current session (they can be wrong when connecting to a tmux session running in a different window) and the ssh kitten is run in the currently active multiplexer window.</p><h2>Host bootstrap configuration</h2> <dl> 
<dt><b>hostname</b></dt> 

</dl>
<pre>hostname *
</pre>
<p>The hostname that the following options apply to. A glob pattern to match multiple hosts can be used. Multiple hostnames can also be specified, separated by spaces. The hostname can include an optional username in the form <b>user@host</b>. When not specified options apply to all hosts, until the first hostname specification is found. Note that matching of hostname is done against the name you specify on the command line to connect to the remote host. If you wish to include the same basic configuration for many different hosts, you can do so with the include directive. In version 0.28.0 the behavior of this option was changed slightly, now, when a hostname is encountered all its config values are set to defaults instead of being inherited from a previous matching hostname block. In particular it means hostnames dont inherit configurations, thereby avoiding hard to understand action-at-a-distance.</p> <dl> 
<dt><b>interpreter</b></dt> 

</dl>
<pre>interpreter sh
</pre>
<p>The interpreter to use on the remote host. Must be either a POSIX complaint shell or a <b>python</b> executable. If the default <b>sh</b> is not available or broken, using an alternate interpreter can be useful.</p> <dl> 
<dt><b>remote_dir</b></dt> 

</dl>
<pre>remote_dir .local/share/kitty-ssh-kitten
</pre>
<p>The location on the remote host where the files needed for this kitten are installed. Relative paths are resolved with respect to <b>$HOME</b>. Absolute paths have their leading / removed and so are also resolved with respect to $HOME.</p> <dl> 
<dt><b>copy</b></dt> 

</dl><p>Copy files and directories from local to remote hosts. The specified files are assumed to be relative to the HOME directory and copied to the HOME on the remote. Directories are copied recursively. If absolute paths are used, they are copied as is. For example:</p> 
<pre>copy .vimrc .zshrc .config/some-dir
</pre>
<p>Use <b>--dest</b> to copy a file to some other destination on the remote host:</p> 
<pre>copy --dest some-other-name some-file
</pre>
<p>Glob patterns can be specified to copy multiple files, with <b>--glob</b>:</p> 
<pre>copy --glob images/*.png
</pre>
<p>Files can be excluded when copying with <b>--exclude</b>:</p> 
<pre>copy --glob --exclude *.jpg --exclude *.bmp images/*
</pre>
<p>Files whose remote name matches the exclude pattern will not be copied. For more details, see The copy command.</p> <h2>Login shell environment</h2> <dl> 
<dt><b>shell_integration</b></dt> 

</dl>
<pre>shell_integration inherited
</pre>
<p>Control the shell integration on the remote host. See Shell integration for details on how this setting works. The special value <b>inherited</b> means use the setting from <b>kitty.conf</b>. This setting is useful for overriding integration on a per-host basis.</p> <dl> 
<dt><b>login_shell</b></dt> 

</dl><p>The login shell to execute on the remote host. By default, the remote user account's login shell is used.</p> <dl> 
<dt><b>env</b></dt> 

</dl><p>Specify the environment variables to be set on the remote host. Using the name with an equal sign (e.g. <b>env VAR=</b>) will set it to the empty string. Specifying only the name (e.g. <b>env VAR</b>) will remove the variable from the remote shell environment. The special value <b>_kitty_copy_env_var_</b> will cause the value of the variable to be copied from the local environment. The definitions are processed alphabetically. Note that environment variables are expanded recursively, for example:</p> 
<pre>env VAR1=a
env VAR2=${HOME}/${VAR1}/b
</pre>
<p>The value of <b>VAR2</b> will be <b>&lt;path to home directory&gt;/a/b</b>.</p> <dl> 
<dt><b>cwd</b></dt> 

</dl><p>The working directory on the remote host to change to. Environment variables in this value are expanded. The default is empty so no changing is done, which usually means the HOME directory is used.</p> <dl> 
<dt><b>color_scheme</b></dt> 

</dl><p>Specify a color scheme to use when connecting to the remote host. If this option ends with <b>.conf</b>, it is assumed to be the name of a config file to load from the kitty config directory, otherwise it is assumed to be the name of a color theme to load via the themes kitten. Note that only colors applying to the text/background are changed, other config settings in the .conf files/themes are ignored.</p> <dl> 
<dt><b>remote_kitty</b></dt> 

</dl>
<pre>remote_kitty if-needed
</pre>
<p>Make <b>kitten</b> available on the remote host. Useful to run kittens such as the icat kitten to display images or the transfer file kitten to transfer files. Only works if the remote host has an architecture for which pre-compiled kitten binaries &lt;https://github.com/kovidgoyal/kitty/releases&gt; are available. Note that kitten is not actually copied to the remote host, instead a small bootstrap script is copied which will download and run kitten when kitten is first executed on the remote host. A value of <b>if-needed</b> means kitten is installed only if not already present in the system-wide PATH. A value of <b>yes</b> means that kitten is installed even if already present, and the installed kitten takes precedence. Finally, <b>no</b> means no kitten is installed on the remote host. The installed kitten can be updated by running: <b>kitten update-self</b> on the remote host.</p> <h2>Ssh configuration</h2> <dl> 
<dt><b>share_connections</b></dt> 

</dl>
<pre>share_connections yes
</pre>
<p>Within a single kitty instance, all connections to a particular server can be shared. This reduces startup latency for subsequent connections and means that you have to enter the password only once. Under the hood, it uses SSH ControlMasters and these are automatically cleaned up by kitty when it quits. You can map a shortcut to <b>close_shared_ssh_connections</b> to disconnect all active shared connections.</p> <dl> 
<dt><b>askpass</b></dt> 

</dl>
<pre>askpass unless-set
</pre>
<p>Control the program SSH uses to ask for passwords or confirmation of host keys etc. The default is to use kitty's native <b>askpass</b>, unless the <b>SSH_ASKPASS</b> environment variable is set. Set this option to <b>ssh</b> to not interfere with the normal ssh askpass mechanism at all, which typically means that ssh will prompt at the terminal. Set it to <b>native</b> to always use kitty's native, built-in askpass implementation. Note that not using the kitty askpass implementation means that SSH might need to use the terminal before the connection is established, so the kitten cannot use the terminal to send data without an extra roundtrip, adding to initial connection latency.</p> <dl> 
<dt><b>delegate</b></dt> 

</dl><p>Do not use the SSH kitten for this host. Instead run the command specified as the delegate. For example using <b>delegate ssh</b> will run the ssh command with all arguments passed to the kitten, except kitten specific ones. This is useful if some hosts are not capable of supporting the ssh kitten.</p> <dl> 
<dt><b>forward_remote_control</b></dt> 

</dl>
<pre>forward_remote_control no
</pre>
<p>Forward the kitty remote control socket to the remote host. This allows using the kitty remote control facilities from the remote host. WARNING: This allows any software on the remote host full access to the local computer, so only do it for trusted remote hosts. Note that this does not work with abstract UNIX sockets such as <b>@mykitty</b> because of SSH limitations. This option uses SSH socket forwarding to forward the socket pointed to by the <b>KITTY_LISTEN_ON</b> environment variable.</p> <h2>Askpass automation</h2> <dl> 
<dt><b>password</b></dt> 

</dl><p>Specify a password to use when SSH prompts for a password. The value format is &quot;backend:secret&quot;. Currently, only the &quot;text&quot; backend is supported, which stores the secret in plain text in the config file. For example:</p> <p>password text:my_password</p><p>If the backend prefix is omitted, it is treated as &quot;text:&quot; for backward compatibility. Beware that storing passwords in plain text is insecure.</p> <dl> 
<dt><b>totp_secret</b></dt> 

</dl><p>Specify a TOTP shared secret to auto-fill one-time codes when SSH asks for them. The value format is &quot;backend:secret&quot;. Currently, only the &quot;text&quot; backend is supported. For example:</p> <p>totp_secret text:JBSWY3DPEHPK3PXP</p><p>If the backend prefix is omitted, it is treated as &quot;text:&quot; for backward compatibility.</p> <dl> 
<dt><b>totp_digits</b></dt> 

</dl>
<pre>totp_digits 6
</pre>
<p>Number of digits for the generated TOTP codes. Default is 6.</p> <dl> 
<dt><b>totp_period</b></dt> 

</dl>
<pre>totp_period 30
</pre>
<p>Time period in seconds for the TOTP code validity. Default is 30.</p> <h2>The copy command</h2> 
<pre>copy [options] file-or-dir-to-copy ...
</pre>
<p>Copy files and directories from local to remote hosts. The specified files are assumed to be relative to the HOME directory and copied to the HOME on the remote. Directories are copied recursively. If absolute paths are used, they are copied as is.</p> <h3>Options</h3> <dl> 
<dt><b>--glob [=no]</b></dt> 
<dd>Interpret file arguments as glob patterns. Globbing is based on standard wildcards with the addition that <b>/**/</b> matches any number of directories. See the detailed syntax &lt;https://github.com/bmatcuk/doublestar#patterns&gt;.</dd>
</dl><dl> 
<dt><b>--dest &lt;DEST&gt;</b></dt> 
<dd>The destination on the remote host to copy to. Relative paths are resolved relative to HOME on the remote host. When this option is not specified, the local file path is used as the remote destination (with the HOME directory getting automatically replaced by the remote HOME). Note that environment variables and ~ are not expanded.</dd>
</dl><dl> 
<dt><b>--exclude &lt;EXCLUDE&gt;</b></dt> 
<dd>A glob pattern. Files with names matching this pattern are excluded from being transferred. Only used when copying directories. Can be specified multiple times, if any of the patterns match the file will be excluded. If the pattern includes a <b>/</b> then it will match against the full path, not just the filename. In such patterns you can use <b>/**/</b> to match zero or more directories. For example, to exclude a directory and everything under it use <b>**/directory_name</b>. See the detailed syntax &lt;https://github.com/bmatcuk/doublestar#patterns&gt; for how wildcards match.</dd>
</dl><dl> 
<dt><b>--symlink-strategy &lt;SYMLINK_STRATEGY&gt;</b></dt> 
<dd>Control what happens if the specified path is a symlink. The default is to preserve the symlink, re-creating it on the remote machine. Setting this to <b>resolve</b> will cause the symlink to be followed and its target used as the file/directory to copy. The value of <b>keep-path</b> is the same as <b>resolve</b> except that the remote file path is derived from the symlink's path instead of the path of the symlink's target. Note that this option does not apply to symlinks encountered while recursively copying directories, those are always preserved. Default: <b>preserve</b> Choices: <b>keep-path</b>, <b>preserve</b>, <b>resolve</b></dd>
</dl><h2>Copying terminfo files manually</h2>
<p>Sometimes, the ssh kitten can fail, or maybe you dont like to use it. In such cases, the terminfo files can be copied over manually to a server with the following one liner:</p> 
<pre>infocmp -a xterm-kitty | ssh myserver tic -x -o \~/.terminfo /dev/stdin
</pre>
<p>If you are behind a proxy (like Balabit) that prevents this, or you are SSHing into macOS where the <b>tic</b> does not support reading from <b>STDIN</b>, you must redirect the first command to a file, copy that to the server and run <b>tic</b> manually. If you connect to a server, embedded, or Android system that doesn't have <b>tic</b>, copy over your local file terminfo to the other system as <b>~/.terminfo/x/xterm-kitty</b>.</p>
<p>If the server is running a relatively modern Linux distribution and you have root access to it, you could simply install the <b>kitty-terminfo</b> package on the server to make the terminfo files available.</p>
<p>Really, the correct solution for this is to convince the OpenSSH maintainers to have <b>ssh</b> do this automatically, if possible, when connecting to a server, so that all terminals work transparently.</p>
<p>If the server is running FreeBSD, or another system that relies on termcap rather than terminfo, you will need to convert the terminfo file on your local machine by running (on local machine with <i>kitty</i>):</p> 
<pre>infocmp -CrT0 xterm-kitty
</pre>
<p>The output of this command is the termcap description, which should be appended to <b>/usr/share/misc/termcap</b> on the remote server. Then run the following command to apply your change (on the server):</p> 
<pre>cap_mkdb /usr/share/misc/termcap
</pre>
<h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
