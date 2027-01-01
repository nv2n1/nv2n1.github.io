---
title: "clusterssh(1)"
name: "clusterssh"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clusterssh/"
description: "cssh – Cluster administration tool"
---

<p>cssh – Cluster administration tool</p> <h2>VERSION</h2>
<p>This documentation is for version: 4.18</p> <h2>SYNOPSIS</h2>
<pre><code>cssh [-a '&lt;command&gt;'] [-K &lt;seconds&gt;] [-q] [-c '&lt;filename&gt;'] [-x &lt;cols&gt;] [-C '&lt;filename&gt;'] [--debug [[...] || &lt;INTEGER&gt;]] [-d] [-e '&lt;[user@]&lt;host&gt;[:port]&gt;'] [--fillscreen] [-f '&lt;font&gt;'] [-h] [-L '[tag]'] [-H] [-o '&lt;STRING&gt;'] [-p &lt;port&gt;] [-Q] [-y &lt;rows&gt;] [-s] [-r '&lt;filename&gt;'] [-t '&lt;STRING&gt;'] [-g] [-T '&lt;title&gt;'] [-u] [-?] [-A] [-l '&lt;username&gt;'] [-v]</code></pre><h2>RELATED</h2>
<p>Also see the individual man pages for each of these utilities</p>
<dl> 
<dt>ccon - Use 'console' as the communication method</dt> 
 
<dt>crsh - Use 'rsh' as the communication method</dt> 
 
<dt>csftp - Use 'sftp' as the communication method</dt> 
 
