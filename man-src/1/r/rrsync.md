---

title: "rrsync(1)"
name: "rrsync"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rrsync/"
description: "rrsync – a script to setup restricted rsync users via ssh logins"
---

<p>rrsync – a script to setup restricted rsync users via ssh logins</p> <h2>SYNOPSIS</h2>
<pre><code>rrsync [-ro|-wo] [-munge] [-absolute] [-no-del] [-no-lock] [-no-overwrite] DIR</code></pre><p>The single non-option argument specifies the restricted DIR to use. It can be relative to the user's home directory or an absolute path.</p><p>The online version of this manpage (that includes cross-linking of topics) is available at https://download.samba.org/pub/rsync/rrsync.1.</p><h2>DESCRIPTION</h2>
<p>A user's ssh login can be restricted to only allow the running of an rsync transfer in one of two easy ways:</p>
<dl> 
<dt>o</dt> 
<dd>forcing the running of the rrsync script</dd> 
<dt>o</dt> 
<dd>forcing the running of an rsync daemon-over-ssh command.</dd>
</dl>
<p>Both of these setups use a feature of ssh that allows a command to be forced to run instead of an interactive shell. However, if the user's home shell is bash, please see BASH SECURITY ISSUE for a potential issue.</p>
<p>To use the rrsync script, edit the user's <b>~/.ssh/authorized_keys</b> file and add a prefix like one of the following (followed by a space) in front of each ssh-key line that should be restricted:</p> 
<pre>command=&quot;rrsync DIR&quot;
command=&quot;rrsync -ro DIR&quot;
command=&quot;rrsync -munge -no-del DIR&quot;</pre> <p>Then, ensure that the rrsync script has your desired option restrictions. You may want to copy the script to a local bin dir with a unique name if you want to have multiple configurations. One or more rrsync options can be specified prior to the <i>DIR</i> if you want to further restrict the transfer.</p>
<p>To use an rsync daemon setup, edit the user's <b>~/.ssh/authorized_keys</b> file and add a prefix like one of the following (followed by a space) in front of each ssh-key line that should be restricted:</p> 
<pre>command=&quot;rsync --server --daemon .&quot;
command=&quot;rsync --server --daemon --config=/PATH/TO/rsyncd.conf .&quot;</pre> <p>Then, ensure that the rsyncd.conf file is created with one or more module names with the appropriate path and option restrictions. If rsync's <b>--config</b> option is omitted, it defaults to <b>~/rsyncd.conf</b>. See the <b>rsyncd.conf</b>(5) manpage for details of how to configure an rsync daemon.</p>
<p>When using rrsync, there can be just one restricted dir per authorized key. A daemon setup, on the other hand, allows multiple module names inside the config file, each one with its own path setting.</p>
<p>The remainder of this manpage is dedicated to using the rrsync script.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ro</b></dt> 
<dd>Allow only reading from the DIR. Implies <b>-no-del</b> and <b>-no-lock</b>.</dd> 
<dt><b>-wo</b></dt> 
<dd>Allow only writing to the DIR.</dd> 
<dt><b>-munge</b></dt> 
<dd>Enable rsync's <b>--munge-links</b> on the server side.</dd> 
<dt><b>-absolute</b></dt> 
<dd>Allow file-transfer arguments to name the restricted directory using its absolute server path. For example, with <b>rrsync -absolute /path/to/root</b>, the transfer arg <b>/path/to/root/dir1</b> is accepted as an alias for <b>dir1</b>.</dd> 
<dt><b>-no-del</b></dt> 
<dd>Disable rsync's <b>--delete*</b> and <b>--remove*</b> options.</dd> 
<dt><b>-no-lock</b></dt> 
<dd>Avoid the single-run (per-user) lock check. Useful with <b>-munge</b>.</dd> 
<dt><b>-no-overwrite</b></dt> 
<dd>Enforce <b>--ignore-existing</b> on the server. Prevents overwriting existing files when the server is the receiver.</dd> 
 
