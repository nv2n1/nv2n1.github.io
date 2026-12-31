---

title: "amrecover(8)"
name: "amrecover"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amrecover/"
description: "amrecover – Amanda index database browser"
---

<p>amrecover – Amanda index database browser</p> <h2>SYNOPSIS</h2>
<pre><code>amrecover [-s index-server] [-t tape-server] [-d tape-device] [-h hostname] [-o configoption...] [-C config]</code></pre><h2>DESCRIPTION</h2>
<p><b>Amrecover</b> browses the database of Amanda index files to determine which tapes contain files to recover. Furthermore, it is able to recover files.</p>
<p>In order to restore files in place, you must invoke <b>amrecover</b> from the root of the backed up filesystem, or use <b>lcd</b> to move into that directory, otherwise a directory tree that resembles the backed up filesystem will be created in the current directory. See the examples below for details.</p>
<p>Amrecover will read the <b>amanda-client.conf</b> file and the <i>config</i><b>/amanda-client.conf</b> file. If no configuration name is supplied on the command line, Amrecover will try the compiled-in default configuration ,usually <b>DailySet1</b>.</p>
<p>See the <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8) man page for more details about Amanda.</p> <h2>OPTIONS</h2>
<p><br/>
<b>Note</b>
</p><p>The Default values are those set at compile-time. Use <b>amrestore</b> to recover client-encrypted or client-custom-compressed tapes.</p>
 <p><b>[ -C ] config</b></p>
<p>Amanda configuration.</p>
<p><b>-s index-server</b></p>
<p>Host that runs the index daemon.</p>
<p><b>-t tape-server</b></p>
<p>Host that runs the tape server daemon.</p>
<p><b>-d tape-device</b></p>
<p>Tape device to use on the tape server host.</p>
<p><b>-h hostname</b></p>
<p>Hostname to begin restoring; defaults to the system's hostname.</p>
<p><b>-o</b> <i>clientconfigoption</i></p>
<p>See the &quot;<b>CONFIGURATION OVERRIDE</b>&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p> <h2>AUTH</h2>
<p>The default <b>auth</b> is 'BSDTCP', you can set a different auth in the <b>amanda-client.conf</b> file or by specifying the '-oauth=bsd' command line argument.</p> <h2>COMMANDS</h2>
<p><b>Amrecover</b> connects to the index server and then presents a command line prompt. Usage is similar to an ftp client. The GNU readline library is used to provide command line history and editing if it was built in to <b>amrecover</b>.</p>
<p>The purpose of browsing the database is to build up a <i>restore list</i> of files to be extracted from the backup system. The following commands are available:</p>
<p><b>sethost hostname</b></p>
<p>Specifies which host to look at backup files for (default: the local host).</p>
<p><b>setdate YYYY-MM-DD-HH-MM[-SS] | YYYY-MM-DD</b></p>
<p>Set the restore time (default: now). File listing commands only return information on backup images for this day, for the day before with the next lower dump level, and so on, until the most recent level 0 backup on or before the specified date is encountered.</p><p>For example, if:</p>
 <pre>1996-07-01 was a level 0 backup
1996-07-02 through 1996-07-05 were level 1 backups
1996-07-06 through 1997-07-08 were level 2 backups</pre> <p>then the command <b>setdate 1997-07-08-00</b> would yield files from the following days:</p>
 <pre>1997-07-08 (the latest level 2 backup)