<dt>ctel - Use 'telnet' as the communication method</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>The command opens an administration console and an xterm to all specified hosts. Any text typed into the administration console is replicated to all windows. All windows may also be typed into directly.</p>
<p>This tool is intended for (but not limited to) cluster administration where the same configuration or commands must be run on each node within the cluster. Performing these commands all at once via this tool ensures all nodes are kept in sync.</p>
<p>Connections are opened using ssh which must be correctly installed and configured.</p>
<p>Extra caution should be taken when editing files as lines may not necessarily be in the same order; assuming line 5 is the same across all servers and modifying that is dangerous. It's better to search for the specific line to be changed and double-check all terminals are as expected before changes are committed.</p> <h3>Further Notes</h3>
<p>Please also see &quot;KNOWN BUGS&quot;.</p>
<ul> <li>The dotted line on any sub-menu is a tear-off, i.e. click on it and the sub-menu is turned into its own window.</li> <li>Unchecking a hostname on the Hosts sub-menu will unplug the host from the cluster control window, so any text typed into the console is not sent to that host. Re-selecting it will plug it back in.</li> <li>If your window manager menu bars are obscured by terminal windows see the &quot;screen_reserve_XXXXX&quot; options in the <i>$HOME</i><i>/.clusterssh/config</i> file (see &quot;FILES&quot;).</li> <li>If the terminals overlap too much see the &quot;terminal_reserve_XXXXX&quot; options in the <i>$HOME</i><i>/.clusterssh/config</i> file (see &quot;FILES&quot;).</li> <li>When using ClusterSSH on a large number of systems to connect to a single system using an SSH utility (e.g. you issue a command to to copy a file using scp from the remote computers to a single host) and when these connections require authentication (i.e. you are going to authenticate with a password), the sshd daemon at that location may refuse connections after the number &quot;MaxStartups&quot; limit in <i>sshd_config</i> is exceeded. (If this value is not set, it defaults to 10). This is expected behavior; sshd uses this mechanism to prevent DoS attacks from unauthenticated sources. Please tune sshd_config and reload the SSH daemon, or consider using the <i>~/.ssh/authorized_keys</i> mechanism for authentication if you encounter this problem.</li> <li>If client windows fail to open, try running: <p>&quot;cssh -e {single host name}&quot;</p> <p>This will test the mechanisms used to open windows to hosts. This could be due to either the &quot;-xrm&quot; terminal option which enables &quot;AllowSendEvents&quot; (some terminals do not require this option, other terminals have another method for enabling it - see your terminal documentation) or the configuration of &quot;ssh&quot;.</p> </li>
</ul> <h2>OPTIONS</h2>
<p>Some of these options may also be defined within the configuration file. Default options are shown as appropriate.</p>
<dl> 
<dt>--action '&lt;command&gt;', -a '&lt;command&gt;'</dt> 
<dd>Run the command in each session, e.g. &quot;-a 'vi /etc/hosts'&quot; to drop straight into a vi session.</dd> 
<dt>--autoclose &lt;seconds&gt;, -K &lt;seconds&gt;</dt> 
<dd>Number of seconds to wait before closing finished terminal windows.</dd> 
<dt>--autoquit, -q</dt> 
<dd>Toggle automatically quitting after the last client window has closed (overriding the config file).</dd> 
<dt>--cluster-file '&lt;filename&gt;', -c '&lt;filename&gt;'</dt> 
<dd>Use supplied file as additional cluster file (see also &quot;FILES&quot;).</dd> 
<dt>--cols &lt;cols&gt;, -x &lt;cols&gt;</dt> 
<dd>Number of columns</dd> 
<dt>--config-file '&lt;filename&gt;', -C '&lt;filename&gt;'</dt> 
<dd>Use supplied file as additional configuration file (see also &quot;FILES&quot;).</dd> 
<dt>--debug [[...] || &lt;INTEGER&gt;]</dt> 
<dd>Enable debugging. Either a level can be provided or the option can be repeated multiple times. Maximum level is 9.</dd> 
<dt>--dump-config, -d</dt> 
<dd>Dump the current configuration in the same format used by the <i>$HOME</i><i>/.clusterssh/config</i> file.</dd> 
<dt>--evaluate '&lt;[user@]&lt;host&gt;[:port]&gt;', -e '&lt;[user@]&lt;host&gt;[:port]&gt;'</dt> 
<dd>Display and evaluate the terminal and connection arguments to display any potential errors. The &lt;hostname&gt; is required to aid the evaluation.</dd> 
<dt>--fillscreen</dt> 
<dd>Resize terminal windows to fill the whole available screen</dd> 
<dt>--font '&lt;font&gt;', -f '&lt;font&gt;'</dt> 
<dd>Specify the font to use in the terminal windows. Use standard X font notation such as &quot;5x8&quot;.</dd> 
<dt>--help, -h</dt> 
<dd>Show basic help text and exit</dd> 
<dt>--list '[tag]', -L '[tag]'</dt> 
<dd>List available cluster tags. Tag is optional. If a tag is provided then hosts for that tag are listed. NOTE: format of output changes when using &quot;--quiet&quot; or &quot;-Q&quot; option.</dd> 
<dt>--man, -H</dt> 
<dd>Show full help text (the man page) and exit</dd> 
<dt>--options '&lt;STRING&gt;', -o '&lt;STRING&gt;'</dt> 
<dd>Specify arguments to be passed to ssh when making the connection. <b>NOTE:</b> options for ssh should normally be put into the ssh configuration file; see &quot;ssh_config&quot; and <i>$HOME</i><i>/.ssh/config</i> for more details. <p>Default: -x -o ConnectTimeout=10</p> </dd> 
<dt>--port &lt;port&gt;, -p &lt;port&gt;</dt> 
<dd>Specify an alternate port for connections.</dd> 
<dt>--quiet, -Q</dt> 
<dd>Do not output extra text when using some options</dd> 
<dt>--rows &lt;rows&gt;, -y &lt;rows&gt;</dt> 
<dd>Number of rows</dd> 
<dt>--show-history, -s</dt> 
<dd>Show history within console window.</dd> 
<dt>--tag-file '&lt;filename&gt;', -r '&lt;filename&gt;'</dt> 
<dd>Use supplied file as additional tag file (see also &quot;FILES&quot;)</dd> 
<dt>--term-args '&lt;STRING&gt;', -t '&lt;STRING&gt;'</dt> 
<dd>Specify arguments to be passed to terminals being used.</dd> 
<dt>--tile, -g</dt> 
<dd>Toggle window tiling (overriding the config file).</dd> 
<dt>--title '&lt;title&gt;', -T '&lt;title&gt;'</dt> 
<dd>Specify the initial part of the title used in the console and client windows.</dd> 
<dt>--unique-servers, -u</dt> 
<dd>Toggle connecting to each host only once when a hostname has been specified multiple times.</dd> 
<dt>--usage, -?</dt> 
<dd>Show synopsis and exit</dd> 
<dt>--use-all-a-records, -A</dt> 
<dd>If a hostname resolves to multiple IP addresses, toggle whether or not to connect to all of them, or just the first one (see also config file entry).</dd> 
<dt>--username '&lt;username&gt;', -l '&lt;username&gt;'</dt> 
<dd>Specify the default username to use for connections (if different from the currently logged in user). <b>NOTE:</b> will be overridden by &lt;user&gt;@&lt;host&gt;.</dd> 
<dt>--version, -v</dt> 
<dd>Show version information and exit</dd>
</dl> <h2>ARGUMENTS</h2>
<p>The following arguments are supported:</p>
<dl> 
<dt>[user@]&lt;hostname&gt;[:port] ...</dt> 
<dd>Open an xterm to the given hostname and connect to the administration console. The optional port number can be used if the server is not listening on the standard port.</dd> 
<dt>&lt;tag&gt; ...</dt> 
<dd>Open a series of xterms defined by &lt;tag&gt; in one of the supplementary configuration files (see &quot;FILES&quot;). <p><b>Note:</b> specifying a username on a cluster tag will override any usernames defined in the cluster.</p> </dd>
</dl> <h2>KEY SHORTCUTS</h2>
<p>The following key shortcuts are available within the console window, and all of them may be changed via the configuration files.</p>
<dl> 
<dt>Control-Shift-plus</dt> 
<dd>Open the 'Add Host(s) or Cluster(s)' dialogue box. Multiple host or cluster names can be entered, separated by spaces.</dd> 
<dt>Alt-n</dt> 
<dd>Paste in the hostname part of the specific connection string to each client, minus any username or port, e.g. <p>&quot;scp /etc/hosts server:files/&lt;Alt-n&gt;.hosts&quot;</p> <p>would replace the &lt;Alt-n&gt; with the client's name in each window.</p> </dd> 
<dt>Alt-l</dt> 
<dd>Paste in the hostname of the server cssh is being run on</dd> 
<dt>Alt-q</dt> 
<dd>Quit the program and close all connections and windows.</dd> 
<dt>Alt-r</dt> 
<dd>Retile all the client windows.</dd> 
<dt>Alt-u</dt> 
<dd>Paste in the username for the connection</dd> 
<dt>Alt-1</dt> 
 
