---
title: "hdup.conf(5)"
name: "hdup-conf"
section: "5"
letter: "h"
url: "/docs/linux/man/5-hdup-conf/"
description: "hdup.conf – the hdup configuration file"
---

<p>hdup.conf – the hdup configuration file</p> <h2>DESCRIPTION</h2>
<p>The configuration file syntax of <b>hdup</b> is borrowed from SaMBa (which is more commonly known as an ini-style config file). A '#' as the first character on a line is the start of a comment. Blank lines are skipped.</p>
<p>Multiple entries on a line must separated by commas: &quot;,&quot;.</p>
<p>Some options can be turned on and off. These are binary options. All binary option default to 'off'. They are turned on by 'yes','on' or 'true' and are turned off with 'no', 'off' or 'false'.</p>
<p>The [global] section is required to be the first section in the configuration files. Options specified under [global] are also used in [host] sections. They can overridden when they are also specified under that [host] statement. This works for <i>all</i> options. Further to this, one [host] statement can inherit from another [host] statement.</p>
<p>Config entries may be given multiple times, in that case the latest one is taken as the final choice.</p>
<p>It is further best described by an example:</p>

<table> <tr> <td>#</td> </tr> <tr> <td># backup config for hdup</td> </tr> <tr> <td>#</td> </tr> <tr> <td>[global]</td> </tr> <tr> <td>archive dir = /tmp/storage/</td> </tr> <tr> <td>compression = gzip</td> </tr> <tr> <td>user = operator</td> </tr> <tr> <td>proto = /usr/bin/ssh</td> </tr> <tr> <td>proto option = -q -oProtocol=2</td> </tr> <tr> <td>overwrite = yes</td> </tr> <tr> </tr> <tr> <td>[host-name-a-conf]</td> </tr> <tr> <td>dir = /var/www, /etc/cron.d</td> </tr> <tr> </tr> <tr> <td>[host-name-a-root]</td> </tr> <tr> <td>dir = /root/.cpan/Bundle</td> </tr> <tr> </tr> <tr> <td>[host-name-a]</td> </tr> <tr> <td>inherit = host-name-a-conf, host-name-a-root</td> </tr> <tr> <td>allow remote = yes</td> </tr>
</table>
 <h3>[global]</h3>
<p>The [global] section is required. The keywords specified under it are used for each host (globally).</p>
<p>All keywords specified under [global] are inherited by the other hosts. Ie. if you specify 'compression = gzip' under global, all hosts who do not redefine 'compression' will use 'gzip'.</p>
 <h3>[host-name]</h3>
<p>This is a host statement. For every host you want to back up there should be a host statement. This is also true when you are restoring an archive.</p>
<p>Host statements can inherit from other host statements. Any keywords initialised for the original host, will append to, or overwrite, the current keywords.</p>
<p>There is a maximum of 255 different hosts in 1 hdup configuration file.</p>
<p>Be aware that <i>archive dir</i> <b>must</b> be specified in the configuration file, <i>dir</i> is only needed when performing backups. When restoring it is not needed.</p>
 <h3>Keywords</h3>
<p>The following keywords are supported: <i>algorithm</i>, <i>allow remote</i>, <i>always backup</i>, <i>archive dir</i>, <i>chunk size</i>, <i>compression</i>,<i>compression level</i><i>, </i><i>date spec</i> <i>dir</i>, <i>exclude</i>, <i>force</i>, <i>free</i>, <i>group</i>, <i>gpg</i>, <i>include</i>, <i>inherit</i>, <i>key</i>, <i>log</i>, <i>mcrypt</i>, <i>no history</i>, ,<i>nobackup</i>, <i>one filesystem</i>, <i>overwrite</i>, <i>postrun</i>, <i>prerun</i>, <i>proto</i>, <i>proto option</i>, <i>remote hdup</i>, <i>remote hdup option</i>, <i>skip</i>, <i>sparse</i>, <i>tar</i>, <i>tar option</i> and <i>user</i>,</p>
<p>The only mandatory options are <b>archive dir</b> and <b>dir</b>. They must be present for every host.</p>

