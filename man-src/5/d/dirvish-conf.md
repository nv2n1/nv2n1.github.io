---
title: "dirvish.conf(5)"
name: "dirvish-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dirvish-conf/"
description: "dirvish.conf – dirvish configuration file."
---

<p>dirvish.conf – dirvish configuration file.</p> <h2>DESCRIPTION</h2>
<p>The dirvish.conf file provides configuration information and default values for dirvish.</p>
<p>The file format is fairly simple. Each option requires either a single-value or a list of values and unless otherwise indicated must be specified according to its expected type. Single value options are specified by lines of the form <b>option: value</b>. Options expecting list must be specified in a multi-line format as shown here where the lines specifying values are indented by any kind of whitespace even if only one value is being specified. <br/> <b></b> <br/>
</p>
<pre>option:
value1
value2
.
.
.
valueN
</pre><p><br/>
Each value must be provided on its own line. Any leading and trailing whitespace is discarded. Options whose names with an initial capital (ex: Foo) are discarded by dirvish itself but may be used by support utilities. Blank lines are ignored.</p><p>While this simplistic format may allow for configuration errors it allows arbitrary options to be declared that custom support scripts could use.</p>
<p>A <b>#</b> introduces a comment to the end of the line.</p>
<p>On startup the dirvish utilities will first load a master dirvish.conf file. <b>/etc/dirvish.conf</b> will be tried first but if not present <b>/etc/dirvish/master.conf</b> will be tried.</p>
<p>During installation dirvish may have been configured expect the system-wide configuration files in some location other than /etc/dirvish.</p>
<p>Multiple configuration files will be loaded by the <b>--config</b>, <b>--vault</b> and <b>--branch</b> command-line options as well as the <b>config:</b> and <b>client:</b> configuration parameters. To prevent looping each configuration file can only be loaded once.</p>
 <h2>DIRVISH OPTIONS</h2>
<p>Like the command line each option may be specified any number of times. Those options that expect lists will accumulate all of their arguments and for single value options each specification will override the ones before.</p>
<p>Boolean values need to specified as <b>1</b> or <b>0</b> or may be specified using <b>SET</b> or <b>UNSET</b>. Some Boolean values are set by default and must be explicitly unset if unwanted.</p>
<p>Each option is marked here with one of (B) for Boolean, (S) single value, (L) list or (0) other.</p>

<dl> 
<dt><b>SET</b><i> option option ...</i><b> (O)</b></dt> 
 