<dt>Alt-2</dt> 
 
<dt>Alt-3</dt> 
 
<dt>Alt-4</dt> 
<dd>Run the matching user defined macro on the server and send the output to the client</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Open up a session to 3 servers</dt> 
<dd>$ cssh server1 server2 server3</dd> 
<dt>Open up a session to a cluster of servers identified by the tag 'farm1' and give the controlling window a specific title, where the tag is defined in one of the default configuration files</dt> 
<dd>$ cssh -T 'Web Farm Cluster 1' farm1</dd> 
<dt>Connect to different servers using different login names. NOTE: this can also be achieved by setting up appropriate options in the configuration files. Do not close the console when the last terminal exits.</dt> 
<dd>$ cssh user1@server1 admin@server2</dd> 
<dt>Open up a cluster defined in a non-default configuration file</dt> 
<dd>$ cssh -c $HOME/cssh.extra_clusters db_cluster</dd> 
<dt>Override the configured/default port to use 2022 instead</dt> 
<dd>$ cssh -p 2022 server1 server2</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/clusters</i>, <i>$HOME</i><i>/.clusterssh/clusters</i></dt> 
<dd>These files contain a list of tags to server names mappings. When any name is used on the command line it is checked to see if it is a tag. If it is a tag, then the tag is replaced with the list of servers. The format is as follows: <p>&lt;tag&gt; [user@]&lt;server&gt;[:port] [user@]&lt;server&gt;[:port] [...]</p> <p>e.g.</p>  <pre>    # List of servers in live
    live admin1@server1 admin2@server2:2022 server3 server4
    </pre> <p>All comments (marked by a #) and blank lines are ignored. Tags may be nested, but be aware of using recursive tags as they are not checked for.</p> <p>Servers can be defined using expansion macros:</p> <p>&quot;webservers websvr{a,b,c}&quot;</p> <p>would be expanded to</p> <p>&quot;webservers websvra websvrb websvrc&quot;</p> <p>and</p> <p>&quot;webservers websvr{6..9}&quot;</p> <p>would be expanded to</p> <p>&quot;webservers websvr6 websvr7 websvr8 websvr9&quot;</p> <p>Extra cluster files may also be specified either as an option on the command line (see &quot;cluster-file&quot;) or in the user's <i>$HOME</i><i>/.clusterssh/config</i> file (see &quot;extra_cluster_file&quot; configuration option).</p> <p><b>NOTE:</b> the last tag read overwrites any pre-existing tag of that name.</p> <p><b>NOTE:</b> there is a special cluster tag called &quot;default&quot; - any tags or hosts included within this tag will be automatically opened if nothing is specified on the command line.</p> </dd> 
<dt><i>/etc/tags</i>, <i>$HOME</i><i>/.clusterssh/tags</i></dt> 
<dd>Very similar to <i>clusters</i> files but the definition is reversed. The format is: <p>&lt;host&gt; &lt;tag&gt; [...]</p> <p>This allows one host to be specified as a member of a number of tags. This format can be clearer than using <i>clusters</i> files.</p> <p>Extra tag files may be specified either as an option (see &quot;tag-file&quot;) or within the user's <i>$HOME</i><i>/.clusterssh/config</i> file (see &quot;extra_tag_file&quot; configuration option).</p> <p><b>NOTE:</b> All tags are added together</p> </dd> 
<dt><i>/etc/csshrc</i> &amp; <i>$HOME</i><i>/.clusterssh/config</i></dt> 
<dd>This file contains configuration overrides - the defaults are as marked. Default options are overwritten first by the global file, and then by the user file. <p><b>NOTE:</b> values for entries do not need to be quoted unless it is required for passing arguments, e.g.</p> <p>&quot;terminal_allow_send_events=&quot;-xrm '*.VT100.allowSendEvents:true'&quot;&quot;</p> <p>should be written as</p> <p>&quot;terminal_allow_send_events=-xrm '*.VT100.allowSendEvents:true'&quot;</p> </dd>
</dl> <dl> 
<dt>auto_close = 5</dt> 
<dd>Close terminal window after this many seconds. If set to 0 will instead wait on input from the user in each window before closing. See also --autoclose and --no-autoclose</dd> 
<dt>auto_quit = 1</dt> 
<dd>Automatically quit after the last client window closes. Set to 0 to disable. See also --autoquit</dd> 
<dt>auto_wm_decoration_offsets = no</dt> 
<dd>Enable or disable alternative algorithm for calculating terminal positioning.</dd> 
<dt>command_pre =</dt> 
 
<dt>command_post =</dt> 
<dd>Add extra commands around the communication method. For example: <p>command_pre= . $HOME/virtualenvs/default/bin/active ; command_post= | ct</p> <p>would allow for using Python virtual envronments and then piping all shell output through &quot;chromaterm&quot; for syntax highlighting. Note: you must use appropriate command separators/terminators to keep the meaning of the command pipline (such as &quot;;&quot; and &quot;|&quot; between commands).</p> <p>These are not put through macro parsing.</p> </dd> 
<dt>comms = ssh</dt> 
<dd>Sets the default communication method (initially taken from the name of the program, but can be overridden here).</dd> 
<dt>console_position = &lt;null&gt;</dt> 
<dd>Set the initial position of the console - if empty then let the window manager decide. Format is '+&lt;x&gt;+&lt;y&gt;', i.e. '+0+0' is top left hand corner of the screen, '+0-70' is bottom left hand side of screen (more or less).</dd> 
<dt>external_command_mode = 0600</dt> 
<dd>File mode bits for the external_command_pipe.</dd> 
<dt>external_command_pipe = &lt;null&gt;</dt> 
<dd>Define the full path to an external command pipe that can be written to for controlling some aspects of ClusterSSH, such as opening sessions to more clusters. <p>Commands:</p> <p>&quot;open &lt;tag|hostname&gt;&quot; - open new sessions to provided tag or hostname</p> <p>&quot;retile&quot; - force window retiling</p> <p>e.g.: &quot;echo 'open localhost'&quot; /path/to/external_command_pipe &gt;&gt;</p> </dd> 
<dt>external_cluster_command = &lt;null&gt;</dt> 
<dd>Define the full path to an external command that can be used to resolve tags to host names. This command can be written in any language. The script must accept a list of tags to resolve and output a list of hosts (space separated on a single line). Any tags that cannot be resolved should be returned unchanged. <p>A non-0 exit code will be counted as an error, a warning will be printed and output ignored.</p> <p>If the external command is given a &quot;-L&quot; option it should output a list of tags (space separated on a single line) it can resolve</p> </dd> 
<dt>extra_cluster_file = &lt;null&gt;</dt> 
<dd>Define an extra cluster file in the format of <i>/etc/clusters</i>. Multiple files can be specified, separated by commas. Both ~ and $HOME are acceptable as a reference to the user's home directory, e.g. <p>&quot;extra_cluster_file = ~/clusters, $HOME/clus&quot;</p> </dd> 
<dt>extra_tag_file = &lt;null&gt;</dt> 
<dd>Define an extra tag file in the format of <i>/etc/tags</i>. Multiple files can be specified, separated by commas. Both ~ and $HOME are acceptable as a reference to the user's home directory, e.g. <p>&quot;extra_tag_file = ~/tags, $HOME/tags&quot;</p> </dd> 
<dt>key_addhost = Control-Shift-plus</dt> 
<dd>Default key sequence to open AddHost menu. See &quot;KEY SHORTCUTS&quot; for more information.</dd> 
<dt>hide_menu = 0</dt> 
<dd>If set to 1, hide the menu bar (File, Hosts, Send, Help) in the console.</dd> 
<dt>key_clientname = Alt-n</dt> 
<dd>Default key sequence to send cssh client names to client. See &quot;KEY SHORTCUTS&quot; for more information.</dd> 
<dt>key_localname = Alt-l</dt> 
<dd>Default key sequence to send hostname of local server to client. See &quot;KEY SHORTCUTS&quot; for more information.</dd> 
<dt>key_paste = Control-v</dt> 
<dd>Default key sequence to paste text into the console window. See &quot;KEY SHORTCUTS&quot; for more information.</dd> 
<dt>key_quit = Control-q</dt> 
<dd>Default key sequence to quit the program (will terminate all open windows). See &quot;KEY SHORTCUTS&quot; for more information.</dd> 
<dt>key_retilehosts = Alt-r</dt> 
<dd>Default key sequence to retile host windows. See &quot;KEY SHORTCUTS&quot; for more information.</dd> 
<dt>key_username = Alt-u</dt> 
<dd>Default key sequence to send username to client. See &quot;KEY SHORTCUTS&quot; for more information.</dd> 
<dt>key_user_1 = Alt-1</dt> 
 
<dt>key_user_2 = Alt-2</dt> 
 
<dt>key_user_3 = Alt-3</dt> 
 
<dt>key_user_4 = Alt-4</dt> 
<dd>Default key sequence to send user defined macros to client. If the matching macro_user_1 macro is undefined, the sequence is passed straight to the terminal. See &quot;KEY SHORTCUTS&quot; for more information.</dd> 
<dt>macro_servername = %s</dt> 
 
<dt>macro_hostname = %h</dt> 
 
<dt>macro_username = %u</dt> 
 
<dt>macro_newline = %n</dt> 
 
<dt>macro_version = %v</dt> 
 
<dt>macro_user_1 = %1</dt> 
 
<dt>macro_user_2 = %2</dt> 
 
<dt>macro_user_3 = %3</dt> 
 
<dt>macro_user_4 = %4</dt> 
<dd>Change the replacement macro used when either using a 'Send' menu item, or when pasting text into the main console.</dd> 
<dt>macro_user_1_command =</dt> 
 
<dt>macro_user_2_command =</dt> 
 
<dt>macro_user_3_command =</dt> 
 
<dt>macro_user_4_command =</dt> 
<dd>User defined macros - the macro is run through the shell on the server and the output is sent to the client. For example, <p>&quot;macro_user_1_command=echo echo macro_user_1&quot;</p>  <pre>            would send the text C&lt;echo macro_user_1&gt; into the terminal session.
    </pre> <p>&quot;macro_user_1_command=env | grep CSSH&quot;</p>  <pre>            would send the CSSH environment variables to the client.
    </pre> <p>The following environment variables are set in the shell of the macro process</p> </dd>
</dl> <dl> 
<dt>&quot;CSSH_SERVERNAME&quot;</dt> 
 
<dt>&quot;CSSH_HOSTNAME&quot;</dt> 
 
<dt>&quot;CSSH_USERNAME&quot;</dt> 
 
<dt>&quot;CSSH_CONNECTION_STRING&quot;</dt> 
 
<dt>&quot;CSSH_CONNECTION_PORT&quot;</dt> 
 
<dt>&quot;CSSH_VERSION&quot;</dt> 

</dl> 
<dl> 
<dt>macros_enabled = yes</dt> 
<dd>Enable or disable macro replacement. Note: this affects all the &quot;macro_*&quot; variables above.</dd> 
<dt>max_addhost_menu_cluster_items = 6</dt> 
<dd>Maximum number of entries in the 'Add Host' menu cluster list before scrollbars are used</dd> 
<dt>max_host_menu_items = 30</dt> 
<dd>Maximum number of hosts to put into the host menu before starting a new column</dd> 
<dt>menu_host_autotearoff = 0</dt> 
 
<dt>menu_send_autotearoff = 0</dt> 
<dd>When set to non-0 will automatically tear-off the host or send menu at program start</dd> 
<dt>mouse_paste = Button-2 (middle mouse button)</dt> 
<dd>Default key sequence to paste text into the console window using the mouse. See &quot;KEY SHORTCUTS&quot; for more information.</dd> 
<dt>rsh = /path/to/rsh</dt> 
 
<dt>ssh = /path/to/ssh</dt> 
 
<dt>telnet = /path/to/telnet</dt> 
<dd>Set the path to the specific binary to use for the communication method, else uses the first match found in $PATH</dd> 
<dt>rsh_args = &lt;blank&gt;</dt> 
 
<dt>ssh_args = &quot;-x -o ConnectTimeout=10&quot;</dt> 
 
<dt>telnet_args = &lt;blank&gt;</dt> 
<dd>Sets any arguments to be used with the communication method (defaults to ssh arguments). <p><b>NOTE:</b> The given defaults are based on OpenSSH, not commercial ssh software.</p> <p><b>NOTE:</b> Any &quot;generic&quot; change to the method (e.g., specifying the ssh port to use) should be done in the medium's own config file (see &quot;ssh_config&quot; and <i>$HOME</i><i>/.ssh/config</i>).</p> </dd> 
<dt>screen_reserve_top = 0</dt> 
 
<dt>screen_reserve_bottom = 60</dt> 
 
<dt>screen_reserve_left = 0</dt> 
 
<dt>screen_reserve_right = 0</dt> 
<dd>Number of pixels from the screen's side to reserve when calculating screen geometry for tiling. Setting this to something like 50 will help keep cssh from positioning windows over your window manager's menu bar if it draws one at that side of the screen.</dd> 
<dt>terminal = /path/to/xterm</dt> 
<dd>Path to the X-Windows terminal used for the client.</dd> 
<dt>terminal_args = &lt;blank&gt;</dt> 
<dd>Arguments to use when opening terminal windows. Otherwise takes defaults from <i>$HOME</i><i>/.Xdefaults</i> or <i></i><i>$HOME</i><i>/.Xresources</i> file.</dd> 
<dt>terminal_chdir = 0</dt> 
<dd>When non-0, set the working directory for each terminal as per 'terminal_chdir_path'</dd> 
<dt>terminal_chdir_path = $HOME/.clusterssh/work/%s</dt> 
<dd>Path to use as working directory for each terminal when 'terminal_chdir' is enabled. The path provided is passed through the macro parser (see the section above on 'macros_enabled'.</dd> 
<dt>terminal_font = 6x13</dt> 
<dd>Font to use in the terminal windows. Use standard X font notation.</dd> 
<dt>terminal_reserve_top = 5</dt> 
 
<dt>terminal_reserve_bottom = 0</dt> 
 
<dt>terminal_reserve_left = 5</dt> 
 
<dt>terminal_reserve_right = 0</dt> 
<dd>Number of pixels from the terminal's side to reserve when calculating screen geometry for tiling. Setting these will help keep cssh from positioning windows over your scroll and title bars or otherwise overlapping the windows too much.</dd> 
<dt>terminal_colorize = 1</dt> 
<dd>If set to 1 (the default), then &quot;-bg&quot; and &quot;-fg&quot; arguments will be added to the terminal invocation command-line. The terminal will be colored in a pseudo-random way based on the host name; while the color of a terminal is not easily predicted, it will always be the same color for a given host name. After a while, you will recognize hosts by their characteristic terminal color.</dd> 
<dt>terminal_bg_style = dark</dt> 
<dd>If set to &quot;dark&quot;, the terminal background will be set to black and the foreground to the pseudo-random color. If set to &quot;light&quot;, then the foreground will be black and the background the pseudo-random color. If terminal_colorize is &quot;zero&quot;, then this option has no effect.</dd> 
<dt>terminal_size = 80x24</dt> 
<dd>Initial size of terminals to use. NOTE: the number of lines (24) will be decreased when resizing terminals for tiling, not the number of characters (80).</dd> 
<dt>terminal_title_opt = -T</dt> 
<dd>Option used with &quot;terminal&quot; to set the title of the window</dd> 
<dt>terminal_allow_send_events = -xrm '*.VT100.allowSendEvents:true'</dt> 
<dd>Option required by the terminal to allow XSendEvents to be received</dd> 
<dt>title = cssh</dt> 
<dd>Title of windows to use for both the console and terminals.</dd> 
<dt>unmap_on_redraw = no</dt> 
<dd>Tell Tk to use the UnmapWindow request before redrawing terminal windows. This defaults to &quot;no&quot; as it causes some problems with the FVWM window manager. If you are experiencing problems with redraws, you can set it to &quot;yes&quot; to allow the window to be unmapped before it is repositioned.</dd> 
<dt>use_all_a_records = 0</dt> 
<dd>If a hostname resolves to multiple IP addresses, set to 1 to connect to all of them, not just the first one found. See also &quot;--use-all-a-records&quot;}</dd> 
<dt>use_hotkeys = 1</dt> 
<dd>Setting to 0 will disable all hotkeys.</dd> 
<dt>use_natural_sort = 0</dt> 
<dd>Windows will normally sort in alphabetical order, i.e.: host1, host11, host2. Setting to this 1 will change the sort order, i.e.: host1, host2, host11. NOTE: You must have the perl module Sort::Naturally installed.</dd> 
<dt>user = $LOGNAME</dt> 
<dd>Sets the default user for running commands on clients.</dd> 
<dt>window_tiling = 1</dt> 
<dd>Perform window tiling (set to 0 to disable)</dd> 
<dt>window_tiling_direction = right</dt> 
<dd>Direction to tile windows, where &quot;right&quot; means starting top left and moving right and then down, and anything else means starting bottom right and moving left and then up</dd>
</dl> <p><b>NOTE:</b> The key shortcut modifiers must be in the form &quot;Control&quot;, &quot;Alt&quot; or &quot;Shift&quot;, e.g. with the first letter capitalised and the rest lower case. Keys may also be disabled individually by setting to the word &quot;null&quot;.</p> <dl> 
<dt><i>$HOME</i><i>/.clusterssh/send_menu</i></dt> 
<dd>This (optional) file contains items to populate the send menu. The default entry could be written as:  <pre>  &lt;send_menu&gt;
    &lt;menu title=&quot;Use Macros&quot;&gt;
        &lt;toggle/&gt;
        &lt;accelerator&gt;ALT-p&lt;/accelerator&gt;
    &lt;/menu&gt;
    &lt;menu title=&quot;Remote Hostname&quot;&gt;
        &lt;command&gt;%s&lt;/command&gt;
        &lt;accelerator&gt;ALT-n&lt;/accelerator&gt;
    &lt;/menu&gt;
    &lt;menu title=&quot;Local Hostname&quot;&gt;
        &lt;command&gt;%s&lt;/command&gt;
        &lt;accelerator&gt;ALT-l&lt;/accelerator&gt;
    &lt;/menu&gt;
    &lt;menu title=&quot;Username&quot;&gt;
        &lt;command&gt;%u&lt;/command&gt;
        &lt;accelerator&gt;ALT-u&lt;/accelerator&gt;
    &lt;/menu&gt;
    &lt;menu title=&quot;Test Text&quot;&gt;
        &lt;command&gt;echo &quot;ClusterSSH Version: %v%n&lt;/command&gt;
    &lt;/menu&gt;
  &lt;/send_menu&gt;
    </pre> <p>Submenus can also be specified as follows:</p>  <pre>  &lt;send_menu&gt;
    &lt;menu title=&quot;Default Entries&quot;&gt;
      &lt;detach&gt;yes&lt;/detach&gt;
      &lt;menu title=&quot;Hostname&quot;&gt;
          &lt;command&gt;%s&lt;/command&gt;
          &lt;accelerator&gt;ALT-n&lt;/accelerator&gt;
      &lt;/menu&gt;
    &lt;/menu&gt;
  &lt;/send_menu&gt;
    </pre> <p><b>Caveats:</b></p> </dd>
</dl> <dl> 
<dt>There is currently no strict format checking of this file.</dt> 
 
<dt>The format of the file may change in the future</dt> 
 
<dt>If the file exists, the default entry (Hostname) is not added</dt> 

</dl> <p>The following replacement macros are available (note: these can be changed in the configuration file):</p>
<dl> 
<dt>%s</dt> 
<dd>Hostname part of the specific connection string to each client, minus any username or port</dd> 
<dt>%u</dt> 
<dd>Username part of the connection string to each client</dd> 
<dt>%h</dt> 
<dd>Hostname of server where cssh is being run from</dd> 
<dt>%n</dt> 
<dd>&quot;RETURN&quot; code</dd>
</dl> <p><b>NOTE:</b> requires XML::Simple to be installed</p> <h2>KNOWN BUGS</h2>
<p>If you have any ideas about how to fix the below bugs, please get in touch and/or provide a patch.</p>
<dl> 
<dt>•</dt> 
<dd>Swapping virtual desktops can cause a redraw of all the terminal windows. This is due to a lack of distinction within Tk between switching desktops and minimising/maximising windows. Until Tk can tell the difference between the two events, there is no fix (apart from rewriting everything directly in X).</dd>
</dl> <h2>TROUBLESHOOTING</h2>
<p>If you have issues running cssh, first try:</p>
<p>&quot;cssh -e [user@]&lt;hostname&gt;[:port]&quot;</p>
<p>This performs two tests to confirm cssh is able to work properly with the settings provided within the <i>$HOME</i><i>/.clusterssh/config</i> file (or internal defaults).</p>
<dl> 
<dt>1.</dt> 
<dd>Test the terminal window works with the options provided</dd> 
<dt>2.</dt> 
<dd>Test ssh works to a host with the configured arguments</dd>
</dl>
<p>Configuration options to watch for in ssh are:</p>
<ul> <li>SSH doesn't understand &quot;-o ConnectTimeout=10&quot; - remove the option from the <i>$HOME</i><i>/.clusterssh/config</i> file</li> <li>OpenSSH-3.8 using untrusted ssh tunnels - use &quot;-Y&quot; instead of &quot;-X&quot; or use &quot;ForwardX11Trusted yes&quot; in <i>$HOME</i><i>/.ssh/ssh_config</i> (if you change the default ssh options from &quot;-x&quot; to &quot;-X&quot;)</li>
</ul> <h2>SUPPORT AND REPORTING BUGS</h2>
<p>A web site for comments, requests, bug reports and bug fixes/patches is available at: &lt;https://github.com/duncs/clusterssh&gt;</p>
<p>If you require support, please run the following commands and create an issue via: &lt;https://github.com/duncs/clusterssh/issues&gt;</p>
<p>&quot;perl -V&quot;</p>
<p>&quot;perl -MTk -e 'print $Tk::VERSION,$/'&quot;</p>
<p>&quot;perl -MX11::Protocol -e 'print $X11::Protocol::VERSION,$/'&quot;</p>
<p>&quot;cat /etc/csshrc $HOME/.clusterssh/config&quot;</p>
<p>Using the debug option (--debug) will turn on debugging output. Repeat the option to increase the amount of debug. However, if possible please only use this option with one host at a time, e.g. &quot;cssh --debug &lt;host&gt;&quot; due to the amount of output produced (in both main and child windows).</p> <h2>SEE ALSO</h2>
<p>&lt;https://github.com/duncs/clusterssh/wiki/&gt;, &quot;ssh&quot;, Tk::overview, X11::Protocol, &quot;perl&quot;</p> <h2>AUTHOR</h2>
<p>Duncan Ferguson, &quot;&lt;duncan_j_ferguson at yahoo.co.uk&gt;&quot;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 1999-2018 Duncan Ferguson.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