1997-07-05 (the latest level 1 backup)
1997-07-01 (the latest level 0 backup)</pre> <p>Only the most recent version of a file will be presented.</p>
<p>The following abbreviated date specifications are accepted:</p>
<p><b>--MM-DD</b></p>
<p>dates in the current year</p>
<p><b>---DD</b></p>
<p>dates in the current month of the current year</p> <p><b>setdisk</b> <i>diskname</i> [<i>mountpoint</i>]</p>
<p>Specifies which disk to consider (default: the disk holding the working directory where <b>amrecover</b> is started). It can only be set after the host is set with <b>sethost</b>. <i>Diskname</i> is the device name specified in the <i>amanda.conf</i> or <b><a href="/docs/linux/man/5-disklist/">disklist</a></b>(5). The disk must be local to the host. If <i>mountpoint</i> is not specified, all pathnames will be relative to the (unknown) mount point instead of full pathnames.</p>
<p><b>listhost</b> [<i>diskdevice</i>]</p>
<p>List all <b>host</b></p>
<p><b>listdisk</b> [<i>diskdevice</i>]</p>
<p>List all <b>diskname</b></p>
<p><b>storage</b> [<i>storage-name</i>]*</p>
<p>The name of the <b>storage</b> in order of preference, use 'HOLDING' for the holding disk.</p>
<p><b>listproperty</b></p>
<p>List all <b>property</b></p>
<p><b>setproperty</b> [<b>append</b>] [<b>priority</b>] <i>name</i> [<i>value</i> ...]</p>
<p>Set the property <i>name</i> to the value <i>value</i>. The <b>append</b> keyword appends the <i>value</i> to the values already set for this property. Without <i>value</i>, the property is unset. The <b>priority</b> keyword is unused, it is present for ease of copy/paste from application definition.</p>
<p><b>setdevice</b> [[-h <i>tape-server</i>] <i>tapedev</i>]</p>
<p>Specifies the host to use as the tape server, and which of its tape devices to use. If the server is omitted, the server name reverts to the configure-time default. If the tape device is omitted, the default is used.</p><p>If you want amrecover to use your changer, the <i>tapedev</i> must be equal to the <b>amrecover-changer</b> setting on the server.</p>
<p>Since device names contain colons, you must always specify the hostname.</p>
<pre>settape 192.168.0.10:file:/file1</pre><p>You can change the tape device when amrecover ask you to load the tape:</p><pre>Load tape DMP014 now
Continue? [Y/n/t]: t
Tape device: server2:/dev/nst2
Continue? [Y/n/t]: Y
Using tape /dev/nst2 from server server2.</pre> <p><b>setmode</b> <i>mode</i></p>
<p>Set the extraction mode for Samba shares. If <i>mode</i> is <b>smb</b>, shares are sent to the Samba server to be restored back onto the PC. If <i>mode</i> is <b>tar</b>, they are extracted on the local machine the same way tar volumes are extracted.</p>
<p><b>settranslate</b> [<b>on</b>|<b>off</b>]</p>
<p>Default: on. Translate escaped octal value ('\000') in the index file to their corespondig characters, it improve the interface if amrecover is run in the same charset as the filename. Set it to <b>off</b> if the charset of some filename is not compatible with the amrecover charset.</p>
<p><b>mode</b></p>
<p>Displays the extracting mode for Samba shares.</p>
<p><b>history</b></p>
<p>Show the backup history of the current host and disk. Dates, levels, tapes and file position on tape of each backup are displayed.</p>
<p><b>pwd</b></p>
<p>Display the name of the current backup working directory.</p>
<p><b>cd</b> <i>dir</i></p>
<p>Change the backup working directory to <i>dir.</i> If the mount point was specified with <b>setdisk</b>, this can be a full pathname or it can be relative to the current backup working directory. If the mount point was not specified, paths are relative to the mount point if they start with &quot;/&quot;, otherwise they are relative to the current backup working directory. The <i>dir</i> can be a shell style wildcards.</p>
<p><b>cdx</b> <i>dir</i></p>
<p>Like the <b>cd</b> command but allow regular expression.</p>
<p><b>lpwd</b></p>
<p>Display the <b>amrecover</b> working directory. Files will be restored under this directory, relative to the backed up filesystem.</p>
<p><b>lcd</b> <i>path</i></p>
<p>Change the <b>amrecover</b> working directory to <i>path</i>.</p>
<p><b>ls</b></p>
<p>List the contents of the current backup working directory. See the description of the <b>setdate</b> command for how the view of the directory is built up. The backup date is shown for each file.</p>
<p><b>add</b> <i>item1 item2 ...</i></p>
<p>Add the specified files or directories to the restore list. Each item may have shell style wildcards.</p>
<p><b>addx</b> <i>item1 item2 ...</i></p>
<p>Add the specified files or directories to the restore list. Each item may be a regular expression.</p>
<p><b>delete</b> <i>item1 item2 ...</i></p>
<p>Delete the specified files or directories from the restore list. Each item may have shell style wildcards.</p>
<p><b>deletex</b> <i>item1 item2 ...</i></p>
<p>Delete the specified files or directories from the restore list. Each item may be a regular expression.</p>
<p><b>list</b> <i>file</i></p>
<p>Display the contents of the restore list. If a file name is specified, the restore list is written to that file. This can be used to manually extract the files from the Amanda tapes with <b>amrestore</b>.</p>
<p><b>clear</b></p>
<p>Clear the restore list.</p>
<p><b>quit</b></p>
<p>Close the connection to the index server and exit.</p>
<p><b>exit</b></p>
<p>Close the connection to the index server and exit.</p>
<p><b>extract</b></p>
<p>Start the extract sequence (see the examples below). Make sure the local working directory is the root of the backed up filesystem, or another directory that will behave like that. Use <b>lpwd</b> to display the local working directory, and <b>lcd</b> to change it.</p>
<p><b>help</b></p>
<p>Display a brief list of these commands.</p> <h2>EXAMPLES</h2>
<p>The following shows the recovery of an old <i>syslog</i> file.</p>
<pre># cd /var/log
# ls -l syslog.7
syslog.7: No such file or directory
# amrecover MyConfig
AMRECOVER Version 2.4.2. Contacting server on oops ...
220 oops Amanda index server (2.4.2) ready.
Setting restore date to today (1997-12-09)
200 Working date set to 1997-12-09.
200 Config set to MyConfig.
200 Dump host set to this-host.some.org.
$CWD '/var/log' is on disk '/var' mounted at '/var'.
200 Disk set to /var.
/var/log
WARNING: not on root of selected filesystem, check man-page!
amrecover&gt; ls
1997-12-09 daemon.log
1997-12-09 syslog
1997-12-08 authlog
1997-12-08 sysidconfig.log
1997-12-08 syslog.0
1997-12-08 syslog.1
1997-12-08 syslog.2
1997-12-08 syslog.3
1997-12-08 syslog.4
1997-12-08 syslog.5
1997-12-08 syslog.6
1997-12-08 syslog.7
amrecover&gt; add syslog.7
Added /log/syslog.7
amrecover&gt; lpwd
/var/log
amrecover&gt; lcd ..
/var
amrecover&gt; extract
Extracting files using tape drive /dev/nst0 on host 192.168.0.10
The following tapes are needed: DMP014
Restoring files into directory /var
Continue? [Y/n]: y
Load tape DMP014 now
Continue? [Y/n/t]: y
set owner/mode for '.'? [yn] n
amrecover&gt; quit
200 Good bye.
# ls -l syslog.7
total 26
-rw-r--r--   1 root     other      12678 Oct 14 16:36 syslog.7</pre>
<p>If you do not want to overwrite existing files, create a subdirectory to run <b>amrecover</b> from and then move the restored files afterward.</p>
<pre># cd /var
# (umask 077 ; mkdir .restore)
# cd .restore
# amrecover
AMRECOVER Version 2.4.2. Contacting server on oops ...
...
amrecover&gt; cd log
/var/log
amrecover&gt; ls
...
amrecover&gt; add syslog.7
Added /log/syslog.7
amrecover&gt; lpwd
/var/.restore
amrecover&gt; extract
Extracting files using tape drive /dev/nst0 on host 192.168.0.10
...
amrecover&gt; quit
200 Good bye.
# mv -i log/syslog.7 ../log/syslog.7-restored
# cd ..
# rm -fr .restore</pre>
<p>If you need to run <b>amrestore</b> by hand instead of letting <b>amrecover</b> control it, use the <b>list</b> command after browsing to display the needed tapes.</p>
<pre># cd /var/log
# amrecover
AMRECOVER Version 2.4.2. Contacting server on oops ...
...
amrecover&gt; ls
...
amrecover&gt; add syslog syslog.6 syslog.7
Added /log/syslog
Added /log/syslog.6
Added /log/syslog.7
amrecover&gt; list
TAPE DMP014 LEVEL 0 DATE 1997-12-08
        /log/syslog.7
        /log/syslog.6