<dt><b>UNSET</b><i> option option ...</i><b> (O)</b></dt> 
<dd>Set or unset one or more boolean options. <p>NOTE: The SET and UNSET directives do not use colons &lt;:&gt;.</p> </dd> 
<dt><b>RESET</b><i> option</i><b> (O)</b></dt> 
<dd>Reset a list option so that it contains no values. <p>This may be used to start specification of the option.</p> <p>NOTE: The RESET directive does not use a colon &lt;:&gt;.</p> </dd> 
<dt><b>bank:</b> (L)</dt> 
<dd>Specify paths to directories containing vaults. <p>A <i>bank</i> is a directory containing one or more <i>vault</i>s. The system supports multiple <i>bank</i>s so that filesystem mount-points can be managed more effectively.</p> <p>When a <i>vault</i> is specified the <i>bank</i>s will be searched in list order until the <i>vault</i> is found. This way <i>vault</i>s can be moved between <i>bank</i>s or added without having to update a master index.</p> <p>Multiple <b>bank:</b> values will accumulate.</p> </dd> 
<dt><b>branch:</b><i> branch_name</i><b> (S)</b></dt> 
<dd>Specify a <i>branch</i> to use. <p>A <i>branch</i> is a sequence of <i>image</i>s.</p> <p>This also specifies a default value for <b>reference:</b>.</p> <p>Setting this in a config file may cause the command line option to be overridden. Use <b>branch-default:</b> instead.</p> </dd> 
<dt><b>branch-default:</b><i> branch_name</i><b> (S)</b></dt> 
<dd>Specify a default <i>branch</i> to use.</dd> 
<dt><b>btrfs:</b><i> (B)</i><b> </b></dt> 
<dd>If true, use btrfs snapshots instead of hardlinked trees.</dd> 
<dt><b>client:</b><i> [username@]client_name</i><b> (S)</b></dt> 
<dd>specify a client to back up. <p>Setting this to the same value as hostname will cause dirvish to do a local copy and stay off the network. This automatically invokes <b>whole-file</b>.</p> <p>The first time this parameter is set <b>/etc/dirvish/<i>client_name</i></b> or <b>/etc/dirvish/<i>client_name</i>.conf</b> will be loaded.</p> </dd> 
<dt><b>checksum:</b> (B)</dt> 
<dd>Force the checksum comparison of file contents even when the inode fails to indicate a change has occurred. <p>Default value: <b>0</b></p> </dd> 
<dt><b>config:</b><i> filename</i><b> (S)</b></dt> 
<dd>Load configuration file. <p>Similar to #include, <i>filename</i> or <i>filename</i><b>.conf</b> will be loaded immediately.</p> <p>If <i>filename</i> is a relative path it will be looked for in the vault and then the system-wide configuration directories.</p>  </dd> 
<dt><b>devices:</b> (B)</dt> 
<dd>If this is unset device special files will be excluded from backups. <p>This may need to be unset when doing backups of where the client OS uses device numbers or types unsupported by the server OSs or where the presence of device nodes in the vault present a security issue.</p>  </dd> 
<dt><b>exclude:</b> (L)</dt> 
<dd>Specify a filename patterns to exclude. <p>Patterns are based on shell glob with some enhancements.</p> <p>See <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for more details.</p> <p>Multiple <b>exclude:</b> values will accumulate.</p> </dd> 
<dt><b>file-exclude:</b><i> filename</i><b> (S)</b></dt> 
<dd>Load a set of patterns from a file. <p>If <i>filename</i> is a relative path it will be looked for in the vault and then the system-wide configuration directories.</p> </dd> 
<dt><b>expire:</b><i> expire_date</i><b> (S)</b></dt> 
<dd>Specify a time for the <i>image</i> to expire. <p>This does not actually expire anything. What it does do is add an <b>Expire:</b> option to the <i>image</i> summary file with the absolute time appended so that <b>dirvish-expire</b> can automate old <i>image</i> removal.</p> <p>Setting this in a config file may cause the command line option to be overridden. Use <b>expire-rule: </b>and<b> expire-default:</b> instead.</p> <p>See <b>Time::ParseDate(3pm)</b> for more details.</p> </dd> 
<dt><b>expire-default:</b><i> expire_date</i><b> (S)</b></dt> 
<dd>Specify a default expiration time. <p>This value will only be used if expire is not set and expire-rule doesn't have a match.</p> </dd> 
<dt><b>expire-rule:</b> (L)</dt> 
<dd>specify rules for expiration. <p>Rules are specified similar to crontab or in <b>Time::Period</b>format<b>.</b></p> <p>See <b>EXPIRE RULES</b> for more details.</p> <p>Multiple <b>expire-rule:</b> values will accumulate.</p> </dd> 
<dt><b>image:</b><i> image_name</i><b> (S)</b></dt> 
<dd>Specify a name for the <i>image</i>. <p><i>image_name</i> is passed through <b>POSIX::strftime</b></p> <p>Setting this in a config file may cause the command line option to be overridden. Use <b>image-default:</b> instead.</p> <p>See <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> for more details.</p> </dd> 
<dt><b>image-default:</b><i> image_name</i><b> (S)</b></dt> 
<dd>Set the default <i>image_name</i>. <p>This value will only be used if <b>image:</b> is not set.</p> </dd> 
<dt><b>image-perm:</b><i> octal_mode</i><b> (S)</b></dt> 
<dd>Set the permissions for the <i>image</i>. <p>While the <i>image</i> is being created the <i>image</i> directory permissions will be <b>0700</b>. After completion it will be changed to <i>octal_mode</i> or <b>0755</b>.</p> <p>See <b><a href="/docs/linux/man/1-chmod/">chmod</a>(1) and <a href="/docs/linux/man/2-umask/">umask</a>(2)</b> for more details.</p> </dd> 
<dt><b>image-time:</b><i> parsedate_expression</i><b> (S)</b></dt> 
<dd>Time to use when creating the <i>image</i> name. <p>If an absolute time without a date is provided it will be forced into the past.</p> <p>If this isn't set the current time will be used.</p> <p>See <b>Time::ParseDate(3pm)</b> for more details.</p> </dd> 
<dt><b>image-temp:</b><i> dirname</i><b> (S)</b></dt> 
<dd>Temporary directory name to use for new <i>image</i>. This allows you to have <i>image</i>s created with the same directory name each run so that automatic processes can access them. <p>The next time an image is made on the <i>branch</i> this option will cause the directory to be renamed to its official name.</p> </dd> 
<dt><b>index: none|text|gzip|bzip2 (S)</b></dt> 
<dd>Create an index file listing all files in the <i>image</i>. <p>The index file will be created using <b>find -ls</b> so the list will be in the same format as <b>ls</b>-dils with paths converted to reflect the source location.</p> <p>If index is set to bzip2 or gzip or a path to one the index file will be compressed accordingly.</p> <p>This index will be used by <b>dirvish-locate</b> to locate versions of files. See <b>dirvish-locate(8)</b> for more details.</p> </dd> 
<dt><b>init:</b> (B)</dt> 
<dd>Create an initial <i>image</i>. <p>Turning this on will prevent backups from being incremental.</p> </dd> 
<dt><b>log: text|gzip|bzip2 (S)</b></dt> 
<dd>Specify format for the image log file. <p>If <b>log</b> is set to bzip2 or gzip or a path to one the log file will be compressed accordingly.</p> </dd> 
<dt><b>meta-perm:</b><i> octal-mode</i><b> (S)</b></dt> 
<dd>Set the permissions for the <i>image</i> meta-data files. <p>If this value is set the permissions of the meta-data files in the <i>image</i> will be changed after the <i>image</i> is created. Otherwise the active umask will prevail.</p> <p>SECURITY NOTE: The log, index, and error files contain lists of files. It may be possible that filenames themselves may be or contain confidential information so uncontrolled access may constitute a security weakness.</p> <p>See <b><a href="/docs/linux/man/1-chmod/">chmod</a>(1) and <a href="/docs/linux/man/2-umask/">umask</a>(2)</b> for more details.</p> </dd> 
<dt><b>numeric-ids:</b> (B)</dt> 
<dd>Use numeric uid/gid values instead of looking up user/group names for setting permissions. <p>See <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for more details.</p> <p>Default value: <b>1</b></p> </dd> 
<dt><b>password-file:</b><i> filepath</i><b> (S)</b></dt> 
<dd>Specify file containing password for connection to an <b>rsync</b> daemon on backup client. <p>This is not useful for remote shell passwords.</p> <p>See <b>--password-file</b> in <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for more details.</p> </dd> 
<dt><b>permissions:</b> (B)</dt> 
<dd>Preserve file permissions. If this is unset permissions will not be checked or preserved. <p>With rsync version 2.5.6 not preserving permissions will break the linking. Only unset this if you are running a later version of rsync.</p> <p>See <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for more details.</p> <p>Default value: <b>1</b></p> </dd> 
<dt><b>pre-server:</b><i> shell_command</i><b> (S)</b></dt> 
 
