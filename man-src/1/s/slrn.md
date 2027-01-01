---

title: "slrn(1)"
name: "slrn"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slrn/"
description: "slrn – An easy to use NNTP / spool based newsreader."
---

<p>slrn – An easy to use NNTP / spool based newsreader.</p> <h2>SYNOPSIS</h2>
<pre><code>slrn [-aCdknmw] [-C-] [-Dname] [-f newsrc-file] [-i config-file] [-k0] [--create] [--debug file] [--help] [--inews] [--kill-log file] [--nntp [-h server] [-p port]] [--show-config] [--spool] [--version]</code></pre><h2>DESCRIPTION</h2>
<p><i>slrn</i> is an easy to use but powerful NNTP / spool based newsreader.</p>
<p>It is highly customizable, supports scoring, free key bindings and can be extended using the embedded S-Lang interpreter.</p>
<p>To use slrn, you either need to set the <i>NNTPSERVER</i> environment variable to the server you want to read news from or specify a server on the command line. A <i>newsrc</i> file is needed, too. In case you do not yet have one, you can create it using ``slrn -f ~/.jnewsrc --create''.</p>
<p>Inside slrn, online help is available via the '?' key.</p> <h2>OPTIONS</h2>
<p>The following options can be used when calling slrn from the command line. They override both environment variables and settings in private and global configuration files.</p>
<dl> 
<dt>-a</dt> 
<dd>Read active file when checking for new news.</dd> 
<dt>-C</dt> 
<dd>Use colors without checking if the terminal supports it.</dd> 
<dt>-C-</dt> 
<dd>Don't use colors, even if the terminal supports it.</dd> 
<dt>-d</dt> 
<dd>Get group descriptions (taglines) from the news server. Please note that this may cause a download of several hundred kilobytes and thus can take a long time. The output is saved to a local file, so you only need to do this once. May not be specified in combination with <i>--create</i>.</dd> 
<dt>-D<i>name</i></dt> 
<dd>Add name to the list of predefined preprocessing tokens, which can be used in your slrnrc file to have conditionally interpreted lines. See the slrn reference manual for details.</dd> 
<dt>-f <i>newsrc-file</i></dt> 
<dd>Use file as the newsrc file for this session. This is permanently set via the <i>server</i> configuration command.</dd> 
<dt>-h <i>host[:port]</i></dt> 
<dd>Connect to the NNTP server on <i>host</i>, overriding the <i>$NNTPSERVER</i> environment variable. If no <i>port</i> is given, the default NNTP port (119) will be used. This option is only accepted after <i>--nntp</i> or when NNTP is the default mode.</dd> 
<dt>-i <i>config-file</i></dt> 
<dd>Read file as the initialization (slrnrc) file. The default is to use .slrnrc (or slrn.rc on VMS, OS/2 and Windows) in your home directory.</dd> 
<dt>-k</dt> 
<dd>Don't read the <i>score file</i>.</dd> 
<dt>-k0</dt> 
<dd>Read the score file, but inhibit <i>expensive</i> scoring. A scoring rule is <i>expensive</i> if it contains header lines that are not included in the server's overview files. This makes applying them slow.</dd> 
<dt>-m</dt> 
<dd>Force mouse support (without checking if it works on the current terminal).</dd> 
<dt>-n</dt> 
<dd>Do not check for new groups (usually resulting in a faster startup).</dd> 
<dt>-p <i>N</i></dt> 
<dd>Use port N to connect to the NNTP server.</dd> 
<dt>-w</dt> 
<dd>Wait for a key before switching to full screen mode, allowing the user to read startup messages.</dd> 
<dt>--create</dt> 
<dd>Read the active file (the list of all groups) from the news server to create an initial newsrc file.</dd> 
<dt>--debug <i>file</i></dt> 
<dd>Write debugging output to <i>file</i>.</dd> 
<dt>--help</dt> 
<dd>Show help for command line switches.</dd> 
<dt>--inews</dt> 
<dd>Use an external <i>inews program</i> to post articles.</dd> 
<dt>--kill-log <i>file</i></dt> 
<dd>Keep a log of all articles that were killed by the scorefile in <i>file</i>.</dd> 
<dt>--nntp</dt> 
<dd>Use builtin NNTP support for reading and posting (an external program is used to post if slrn was compiled with --enable-force-inews).</dd> 
<dt>--pull</dt> 
<dd>Spool outgoing articles locally for slrnpull to send.</dd> 
<dt>--show-config</dt> 
<dd>Print detailed information about slrn configuration.</dd> 
<dt>--spool</dt> 
<dd>Read directly from spool.</dd> 
<dt>--version</dt> 
<dd>Print version and some compile time settings.</dd>
</dl> <h2>ENVIRONMENT</h2>
<p><i>slrn</i> uses the following list of environment variables. Note: environment variables can be overridden by configuration files or command line switches.</p>
<dl> 
<dt><b>COLORTERM</b></dt> 
<dd>If this variable is set, slrn will assume that your terminal supports <i>ANSI color sequences</i>. It also enables a workaround for a problem with the <i>mouse reporting</i> when running slrn inside of an rxvt.</dd> 
<dt><b>DISPLAY</b></dt> 
<dd>If set, slrn assumes that X11 is running.</dd> 
<dt><b>EDITOR</b></dt> 
<dd>See <i>$SLRN_EDITOR</i>.</dd> 
<dt><b>HOME</b></dt> 
<dd>See <i>$SLRNHOME</i>.</dd> 
<dt><b>HOSTNAME</b></dt> 
<dd>If no <i>hostname</i> is given, the value of this environment variable is used.</dd> 
<dt><b>LOGNAME</b></dt> 
<dd>See <i>$USER</i>.</dd> 
<dt><b>NAME</b></dt> 
<dd>Set it to your realname, if slrn can't determine it otherwise.</dd> 
<dt><b>NNTPSERVER</b></dt> 
<dd>You can use this variable to tell slrn which NNTP server to connect to. It can be overridden by the command line option -h.</dd> 
<dt><b>ORGANIZATION</b></dt> 
<dd>The name of your organization.</dd> 
<dt><b>PRINTER</b></dt> 
<dd>On unix systems, slrn pipes the current article to ``lpr -P <i>$PRINTER</i>'' to print it.</dd> 
<dt><b>PWD</b></dt> 
<dd>This variable is only used on unix systems that don't support <a href="/docs/linux/man/3-getcwd/">getcwd</a>(3). In these cases, it should be set to the current directory at the time slrn is invoked. This is usually done by the shell and nothing the user has to worry about.</dd> 
<dt><b>REPLYTO</b></dt> 
<dd>The value of this variable is used as the default if you do not set <i>replyto</i> in your slrnrc file.</dd> 
<dt><b>SLANG_EDITOR</b></dt> 
<dd>See <i>$SLRN_EDITOR</i>.</dd> 
<dt><b>SLRNHELP</b></dt> 
<dd>You can set this variable to a file slrn should read its online help from. This is only needed when the default key bindings have been changed and you want the help function to reflect this. If unset, slrn looks for help.txt in the configuration directory.</dd> 
<dt><b>SLRNHOME</b></dt> 
<dd>When interpreting filenames as relative to your home directory, slrn uses this variable to find out what your home directory is. If <i>$SLRNHOME</i> is unset, <i>$HOME</i> is used instead.</dd> 
<dt><b>SLRN_EDITOR</b></dt> 
<dd>The editor to start for editing articles. If this variable is unset, slrn subsequently looks at <i>$SLANG_EDITOR</i>, <i>$EDITOR</i> and <i>$VISUAL</i>.</dd> 
<dt><b>SLRN_SLANG_DIR</b></dt> 
<dd>If set, slrn will search for slang macros here. If not set slrn will search in the default path, which is defined at compile time (usually share_dir/slang).</dd> 
<dt><b>TMP</b></dt> 
<dd>Indicates the directory in which slrn should save temporary files.</dd> 
<dt><b>TMPDIR</b></dt> 
<dd>See <i>$TMP</i>.</dd> 
<dt><b>USER</b></dt> 
<dd>Your username, if slrn can't get it from the system by other means.</dd> 
<dt><b>VISUAL</b></dt> 
<dd>See <i>$SLRN_EDITOR</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$HOME/.slrnrc</dt> 
<dd>User-specific configuration file.</dd> 
<dt>config_dir/slrn.rc</dt> 
<dd>System-wide configuration file. config_dir is set at compile time (/usr/local/etc by default).</dd> 
<dt>$HOME/.jnewsrc</dt> 
<dd>default newsrc file for <i>slrn.</i></dd> 
<dt>$HOME/.jnewsrc.dsc</dt> 
<dd>Per user newsgroups descriptions.</dd> 
<dt>share_dir/newsgroups.dsc</dt> 
<dd>Global newsgroup descriptions. share_dir is set at compile time (/usr/local/share/slrn by default).</dd>
</dl> <h2>SEE ALSO</h2>
<p>The documentation that comes with <i>slrn</i>, especially FIRST_STEPS, manual.txt, FAQ and score.txt. If you consider writing S-Lang macros, also look at README.macros and slrnfuns.txt.</p>
<p>Recent versions of the slrn manual and the FAQ as well as additional information can also be found on slrn's official home page: http://slrn.sourceforge.net/</p>
<p>Questions about <i>slrn</i> that are not covered by existing documentation may be posted to the newsgroup <i>news.software.readers</i> where they will be answered by knowledgeable users or the author of the program. In addition, announcements of new versions of <i>slrn</i> are posted there.</p>
<p>Links to the latest version of <i>slrn</i> may be found at http://www.jedsoft.org/slrn/</p> <h2>AUTHOR</h2>
<p>John E. Davis &lt;jed@jedsoft.org&gt;</p>