TAPE DMP015 LEVEL 1 DATE 1997-12-09
        /log/syslog
amrecover&gt; quit </pre>
<p>The <b>history</b> command shows each tape that has a backup of the current disk along with the date of the backup, the level, the tape label and the file position on the tape. All active tapes are listed, not just back to the most recent full dump.</p>
<p>Tape file position zero is a label. The first backup image is in file position one.</p>
<pre># cd /var/log
# amrecover
AMRECOVER Version 2.4.2. Contacting server on oops ...
...
amrecover&gt; history
200- Dump history for config &quot;MyConfig&quot; host &quot;this-host.some.org&quot; disk &quot;/var&quot;
201- 1997-12-09 1 DMP015 9
201- 1997-12-08 1 DMP014 11
201- 1997-12-07 0 DMP013 22
201- 1997-12-06 1 DMP012 16
201- 1997-12-05 1 DMP011 9
201- 1997-12-04 0 DMP010 11
201- 1997-12-03 1 DMP009 7
201- 1997-12-02 1 DMP008 7
201- 1997-12-01 1 DMP007 9
201- 1997-11-30 1 DMP006 6
...
amrecover&gt; quit </pre> <h2>ENVIRONMENT</h2>
<p><b>PAGER</b> The <b>ls</b> and <b>list</b> commands will use $PAGER to display the file lists. Defaults to <i>more</i> if PAGER is not set.</p>
<p><b>AMANDA_SERVER</b> If set, $AMANDA_SERVER will be used as index-server. The value will take precedence over the compiled default, but will be overridden by the -s switch.</p>
<p><b>AMANDA_TAPE_SERVER</b> If set, $AMANDA_TAPE_SERVER will be used as tape-server. The value will take precedence over the compiled default, but will be overridden by the -t switch.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/5-amanda-client-conf/">amanda-client.conf</a></b>(5), <b><a href="/docs/linux/man/8-amrestore/">amrestore</a></b>(8), <b><a href="/docs/linux/man/8-amfetchdump/">amfetchdump</a></b>(8), <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHORS</h2>
<p><b>Alan M. McIvor</b> &lt;alan@kauri.auck.irl.cri.nz&gt;</p>
<p><b>Stefan G. Weichinger</b> &lt;sgw@amanda.org&gt;</p>
