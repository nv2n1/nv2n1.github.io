---
title: "lsftp(1)"
name: "lsftp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsftp/"
description: "lsftp – Client for the sftp subsystem"
---

<p>lsftp – Client for the sftp subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>lsftp [OPTION]... [-- [COMMAND]...]</code></pre><h2>DESCRIPTION</h2>
<p><b>lsftp</b> is a program that connects to a remote sftp server, and can be used to upload download files á la FTP. When invoked with no command arguments, lsftp enters interactive mode, much like <b>ftp</b> <b>(1)</b> (although with a more feature rich interface, providing tab completion, recursive up and downloads and more). However, when the <i>--</i> argument and subsequent commands are passed to lsftp, lsftp simply executes those commands and exits.</p>
 <h2>OPTIONS</h2>
<p>Anything (except the special options --, <b>--help</b> and <b>--version</b> ) before the last (if any) -- is handled as options, meaning lsftp passes them directly to the transport program. If you want to pass -- to the transport program, you must give an extra -- to make sure it's not handled as end of options, e.g.</p>
<p>lsftp OPTIONS -- MORE OPTIONS --</p>
<p>to enter interactive mode or</p>
<p>lsftp -l OTPIONS -- MORE OPTIONS -- ls</p>
<p>to perform the <b>ls</b> command.</p>

<dl> 
<dt>Available options:</dt> 
 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version of program.</dd> 
<dt><b>--</b></dt> 
<dd>End of options (if the last occurence).   </dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>cd <i>directory</i></b></dt> 
<dd>Change the current directory on the remote server to <i>directory</i>.</dd> 
<dt><b>rm <i>filespec</i></b></dt> 
<dd>Removes files or directories. To delete directories, the -r option needs to be specified. The rm command doesn't accept wildcards by default, to enable these you must specify the -g option.</dd> 
<dt><b>delete</b></dt> 
<dd>Alias for <b>rm</b>.</dd> 
<dt><b>mkdir <i>dir</i></b></dt> 
<dd>Make directory <i>dir</i>.</dd> 
<dt><b>about</b></dt> 
<dd>Display information about lsftp.</dd> 
<dt><b>help</b></dt> 
<dd>Displays a list of commands.</dd> 
<dt><b>?</b></dt> 
<dd>Alias for <b>help</b>.</dd> 
<dt><b>longhelp</b></dt> 
<dd>Displays the list of commands with detailed information about each command.</dd> 
<dt><b>ls <i>filespec</i></b></dt> 
<dd>List remote files and folders.</dd> 
<dt><b>list</b></dt> 
<dd>Alias for <b>ls</b>.</dd> 
<dt><b>dir</b></dt> 
<dd>(Another) Alias for <b>ls</b>.</dd> 
<dt><b>pwd</b></dt> 
<dd>Print the current working directory.</dd> 
<dt><b>quit</b></dt> 
<dd>Quit lsftp.</dd> 
<dt><b>exit</b></dt> 
<dd>Quit lsftp.</dd> 
<dt><b>set [<i>var=value</i>]</b></dt> 
<dd>Sets or shows variables. Without an argument, <i>set</i> displays the current variable state. With a <i>var=value</i> argument, <b>set</b> sets the appropriate variable in the environment.</dd> 
<dt><b>mail</b></dt> 
<dd>Runs the <b>mail (1)</b> command.</dd> 
<dt><b>umask [<i>value</i>]</b></dt> 
<dd>Sets or displays the remote umask.</dd> 
<dt><b>jobs</b></dt> 
<dd>Prints information about currently running jobs.</dd> 
<dt><b>open <i>site</i></b></dt> 
<dd>Open a sftp connection to <i>site</i>.</dd> 
<dt><b>close</b></dt> 
<dd>Close the current connection.</dd> 
<dt><b>mv <i>old-filename</i> <i>new-filename</i></b></dt> 
<dd>Rename file <i>old-filename</i> to <i>new-filename</i>.</dd> 
<dt><b>rename</b></dt> 
<dd>Alias for <b>mv</b>.</dd> 
<dt><b>ln <i>file</i> <i>link</i></b></dt> 
<dd>Make <i>link</i> a symlink to <i>file</i>.</dd> 
<dt><b>get <i>remote-file</i></b></dt> 
<dd>Retrieve <i>remote-file</i> on the remote system to the local system.</dd> 
<dt><b>put <i>local-file</i></b></dt> 
<dd>Send <i>local-file</i> on the local system to the remote system.</dd> 
<dt><b>chown <i>uid</i> <i>file</i></b></dt> 
<dd>Change the ownership of <i>file</i> to be owned by the user represented by <i>uid</i>.</dd> 
<dt><b>chgrp <i>gid</i> <i>file</i></b></dt> 
<dd>Change the group ownership of <i>file</i> to be owned by the group represented by <i>gid</i>.</dd> 
<dt><b>lcd <i>dir</i></b></dt> 
<dd>Change the current local directory to <i>dir</i>.</dd> 
<dt><b>lrm <i>file</i></b></dt> 
<dd>Remove <i>file</i> from the <b>local</b> system.</dd> 
<dt><b>ldelete</b></dt> 
<dd>Alias for <b>lrm</b>.</dd> 
<dt><b>lls</b></dt> 
<dd>List files on the local system.</dd> 
<dt><b>llist</b></dt> 
<dd>Alias for <b>lls</b>.</dd> 
<dt><b>lpwd</b></dt> 
<dd>Print the current local working directory.</dd> 
<dt><b>! <i>command</i></b></dt> 
<dd>Executes <i>command</i> in a shell on the local system.     </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>LSFTP_RSH</b></dt> 
<dd>The program to use for the SSH tunnel. If the variable is not set, lsftp defaults to using lshg.</dd> 
<dt><b>LSFTP_BEFORE_ARGS</b></dt> 
 
<dt><b>LSFTP_AFTER_ARGS</b></dt> 
<dd> <p>may be used to specify default options to be parsed before and after the command line options, making it possible to provide default transport options as well as commands if desired.</p>  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-lsh@gnu.org&gt;.</p>

 <h2>COPYING</h2>
<p>The lsh suite of programs is distributed under the GNU General Public License; see the COPYING and AUTHORS files in the source distribution for details.</p> <h2>AUTHOR</h2>
<p>The lsh program suite is written mainly by Niels Möller &lt;nisse@lysator.liu.se&gt;. The lsftp client was written mainly by Pontus Freyhult.</p>
<p>This man-page was written for lsh 2.0 by Pontus Freyhult &lt;pont_lsh@soua.net&gt;, it is based on a template written by J.H.M. Dassen (Ray) &lt;jdassen@wi.LeidenUniv.nl&gt;. Most of the text was taken from the man page provided for the Debian GNU/Linux system by Timshel Knoll &lt;timshel@debian.org&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b>lsftp</b>(1), <b>lshd</b>(8), <b><a href="/docs/linux/man/1-sftp/">sftp</a></b>(1), <b><a href="/docs/linux/man/8-sftp-server/">sftp-server</a></b>(8)</p>
<p>The full documentation for <b>lsh</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>lsh</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info lsh</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