<dl> 
<dt><b>algorithm</b></dt> 
<dd>Optional. What algorithm should <b>hdup</b> use when encrypting an archive. If this is not specified the archive will not be encrypted. Both 'algorithm' and <br/> 'key' must be present. For <b>gpg</b> encryption use <b>gpg</b> here.  </dd> 
<dt><b>allow remote</b></dt> 
<dd>Optional, binary option. If 'on' remote archives are allowed to be uploaded from this host, otherwise they are denied.  </dd> 
<dt><b>always backup</b></dt> 
<dd>Optional, binary option. When 'on' hdup will always perform a backup. Normally when an incfile is not found the backup is aborted. What this option does is that if the backup scheme is daily and no weekly incfile is found, hdup performs a weekly backup. If <b>hdup</b> discovers no monthly incfile when doing a weekly it performs a monthly dump.  </dd> 
<dt><b>archive dir</b></dt> 
<dd>Mandatory. Specify what directory <b>hdup</b> should use to store the archives and the (incremental) dump information.  </dd> 
<dt><b>chunk size</b></dt> 
<dd>Optional. Give the size of the chunks hdup should create when splitting up an archive. Size can be given with the suffix 'k', 'K' or 'm', 'M'. Chunks of the archive get the suffix '__split__XX', where XX is a two letter sequence starting by 'aa' and ending at 'zz'. To split up archive in CD sized chunks, <b>chunk</b> <b>size = 640m</b> could be used.  </dd> 
<dt><b>compression</b></dt> 
<dd>Optional. Specify the compression <b>hdup</b> should use. This can be <i>bzip</i>, <i>gzip</i>, <i>lzop</i> or <i>none</i><i>. Defaults to </i><i>gzip</i>. Some explanation on the difference might be appropiate here. <i>bzip</i> (which uses bzip2) is slow but compresses the best, <i>gzip</i> is faster but offers less compression. <i>lzop</i> is the fastest of them all while offering very good compression. <i>none</i> is of course the fastest.  </dd> 
<dt><b>compression level</b></dt> 
<dd>Optional. Specify the compression level, it's an integer between 1 and 9 (inclusive), where 1 equals, fast operation, lousy compression and 9 means best compression, but slow. When omitted it defaults to 6. <p>Defaults to 6, which for all compression algorithms is the standard default.</p>  </dd> 
<dt><b>date spec</b></dt> 
<dd>Optional. The following formats are supported: <br/> <i>default</i> format will be 'DD-MM-YYYY' <br/> <i>iso</i> format will be 'YYYY-MM-DD' <br/> <i>american</i> format will be 'MM-DD-YYYYY'  </dd> 
<dt><b>dir</b></dt> 
<dd>Mandatory. Specify which directories or files should be backed up. You can also specify a single file, like <i>/usr/src/linux/.config</i>. <p>There can be up to 20 different directories specified. There can only be 1 dir statement per host.</p>  </dd> 
<dt><b>exclude</b></dt> 
<dd>Optional. Specify a list with a <i>regular</i> expressions that should be used to determine which files should <b>not</b> be backed up. See <i><a href="/docs/linux/man/7-regex/">regex</a>(7)</i> for more information about regular expressions. Also see the section <b>PATTERNS</b>.  </dd> 
<dt><b>force</b></dt> 
<dd>Optional, binary option. When 'on' a restore to / will be allowed.  </dd> 
<dt><b>free</b></dt> 
<dd>Optional. With <b>free</b> you can specify how much free space <i>must</i> be available on a partition. If this free space requirement is not met, <b>hdup</b> will not perform the backup. Takes an optional size modifier: 'k', 'm' or 'G'.  </dd> 
<dt><b>gpg</b></dt> 
<dd>Optional. The path to <b>gpg</b>. Defaults to the value of the configure script.  </dd> 
<dt><b>group</b></dt> 
<dd>Optional. Specify the group under which the archives must be stored. Defaults to whatever group 'user' belongs to.  </dd> 
<dt><b>include</b></dt> 
<dd>Optional. Specify a list with a <i>regular</i> expressions that should be used to determine which files should be backed up. See <i><a href="/docs/linux/man/7-regex/">regex</a>(7)</i> for more information about regular expressions. Also see the section <b>PATTERNS</b>. Included files take precedence on exclude files.  </dd> 
<dt><b>inherit</b></dt> 
<dd>Optional. Specify a list of <i>hosts</i> to inherit from. All keywords specified will either overwrite (for single items) or append (for lists) keywords for the current host. This allows creating specific host configurations out of common parts.  </dd> 
<dt><b>key</b></dt> 
<dd>Optional. Which file should be used as the encryption key. Both 'algorithm' and 'key' must be present. In the case where <b>algorithm</b> is <b>gpg</b> the user ID of the key must be specified here.  </dd> 
<dt><b>log</b></dt> 
<dd>Optional, binary option. When 'on' <b>hdup</b> will also log to syslog. All message will be logged under LOG_DAEMON with priority LOG_NOTICE. All errors are logged in the following format: <br/> FAILURE, &lt;hostname&gt;, &lt;error condition&gt; <p>Succes is reported as: <br/> SUCCESS, &lt;hostname&gt;, &lt;archive size&gt;, &lt;archive time&gt;</p> <p>If the backup is send to a remote system, &lt;archive size&gt; equals &quot;remote&quot;. If the operation is restore, then &lt;archive size&gt; equals &quot;restore&quot;.</p>  </dd> 
<dt><b>mcrypt</b></dt> 
<dd>Optional. The path to <b>mcrypt</b>. Defaults to the value of the configure script.  </dd> 
<dt><b>no history</b></dt> 
<dd>Optional, binary option. When 'on' <b>hdup</b> will store each archive in a directory called 'static' thereby not keeping any history of the archives. WARNING: this option is dangerous to use. When a backup fails and you did not copy the archives to some safe place you are left with no backups at all! A postrun script is provided in the examples directory of the hdup source, which copies the archives to a safe place. It is best to <i>NOT</i> use this option unless you know what you are doing. <p>Restoring such an archive can be accomplished by using the word 'static' as the restore date.</p>  </dd> 
<dt><b>nobackup</b></dt> 
<dd>Optional. The argument is a filename. When specified <b>hdup</b> looks for this file in the directories it backs up. If this file is found the current directory and <i>all</i> sub-directories are <i>excluded</i> from the backup.  </dd> 
<dt><b>one filesystem</b></dt> 
<dd>Optional, binary option. When 'on' <b>hdup</b> will stay in the local file system for each directory specified (with 'dir') when creating a backup.  </dd> 
<dt><b>overwrite</b></dt> 
<dd>Optional, binary option. When 'on' old archives are overwritten.  </dd> 
<dt><b>postrun</b></dt> 
<dd>Optional. Specify a command or script that be should run <i>after</i> <b>hdup</b> is finished with the backup. The following variables can be used as arguments: <br/> <i>%h</i> expands to the current host. <br/> <i>%a</i> expands to the full path of the archivename of the current backup. <br/> <i>%s</i> expands to the current scheme. <br/> <i>%u</i> expands to the username under which the archives are stored. <br/> <i>%e</i> expands to 'yes' when encryption is used, 'no' otherwise. <br/> <i>%c</i> expands to 'yes' when chunksize is used, 'no' otherwise. <br/> <i>%g</i> expands to the groupname under which the archives are stored. <p>Note: If the postrun script executes with errors the backup is <i>not</i> aborted. Note2: Any arguments not defined will be expanded to '-empty', without the quotes.</p>  </dd> 
<dt><b>prerun</b></dt> 
<dd>Optional. Specify a command or script that should run <i>before</i> <b>hdup</b> begins with the actual backup. The following variables can be used as arguments: <br/> <i>%h</i> expands to the current host. <br/> <i>%a</i> expands to the full path of the archivename of the current backup. <br/> <i>%s</i> expands to the current scheme. <br/> <i>%u</i> expands to the username under which the archives are stored. <br/> <i>%e</i> expands to 'yes' when encryption is used, 'no' otherwise. <br/> <i>%c</i> expands to 'yes' when chunksize is used, 'no' otherwise. <br/> <i>%g</i> expands to the groupname under which the archives are stored. <p>Note: If the prerun script executes with errors the backup IS aborted. Note2: Any arguments not defined will be expanded to '-empty', without the quotes.</p>  </dd> 
<dt><b>proto</b></dt> 
<dd>Optional. Specify the path of the program to use when transferring an archive to a remote host. Known to work is <b>ssh</b>. Defaults to the value of the configure script. <p>These programs must be able to be used as a filter and support the user@remotehost syntax.</p> <p>Note: Be aware that this value must also be defined in the remote <b>hdup</b> which is receiving the backup, although it is not used there. If you don't want to set it to 'ssh' you can use '/dev/null' or any other path.</p>  </dd> 
<dt><b>proto option</b></dt> 
<dd>Optional. Specify options that are given to the <b>proto</b> command in <b>hdup</b>. E.g. <i>proto option = -i /home/user/.ssh/identity -oProtocol=2</i>.  </dd> 
<dt><b>remote hdup</b></dt> 
<dd>Optional. If the @user@remotehost syntax is used this keyword specifies the location of the remote <b>hdup</b>.  </dd> 
<dt><b>remote hdup option</b></dt> 
<dd>Optional. If the @user@remotehost syntax is used this keyword specifies the options (like the location of the config file) that should be used by the remote <b>hdup</b>.  </dd> 
<dt><b>skip</b></dt> 
<dd>Optional, binary option. Depricated, it is always 'on'. When 'on' the backup directory is automaticly put in the exclude list and thus not backed up.  </dd> 
<dt><b>sparse</b></dt> 
<dd>Optional, binary option. Depricated, it is always 'on'. When 'on' hdup will use <b>tar</b>'s --sparse feature when backing up files.  </dd> 
<dt><b>tar</b></dt> 
<dd>Optional. The path to <b>tar</b>. Defaults to the value of the configure script. This <b>tar</b> must support the command line syntax of GNU tar.  </dd> 
<dt><b>tar option</b></dt> 
<dd>Optional. Specify some extra options to the <b>tar</b> executed by <b>hdup</b>. These options are given the tar and untar commands. No extra checking is done by <b>hdup</b> on these options.  </dd> 
<dt><b>user</b></dt> 
<dd>Optional. Specify the user under which the archives must be stored. Defaults to <i>operator</i>.  </dd>
</dl> <h2>PATTERNS</h2>
<p>The include and exclude keywords take regular expression as there input. There is one extra rule. If an expression ends with a slash '/' it is only applied to directories. A '/' in a different place is not handled special.</p>
<p>The whole pathname of a file or directory is used in the pattern matching. The pattern matching is <i>case sensitive</i>.</p>
 <h3>Examples</h3>
<p>To match all files ending with .txt use the pattern <i>.*.txt</i>. To match everything file under opt, use <i>^/opt</i>. To match a specific directory in /opt, use <i>^/opt/bla/</i>, note that this excludes all directories which start with this string.</p>
<p>If you want to match a single directory you must supply the full pathname and a leading, and closing '/'.</p>
<p>WHAT COMES FIRST include or exclude</p>
 <h2>AUTHOR</h2>
<p>Written by Miek Gieben. Wouter van Gils helped a lot with testing pre-release versions. User feedback is appreciated.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;hdup-user@miek.n&gt; or via the bugzilla at the homepage.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001-2005 Miek Gieben. This is free software. There is NO warrenty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
 <h2>SEE ALSO</h2>
<p><b>hdup</b>(1), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7).</p>