<dt><b>pre-client:</b><i> shell_command</i><b> (S)</b></dt> 
 
<dt><b>post-client:</b><i> shell_command</i><b> (S)</b></dt> 
 
<dt><b>post-server:</b><i> shell_command</i><b> (S)</b></dt> 
<dd>Execute <i>shell_command</i> on client or server before or after making backup. <p>The client commands are run on the client system using the remote shell command (see the <b>rsh</b>: parameter).</p> <p>The order of execution is <b>pre-server</b>, <b>pre-client</b>, <b>rsync</b>, <b>post-client</b>, <b>post-server</b>. The <i>shell_command</i> will be passed through <b><a href="/docs/linux/man/3-strftime/">strftime</a>(3)</b> to allow date strings to be expanded.</p> <p>Each pre or post <i>shell_command</i>s will be run with these environment variables <b>DIRVISH_SERVER</b>, <b>DIRVISH_CLIENT,</b> <b>DIRVISH_SRC</b>, <b>DIRVISH_DEST</b> and <b>DIRVISH_IMAGE</b> set. The current directory will be <b>DIRVISH_SRC</b> on the client and <b>DIRVISH_DEST</b> on the server. If there are any exclude patterns defined the <b>pre-server</b> shell command will also have the exclude file's path in <b>DIRVISH_EXCLUDE</b> so it may read or modify the exlude list.</p> <p><small>STDOUT from each</small> <i>shell_command</i> will be written to the <i>image</i> log file.</p> <p>The exit status of each script will be checked. Non-zero values will be recognised as failure and logged. Failure of the <b>pre-server</b> command will halt all further action. Failure of the <b>pre-client</b> command will prevent the rsync from running and the <b>post-server</b> command, if any, will be run.</p> <p>Post <i>shell_command</i>s will also have <b>DIRVISH_STATUS</b> set to <b>success</b>, <b>warning</b>, <b>error</b>, or <b>fatal error</b>.</p> <p>This is useful for multiple things. The client <i>shell_command</i>s can be used to stop and start services so their files can be backed up safely. You might use <b>post-server:</b> to schedule replication or a tape backup of the new <i>image</i>. Use your imagination.</p> </dd> 
<dt><b>reference:</b><i> branch_name|image_name</i><b> (S)</b></dt> 
<dd>Specify an existing <i>image</i> or a <i>branch</i> from which to create the new <i>image</i>. <p>If a <i>branch_name</i> is specified, the last existing <i>image</i> from its history file will be used. A <i>branch</i> will take precedence over an <i>image</i> of the same name.</p> <p>If this isn't specified the <i>branch</i> name will be used as a default value.</p> </dd> 
<dt><b>rsh:</b><i> command</i><b> (S)</b></dt> 
<dd>Remote shell utility. <p>This can be used to specify the location of <b>ssh</b> or <b>rsh</b> and/or to provide addition options for said utility such as <b>-p</b><i> port</i><b> </b> for <b>ssh</b> to use an alternate port number.</p> <p>If not specified <b>ssh</b> will be used.</p> <p>This remote shell command will be used not only as the default rsync transport but also for any <b>pre-client</b> and <b>post-client</b> commands.</p> </dd> 
<dt><b>rsync:</b><i> command</i><b> (S)</b></dt> 
<dd>Path to rsync executable on the server.</dd> 
<dt><b>rsync-client:</b><i> command</i><b> (S)</b></dt> 
<dd>Path to rsync executable on the client.</dd> 
<dt><b>rsync-option:</b> (L)</dt> 
<dd>Specify additional options for the rsync command. <p>Only one option per list item is supported.</p> <p>This allows you to use rsync features that are not directly supported by <b>dirvish</b>. Where <b>dirvish</b> does support an rsync feature it is probably better to use the the <b>dirvish</b> supplied mechanism for setting it.</p> <p>Multiple <b>rsync-option:</b> values will accumulate.</p> </dd> 
<dt><b>sparse:</b> (B)</dt> 
<dd>Try to handle sparse files efficiently so they take up less space in the <i>vault</i>. <p>NOTE: Some filesystem types may have problems seeking over null regions.</p> </dd> 
<dt><b>speed-limit:</b><i> Mbps</i><b> (S)</b></dt> 
<dd>Specify a maximum transfer rate. <p>This allows you to limit the network bandwidth consumed. The value is specified in approximate Mega-bits per second which correlates to network transport specifications. An adaptive algorithm is used so the actual bandwidth usage may exceed <i>Mbps</i> occasionally.</p> <p>See <b>--bwlimit</b> in <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for more details.</p> </dd> 
<dt><b>stats:</b> (B)</dt> 
<dd>Have rsync report transfer statistics. <p>See <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> for more details.</p> <p>Default value: <b>1</b></p> </dd> 
<dt><b>summary: short|long</b> (S)</dt> 
<dd>Specify summary format. <p>A short summary will only include final used values. A long summary will include all configuration values.</p> <p>With long format you custom options in the configuration files will appear in the summary.</p> <p>The default is short.</p> </dd> 
<dt><b>tree:</b><i> path [alias]</i><b> (S)</b></dt> 
<dd>Specify a directory path on the client to backup. <p>If <i>path</i> is prefixed with a colon the transfer will be done from an <b>rsync</b> daemon on the client otherwise the transfer will be done through a remote shell process.</p> <p>The optional <i>alias</i> specifies the path that should appear in the index so <b>dirvish-locate</b> will report paths consistant with common usage. This can help reduce confusion when dealing with users unfamiliar with the physical topology of their network provided files.</p> </dd> 
<dt><b>no-run:</b> (B)</dt> 
<dd>Don't actually do anything. <p>Process all configuration files, options and tests then produce a summary/configuration file on standard output and exit.</p> <p>I can't think why you would do this in a configuration file but if you want to shoot yourself in the foot, be my guest.</p> </dd> 
<dt><b>vault:</b><i> vault</i><b> (S)</b></dt> 
<dd>Specify the <i>vault</i> to store the <i>image</i> in. <p>Although multiple <i>vault</i>s may share a filesystem a given <i>vault</i> cannot span filesystems. For filesystem purposes the <i>vault</i> is the level of atomicity.</p> <p>This will seldom be specified in a configuration file.</p> </dd> 
<dt><b>whole-file:</b> (B)</dt> 
<dd>Transfer whole files instead of just the parts that have changed. <p>This may be slightly faster for files that have more changed than left the same such as compressed or encrypted files. In most cases this will be slower when transferring over the network but will use less CPU resources. This will be faster if the transfers are not over the network or when the network is faster than the destination disk subsystem.</p> </dd> 
<dt><b>xdev:</b> (B)</dt> 
<dd>Do not cross mount-points when traversing the tree on the client.</dd> 
<dt><b>zxfer:</b> (B)</dt> 
<dd>Enable compression on data-transfer.</dd>
</dl> <h2>SCHEDULING OPTIONS</h2>
<dl> 
<dt><b>Dirvish:</b><i> path</i><b> (S)</b></dt> 
<dd>Location of dirvish executable. <p>If not set defaults to <b>dirvish</b>.</p> </dd> 
<dt><b>Runall:</b> (L)</dt> 
<dd>Specify <i>branch</i>es to be scheduled for automated backups. Each value is specified in the form <br/> vault:branch [image_time] <p>If image_time is set here it will be used.</p> <p>This option can only be set in the master configuration file and multiple values will accumulate.</p> </dd>
</dl> <h2>EXPIRE RULES</h2>
<p>Expire rules is a list of rules used to determine an expiration time for an <i>image</i>.</p>
<p>The last rule that matches will apply so list order is significant. This allows rules to be set in client, <i>vault</i> and <i>branch</i> configuration files to override rules set in the master configuration file without having to use <b>RESET</b>. In most cases it is better to use a <b>expire-default:</b> value than to define a rule that matches all possible times.</p>
<p>Each rule has an pattern expression against which the current time is compared followed by a date specifier in <b>Time::ParseDate</b> format. See <b>Time::ParseDate(3pm)</b> for more details.</p>
<p>A matching rule with an empty/missing date specifier or specifying <b>never</b> will result in no expiration.</p>
<p>The time pattern expression may be in either <b>crontab</b> or in <b>Time::Period</b> format. See <b><a href="/docs/linux/man/5-crontab/">crontab</a>(5) and Time::<a href="/docs/linux/man/3-period/">Period</a>(3pm)</b> for more details.</p>
<p>The crontab formated patterns are converted to <b>Time::Period</b> format so the limitations and extensions for the specification of option values of <b>Time::Period</b> apply to the <b>crontab</b> format as well. Most notable is that the days of the week are numbered <b>1</b>-<b>7</b> for <b>sun</b>-<b>sat</b> so <b>0</b> is not a valid wday but <b>sat</b> <br/> is.</p>
<p>Here are two equivalent examples of an expire-rule list.</p>

