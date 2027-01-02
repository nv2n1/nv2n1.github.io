---
title: "jets3t-synchronize(1)"
name: "jets3t-synchronize"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jets3t-synchronize/"
description: "jets3t-synchronize – synchronize local directories with an Amazon S3 account"
---

<p>jets3t-synchronize – synchronize local directories with an Amazon S3 account</p> <h2>SYNOPSIS</h2>
<dl> 
<dt>Synchronize the contents of a local directory with S3:</dt> 
<dd>jets3t-synchronize [options] UP &lt;S3path&gt; &lt;path1&gt; [[path2] .. [pathN]]</dd> 
<dt>Synchronize the contents of S3 with a local directory:</dt> 
<dd>jets3t-synchronize [options] DOWN &lt;S3path&gt; &lt;download_dir&gt;</dd>
</dl><h2>OVERVIEW</h2>
<p>jets3t-synchronize is a console (text mode) Java application for synchronizing directories on a computer with an Amazon S3 account.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays a brief summary with all options.</dd> 
<dt><b>-n</b>, <b>--noaction</b></dt> 
<dd>No action taken. No files will be changed locally or on S3, instead a report will be generating showing what will happen if the command is run without the -n option.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Runs quietly, without reporting on each action performed or displaying progress messages. The summary is still displayed.</dd> 
<dt><b>-p</b>, <b>--noprogress</b></dt> 
<dd>Runs somewhat quietly, without displaying progress messages. The action report and overall summary are still displayed.</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force tool to perform synchronization even when files are up-to-date. This may be useful if you need to update metadata or timestamps in S3.</dd> 
<dt><b>-k</b>, <b>--keepfiles</b></dt> 
<dd>Keep outdated files on destination instead of reverting/removing them. This option cannot be used with --nodelete.</dd> 
<dt><b>-d</b>, <b>--nodelete</b></dt> 
<dd>Keep files on destination that have been removed from the source. This option is similar to --keepfiles except that files may be reverted. This option cannot be used with --keepfiles.</dd> 
<dt><b>-m</b>, <b>--move</b></dt> 
<dd>Move items rather than merely copying them. Files on the local computer will be deleted after they have been uploaded to S3, or objects will be deleted from S3 after they have been downloaded. Be *very* careful with this option. This option cannot be used with --keepfiles.</dd> 
<dt><b>-b</b>, <b>--batch</b></dt> 
<dd>Download or upload files in batches, rather than all at once. Enabling this option will reduce the memory required to synchronize large buckets, and will ensure file transfers commence as soon as possible. When this option is enabled, the progress status lines refer only to the progress of a single batch.</dd> 
<dt><b>-s</b>, <b>--skipmetadata</b></dt> 
<dd>Skip the retrieval of object metadata information from S3. This will make the synch process much faster for large buckets, but it will leave jets3t-synchronize with less information to make decisions. If this option is enabled, empty files or directories will not be synchronized reliably. This option cannot be used with the --gzip or --crypto options.</dd> 
<dt><b>-g</b>, <b>--gzip</b></dt> 
<dd>Compress (GZip) files when backing up and decompress gzipped files when restoring.</dd> 
<dt><b>-c</b>, <b>--crypto</b></dt> 
<dd>Encrypt files when backing up and decrypt encrypted files when restoring. If this option is specified the properties must contain a password.</dd> 
<dt><b>--properties</b> <i>filename</i></dt> 
<dd>Load the synchronizer app properties from the given file rather than from a synchronizer.properties file in the classpath.</dd> 
<dt><b>--credentials</b> <i>filename</i></dt> 
<dd>Load your AWS credentials from an encrypted file, rather than from the synchronizer.properties file. This encrypted file can be created using the Cockpit application, or the JetS3t API library.</dd> 
<dt><b>--acl</b> <i>ACL_string</i></dt> 
<dd>Specifies the Access Control List setting to apply. This value must be one of: PRIVATE, PUBLIC_READ, PUBLIC_READ_WRITE. This setting will override any acl property specified in the synchronize.properties file</dd> 
<dt><b>--reportlevel</b> <i>level</i></dt> 
<dd>A number that specifies how much report information will be printed: <p>0 - no report items will be printed (the summary will still be printed).</p> <p>1 - only actions are reported</p> <p>[Prefixes N, U, D, R, F, M]</p> <p>2 - differences &amp; actions are reported</p> <p>[Prefixes N, U, D, R, F, M, d, r]</p> <p>3 - DEFAULT: all items are reported</p> <p>[Prefixes N, U, D, R, F, M, d, r, -]</p> </dd>
</dl> <h2>NOTES</h2>
<p>Required properties can be provided via: a file named <i>synchronize.properties</i> in the classpath (or <i>/etc/jets3t/synchronize.properties</i>), a file specified with the --properties option, or by typing them in when prompted on the command line. Required properties are:</p>
<dl> 
<dt>accesskey: Your AWS Access Key (Required)</dt> 
 
<dt>secretkey: Your AWS Secret Key (Required)</dt> 
 
<dt>password: Encryption password (only required when using crypto)</dt> 

</dl>
<p>Properties specified in this file will override those in <i>jets3t.properties</i> (or in <i>/etc/jets3t/jets3t.properties</i>).</p> <h2>REPORT</h2>
<p>Report items are printed on a single line with an action flag followed by the relative path of the file or S3 object. The report legend follows:</p>
<p>N: A new file/object will be created</p>
<p>U: An existing file/object has changed and will be updated</p>
<p>D: A file/object existing on the target does not exist on the source and will be deleted.</p>
<p>d: A file/object existing on the target does not exist on the source but because the --keepfiles or --nodelete option was set it was not deleted.</p>
<p>R: An existing file/object has changed more recently on the target than on the source. The target version will be reverted to the older source version</p>
<p>r: An existing file/object has changed more recently on the target than on the source but because the --keepfiles option was set it was not reverted.</p>
<p>-: A file is identical between the local system and S3, no action is necessary.</p>
<p>F: A file identical locally and in S3 was updated due to the Force option.</p>
<p>M: The file/object will be moved (deleted after it has been copied to/from S3).</p> <h2>SEE ALSO</h2>
<p>http://jets3t.s3.amazonaws.com/applications/synchronize.html</p>