<dd>Because <b>--ignore-existing</b> protects only the file being transferred, this also refuses the options that can reach a <i>different</i> existing file in the restricted dir: <b>--log-file</b>, <b>--partial-dir</b>, <b>--delay-updates</b>, <b>--delay-symlinks</b> (which creates its symlinks at the end of the transfer, replacing whatever has appeared at that name since the check), and backup mode (<b>-b</b>, <b>--backup-dir</b>, whose published backup replaces whatever already occupies the backup name). Resumable uploads with an explicit <b>--partial-dir</b>, <b>--delay-updates</b>, <b>--delay-symlinks</b>, and server-side logging are therefore unavailable under this option.</dd> 
<dt><b>-help</b>, <b>-h</b></dt> 
<dd>Output this help message and exit.</dd>
</dl> <h2>SECURITY RESTRICTIONS</h2>
<p>The rrsync script validates the path arguments it is sent to try to restrict them to staying within the specified DIR.</p>
<p>The rrsync script rejects rsync's <b>--copy-links</b> option (by default) so that a copy cannot dereference a symlink within the DIR to get to a file outside the DIR.</p>
<p>The rrsync script rejects rsync's <b>--protect-args</b> (<b>-s</b>) option because it would allow options to be sent to the server-side that the script cannot check. If you want to support <b>--protect-args</b>, use a daemon-over-ssh setup.</p>
<p>The rrsync script accepts just a subset of rsync's options that the real rsync uses when running the server command. A few extra convenience options are also included to help it to interact with BackupPC and accept some convenient user overrides.</p>
<p>The <b>--nice</b> option is limited to local CPU nice 19, idle I/O priority or both. Other values could raise the server process priority and are rejected.</p>
<p>The script (or a copy of it) can be manually edited if you want it to customize the option handling.</p> <h2>BASH SECURITY ISSUE</h2>
<p>If your users have bash set as their home shell, bash may try to be overly helpful and ensure that the user's login bashrc files are run prior to executing the forced command. This can be a problem if the user can somehow update their home bashrc files, perhaps via the restricted copy, a shared home directory, or something similar.</p>
<p>One simple way to avoid the issue is to switch the user to a simpler shell, such as dash. When choosing the new home shell, make sure that you're not choosing bash in disguise, as it is unclear if it avoids the security issue.</p>
<p>Another potential fix is to ensure that the user's home directory is not a shared mount and that they have no means of copying files outside of their restricted directories. This may require you to force the enabling of symlink munging on the server side.</p>
<p>A future version of openssh may have a change to the handling of forced commands that allows it to avoid using the user's home shell.</p> <h2>EXAMPLES</h2>
<p>The <b>~/.ssh/authorized_keys</b> file might have lines in it like this:</p> 
<pre>command=&quot;rrsync client/logs&quot; ssh-rsa AAAAB3NzaC1yc2EAAAABIwAAAIEAzG...
command=&quot;rrsync -ro results&quot; ssh-rsa AAAAB3NzaC1yc2EAAAABIwAAAIEAmk...</pre> <h2>FILES</h2>
<p>~/.ssh/authorized_keys</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1), <b>rsyncd.conf</b>(5)</p> <h2>VERSION</h2>
<p>This manpage is current for version 3.5.2 of rsync.</p> <h2>CREDITS</h2>
<p>rsync is distributed under the GNU General Public License. See the file COPYING for details.</p>
<p>An rsync web site is available at <a href="https://rsync.samba.org/">https://rsync.samba.org/</a> and its github project is <a href="https://github.com/RsyncProject/rsync">https://github.com/RsyncProject/rsync</a>.</p> <h2>AUTHOR</h2>
<p>The original rrsync perl script was written by Joe Smith. Many people have later contributed to it. The python version was created by Wayne Davison.</p>