<pre>	expire-default: +5 weeks
	expire-rule:
	#MIN	HR	DOM	MON		DOW	EXPIRE
	*	*	*	*		1	+3 months
	*	*	1-7	*		su	+1 year
	*	*	1-7	1,4,7,10	1	never
	*	10-20	*	*		*	+10 days
or:
	wd { sun }	+3 months
	wd { sun } md { 1-7 }	+1 year
	wd { 1 } md { 1-7 } mo { 1,4,7,10 }	never
	hr { 10-20 }	+10 days
</pre>
<p>This describes is an aggressive retention schedule. If the nightly backup is made dated the 1st Sunday of each quarter it is is kept forever, the 1st Sunday of any other month is kept for 1 year, all other Sunday's are kept for 3 months, the remaining nightlies are kept for 5 weeks. In addition, if the backup is made between 10AM and 8PM it will expire after 10 days. This would be appropriate for someone with a huge backup server who is so paranoid he makes two backups per day. The other possibility for the hour spec would be for ad-hoc special backups to have a default that differs from the normal dailies.</p>
<p>It should be noted that all expiration rules will do is to cause dirvish to put an <b>Expire:</b> option in the summary file. The <b>dirvish-expire</b> utility will have to be run to actually delete any expired <i>image</i>s.</p>
 <h2>FILES</h2>
<dl> 
<dt><b>/etc/dirvish/master.conf</b></dt> 
<dd>alternate master configuration file.</dd> 
<dt><b>/etc/dirvish.conf</b></dt> 
<dd>master configuration file.</dd> 
<dt><b>/etc/dirvish/<i>client</i>[.conf]</b></dt> 
<dd>client configuration file.</dd> 
<dt><i>bank/vault/</i><b>dirvish/default[.conf]</b></dt> 
<dd>default vault configuration file.</dd> 
<dt><i>bank/vault/<b>dirvish</b>/branch</i><b>[.conf]</b></dt> 
<dd>branch configuration file.</dd> 
<dt><i>bank/vault/<b>dirvish</b>/branch</i><b>.hist</b></dt> 
<dd>branch history file.</dd> 
<dt><i>bank/vault/image/</i><b>summary</b></dt> 
<dd>image creation summary.</dd> 
<dt><i>bank/vault/image/</i><b>log</b></dt> 
<dd>image creation log.</dd> 
<dt><i>bank/vault/image/</i><b>tree</b></dt> 
<dd>actual image of source directory tree.</dd> 
<dt><i>bank/vault/image/</i><b>rsync_error</b></dt> 
<dd>Error output from rsync if errors or warnings were detected.  </dd>
</dl> <h2>SEE ALSO</h2>
<pre>dirvish(8)
dirvish-expire(8)
dirvish-runall(8)
dirvish-locate(8)
ssh(1),
rsync(1)
Time::ParseDate(3pm)
strftime(3)</pre> <h2>AUTHOR</h2>
<p>Dirvish was created by J.W. Schultz of Pegasystems Technologies.</p> <h2>BUGS</h2>
<p>Rsync version 2.5.6 has a bug so that unsetting the <b>perms</b> option will not disable testing for permissions. Disabling perms will break image linking.</p>
<p>Options set in configuration files will override command line options that have been set before the file is read. This behaviour while consistent may confuse users. For this reason the more frequently used command line options have options paired with a <i>default</i> option so the order of specification will be more forgiving. It is recommended that where such default options exist in configuration files they should be preferred over the primary option.</p>
<p>It is possible to specify almost any command line option as a option. Some of them just don't make sense to use here.</p>
