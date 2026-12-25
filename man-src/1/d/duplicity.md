---

title: "duplicity(1)"
name: "duplicity"
section: "1"
letter: "d"
url: "/docs/linux/man/1-duplicity/"
description: "duplicity – Encrypted incremental backup to local or remote storage."
---

<p>duplicity – Encrypted incremental backup to local or remote storage.</p>
 <h2>SYNOPSIS</h2>
<p>For detailed descriptions for each action see chapter ACTIONS.</p><p>duplicity [backup|full|incremental] [options] source_directory target_url</p><p>duplicity verify [options] [--compare-data] [--path-to-restore &lt;relpath&gt;] [--time time] source_url target_directory</p><p>duplicity collection-status [options] [--file-changed &lt;relpath&gt;] [--show-changes-in-set &lt;index&gt;] [--jsonstat] target_url</p><p>duplicity list-current-files [options] [--time time] target_url</p><p>duplicity [restore] [options] [--path-to-restore &lt;relpath&gt; | file selection options] [--time time] source_url target_directory</p><p>duplicity remove-older-than &lt;time&gt; [options] [--force] target_url</p><p>duplicity remove-all-but-n-full &lt;count&gt; [options] [--force] target_url</p><p>duplicity remove-all-inc-of-but-n-full &lt;count&gt; [options] [--force] target_url</p><p>duplicity cleanup [options] [--force] target_url</p><h2>DESCRIPTION</h2>
<p>Duplicity incrementally backs up files and folders into tar-format volumes encrypted with GnuPG and places them to a remote (or local) storage backend. See chapter <b>URL FORMAT</b> for a list of all supported backends and how to address them. Because duplicity uses librsync, incremental backups are space efficient and only record the parts of files that have changed since the last backup. Currently duplicity supports deleted files, full Unix permissions, uid/gid, directories, symbolic links, fifos, etc., but not hard links.</p>
<p>If you are backing up the root directory /, remember to --exclude /proc, or else duplicity will probably crash on the weird stuff in there.</p>
 <h2>EXAMPLES</h2>
<p>Here is an example of a backup, using sftp to back up /home/me to some_dir on the other.host machine:</p>

<p>duplicity /home/me sftp://uid@other.host/some_dir</p>
<p>If the above is run repeatedly, the first will be a full backup, and subsequent ones will be incremental. To force a full backup, use the <i>full</i> action:</p>

<p>duplicity full /home/me sftp://uid@other.host/some_dir</p>
<p>or enforcing a full every other time via <i>--full-if-older-than &lt;time&gt;</i> , e.g. a full every month:</p>

<p>duplicity --full-if-older-than 1M /home/me sftp://uid@other.host/some_dir</p>
<p>Now suppose we accidentally delete /home/me and want to restore it the way it was at the time of last backup:</p>

<p>duplicity sftp://uid@other.host/some_dir /home/me</p>
<p>Duplicity enters restore mode because the URL comes before the local directory. If we wanted to restore just the file &quot;Mail/article&quot; in /home/me as it was three days ago into /home/me/restored_file:</p>

<p>duplicity -t 3D --path-to-restore Mail/article sftp://uid@other.host/some_dir /home/me/restored_file</p>
<p>The following action compares the latest backup with the current files:</p>

<p>duplicity verify sftp://uid@other.host/some_dir /home/me</p>
<p>Finally, duplicity recognizes several include/exclude options. For instance, the following will backup the root directory, but exclude /mnt, /tmp, and /proc:</p>

<p>duplicity --exclude /mnt --exclude /tmp --exclude /proc / file:///usr/local/backup</p>
<p>Note that in this case the destination is the local directory /usr/local/backup. The following will backup only the /home and /etc directories under root:</p>

<p>duplicity --include /home --include /etc --exclude '**' / file:///usr/local/backup</p>
<p>Duplicity can also access a repository via ftp. If a user name is given, the environment variable BACKEND_PASSWORD is read to determine the password:</p>

<p>BACKEND_PASSWORD=mypassword duplicity /local/dir ftp://user@other.host/some_dir</p> <h2>ACTIONS</h2>
<p>Duplicity uses actions, which can be given in long or in short form and finetuned with options. <br/> The actions 'backup' or 'restore' can be implied from the order local path and remote url are given. Other actions need to be given explicitly. For the rare case that the local path may be a valid duplicity action name you may append a '/' to the local path name so it can no longer be mistaken for an action.</p>

<p><b>NOTE:</b> The following explanations explain some but <b>not</b> all options that can be used in connection with that action. Consult the OPTIONS section for more detailed descriptions.</p>

<dl> 
<dt><b>backup, bu </b><i>&lt;folder&gt; &lt;url&gt;</i></dt> 
<dd>Perform a backup. Duplicity automatically performs an incremental backup if old signatures can be found. Else a new backup chain is started.  </dd> 
<dt><b>full, fb </b><i>&lt;folder&gt; &lt;url&gt;</i></dt> 
<dd>Perform a full backup. A new backup chain is started even if signatures are available for an incremental backup.  </dd> 
<dt><b>incremental, ib </b><i>&lt;folder&gt; &lt;url&gt;</i></dt> 
<dd>If this is requested an incremental backup will be performed. Duplicity will abort if no old signatures can be found.  </dd> 
<dt><b>verify, vb </b><i>[--compare-data] [--time &lt;time&gt;] [--path-to-restore &lt;rel_path&gt;] &lt;url&gt; &lt;local_path&gt;</i></dt> 
<dd>Verify tests the integrity of the backup archives at the remote location by downloading each file and checking both that it can restore the archive and that the restored file matches the signature of that file stored in the backup, i.e. compares the archived file with its hash value from archival time. Verify does not actually restore and will not overwrite any local files. Duplicity will exit with a non-zero error level if any files do not match the signature stored in the archive for that file. On verbosity level 4 or higher, it will log a message for each file that differs from the stored signature. Files must be downloaded to the local machine in order to compare them. Verify does not compare the backed-up version of the file to the current local copy of the files unless the --compare-data option is used (see below). <br/> The <i>--path-to-restore</i> option restricts verify to that file or folder. The <i>--time</i> option allows one to select a backup to verify. The <i>--compare-data</i> option enables data comparison (see below).  </dd> 
<dt><b>collection-status, st </b><i>[--file-changed &lt;relpath&gt;] [--show-changes-in-set &lt;index&gt;] &lt;url&gt;</i></dt> 
<dd>Summarize the status of the backup repository by printing the chains and sets found, and the number of volumes in each. <br/> The <i>--file-changed</i> option summarizes the changes to the file (in the most recent backup chain). The <i>--show-changes-in-set</i> option summarizes all the file changes in the index:th backup set (where index 0 means the latest set, 1 means the next to latest, etc.). <i>--jsonstat</i> prints the changes in json format and statistics from the jsonstat files if the backups were created with --jsonstat. If &lt;index&gt; is set to -1 statistics for the whole backup chain printed  </dd> 
<dt><b>list-current-files, ls </b><i>[--time &lt;time&gt;] &lt;url&gt;</i></dt> 
<dd>Lists the files contained in the most current backup or backup at time. The information will be extracted from the signature files, not the archive data itself. Thus the whole archive does not have to be downloaded, but on the other hand if the archive has been deleted or corrupted, this action will not detect it.  </dd> 
<dt><b>restore, rb </b><i>[--path-to-restore &lt;relpath&gt; | file selection options] [--time &lt;time&gt;] &lt;url&gt; &lt;target_folder&gt;</i></dt> 
<dd>You can restore the full monty or selected folders/files from a specific time. Use the relative path as it is printed by <b>list-current-files</b>. <br/> For pattern-based restore filtering, file selection options such as <b>--include</b>, <b>--exclude</b>, <b>--include-regexp</b>, and <b>--exclude-regexp</b> also match paths relative to the archive root, as printed by <b>list-current-files</b>. These file selection options cannot be combined with <b>--path-to-restore</b>. Usually not needed as duplicity enters restore mode when it detects that the URL comes before the local folder.  </dd> 
<dt><b>remove-older-than, ro </b><i>&lt;time&gt; [--force] &lt;url&gt;</i></dt> 
<dd>Delete all backup sets older than the given time. Old backup sets will not be deleted if backup sets newer than <i>time</i> depend on them. See the <b>TIME FORMATS</b> section for more information. Note, this action cannot be combined with backup or other actions, such as cleanup. Note also that <i>--force</i> will be needed to delete the files instead of just listing them.  </dd> 
<dt><b>remove-all-but-n-full, ra </b><i>&lt;count&gt; [--force] &lt;url&gt;</i></dt> 
<dd>Delete all backups sets that are older than the count:th last full backup (in other words, keep the last <i>count</i> full backups and associated incremental sets). <i>count</i> must be larger than zero. A value of 1 means that only the single most recent backup chain will be kept. Note that <i>--force</i> will be needed to delete the files instead of just listing them.  </dd> 
<dt><b>remove-all-inc-of-but-n-full, ri </b><i>&lt;count&gt; [--force] &lt;url&gt;</i></dt> 
<dd>Delete incremental sets of all backups sets that are older than the count:th last full backup (in other words, keep only old full backups and not their increments). <i>count</i> must be larger than zero. A value of 1 means that only the single most recent backup chain will be kept intact. Note that <i>--force</i> will be needed to delete the files instead of just listing them.  </dd> 
<dt><b>cleanup, cl </b><i>[--force] &lt;url&gt;</i></dt> 
<dd>Delete the extraneous duplicity files on the given backend. Non-duplicity files, or files in complete data sets will not be deleted. This should only be necessary after a duplicity session fails or is aborted prematurely. Note that <i>--force</i> will be needed to delete the files instead of just listing them.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--allow-source-mismatch</b></dt> 
<dd>Do not abort on attempts to use the same archive dir or remote backend to back up different directories. duplicity will tell you if you need this switch.  </dd> 
<dt><b>--archive-dir </b><i>path</i></dt> 
<dd>The archive directory.  </dd>
</dl>
<p><b>NOTE:</b> This option changed in 0.6.0. The archive directory is now necessary in order to manage persistence for current and future enhancements. As such, this option is now used only to change the location of the archive directory. The archive directory should <b>not</b> be deleted, or duplicity will have to recreate it from the remote repository (which may require decrypting the backup contents).</p><p>When backing up or restoring, this option specifies that the local archive directory is to be created in <i>path</i>. If the archive directory is not specified, the default will be to create the archive directory in <i>~/.cache/duplicity/</i>.</p>
<p>The archive directory can be shared between backups to multiple targets, because a subdirectory of the archive dir is used for individual backups (see <b>--name</b> ).</p>
<p>The combination of archive directory and backup name must be unique in order to separate the data of different backups.</p>
<p>The interaction between the <b>--archive-dir</b> and the <b>--name</b> options allows for four possible combinations for the location of the archive dir:</p>

<dl> 
<dt>1.</dt> 
<dd>neither specified (default) <br/> ~/.cache/duplicity/<i>hash-of-url</i></dd> 
<dt>2.</dt> 
<dd>--archive-dir=/arch, no --name <br/> /arch/<i>hash-of-url</i></dd> 
<dt>3.</dt> 
<dd>no --archive-dir, --name=foo <br/> ~/.cache/duplicity/foo</dd> 
<dt>4.</dt> 
<dd>--archive-dir=/arch, --name=foo <br/> /arch/foo</dd>
</dl> 
<dl> 
<dt><b>--asynchronous-upload</b></dt> 
<dd><b>(DISCONTINUED)</b> This option is discontinued because of instability. `--concurrency` is the new replacement.  </dd> 
<dt><b>--azure-blob-tier</b></dt> 
<dd>Standard storage tier used for backup files (Hot|Cool|Archive).  </dd> 
<dt><b>--azure-max-single-put-size</b></dt> 
<dd>Specify the number of the largest supported upload size where the Azure library makes only one put call. If the content size is known and below this value the Azure library will only perform one put request to upload one block. The number is expected to be in bytes.  </dd> 
<dt><b>--azure-max-block-size</b></dt> 
<dd>Specify the number for the block size used by the Azure library to upload blobs if it is split into multiple blocks. The maximum block size the service supports is 104857600 (100MiB) and the default is 4194304 (4MiB)  </dd> 
<dt><b>--azure-max-connections</b></dt> 
<dd>Specify the number of maximum connections to transfer one blob to Azure blob size exceeds 64MB. The default values is 2.  </dd> 
<dt><b>--b2-hide-files</b></dt> 
<dd>Causes Duplicity to hide files in B2 instead of deleting them. Useful in combination with B2's lifecycle rules.  </dd> 
<dt><b>--backend-retry-delay </b><i>number</i></dt> 
<dd>Specifies the number of seconds that duplicity waits after an error has occurred before attempting to repeat the operation.  </dd> 
<dt><b>--cf-backend </b><i>backend</i></dt> 
<dd>Allows the explicit selection of a cloudfiles backend. Defaults to <b>pyrax</b>. Alternatively you might choose <b>cloudfiles</b>.  </dd> 
<dt><b>--concurrency </b><i>number</i></dt> 
<dd>Give the number of background process that should be use to run concurrent backend task. This decouples local operations like de/encrption, volume creation, etc., from transferring to/from backends. The intended end-result is a faster backup, because the local CPU and your bandwidth can be more consistently utilized. Use of this option implies additional need for disk space in the temporary storage location; rather than needing to store only one volume at a time, enough storage space is required to store n+1 volumes. Depending on the backend and network parallel operations can speed up things. A good starting point for concurrency is 1-4. Check duplicity statistics for fine tuning. In most cases this should not extend the number of CPUs minus one of your system.  </dd> 
<dt><b>--config-dir </b><i>path</i></dt> 
<dd>Allows selection of duplicity's configuratin dir. Defaults to <b>~/.config/duplicity</b>.  </dd> 
<dt><b>--copy-blocksize </b><i>kilos</i></dt> 
<dd>Allows selection of blocksize in kilobytes to use in copying. Increasing this may speed copying of large files. Defaults to <b>128</b>.  </dd> 
<dt><b>--compare-data</b></dt> 
<dd>Enable data comparison of regular files on action verify. This conducts a verify as described above to verify the integrity of the backup archives, but additionally compares restored files to those in target_directory. Duplicity will not replace any files in target_directory. Duplicity will exit with a non-zero error level if the files do not correctly verify or if any files from the archive differ from those in target_directory. On verbosity level 4 or higher, it will log a message for each file that differs from its equivalent in target_directory.  </dd> 
<dt><b>--copy-links</b></dt> 
<dd>Resolve symlinks during backup. Enabling this will resolve &amp; back up the symlink's file/folder data instead of the symlink itself, potentially increasing the size of the backup.  </dd> 
<dt><b>--dry-run </b></dt> 
<dd>Calculate what would be done, but do not perform any backend actions  </dd> 
<dt><b>--encrypt-key </b><i>key-id</i></dt> 
<dd>When backing up, encrypt to the given public key, instead of using symmetric (traditional) encryption. Can be specified multiple times. The key-id can be given in any of the formats supported by GnuPG; see <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), section &quot;HOW TO SPECIFY A USER ID&quot; for details.  </dd> 
<dt><b>--encrypt-secret-keyring </b><i>filename</i></dt> 
<dd>This option can only be used with <b>--encrypt-key</b>, and changes the path to the secret keyring for the encrypt key to <i>filename</i> This keyring is not used when creating a backup. If not specified, the default secret keyring is used which is usually located at .gnupg/secring.gpg  </dd> 
<dt><b>--encrypt-sign-key </b><i>key-id</i></dt> 
<dd>Convenience parameter. Same as <b>--encrypt-key</b> <i>key-id</i> <b>--sign-key</b> <i>key-id</i>.  </dd> 
<dt><b>--exclude </b><i>shell_pattern</i></dt> 
<dd>Exclude the file or files matched by <i>shell_pattern</i>. If a directory is matched, then files under that directory will also be matched. See the <b>FILE SELECTION</b> section for more information.  </dd> 
<dt><b>--exclude-device-files</b></dt> 
<dd>Exclude all device files. This can be useful for security/permissions reasons or if duplicity is not handling device files correctly.  </dd> 
<dt><b>--exclude-filelist </b><i>filename</i></dt> 
<dd>Excludes the files listed in <i>filename,</i> with each line of the filelist interpreted according to the same rules as <b>--include</b> and <b>--exclude.</b> See the <b>FILE SELECTION</b> section for more information.  </dd> 
<dt><b>--exclude-if-present </b>filename</dt> 
<dd>Exclude directories if filename is present. Allows the user to specify folders that they do not wish to backup by adding a specified file (e.g. &quot;.nobackup&quot;) instead of maintaining a comprehensive exclude/include list.  </dd> 
<dt><b>--exclude-older-than </b>time</dt> 
<dd>Exclude any files whose modification date is earlier than the specified <i>time</i>. This can be used to produce a partial backup that contains only recently changed files. See the <b>TIME FORMATS</b> section for more information.  </dd> 
<dt><b>--exclude-other-filesystems</b></dt> 
<dd>Exclude files on file systems (identified by device number) other than the file system the root of the source directory is on.  </dd> 
<dt><b>--exclude-regexp </b><i>regexp</i></dt> 
<dd>Exclude files matching the given regexp. Unlike the <b>--exclude</b> option, this option does not match files in a directory it matches. See the <b>FILE SELECTION</b> section for more information.  </dd> 
<dt><b>--file-prefix </b><i>prefix</i></dt> 
 
<dt><b>--file-prefix-manifest </b><i>prefix</i></dt> 
 
<dt><b>--file-prefix-archive </b><i>prefix</i></dt> 
 
<dt><b>--file-prefix-signature </b><i>prefix</i></dt> 
<dd>Adds a prefix to either all files or only manifest, archive, signature files. The same set of prefixes must be passed in on backup and restore. <br/> If both global and type-specific prefixes are set, global prefix will go before type-specific prefixes. <p>See also <b>A NOTE ON FILENAME PREFIXES</b></p>  </dd> 
<dt><b>--files-from </b><i>filename</i></dt> 
<dd>Read a list of files to backup from filename rather than searching the entire backup source directory. Operation is otherwise normal, just on the specified subset of the backup source directory. <p>Files must be specified one per line and relative to the backup source directory. Any absolute paths will raise an error. All characters per line are significant and treated as part of the path, including leading and trailing whitespace. Lines are separated by newlines or nulls, depending on whether the <b>--null-separator</b> switch was given.</p> <p>It is not necessary to include the parent directory of listed files, their inclusion is implied. However, the content of any explicitly listed directories is not implied. All required files must be listed when this option is used.</p>  </dd> 
<dt><b>--filter-globbing</b></dt> 
 
<dt><b>--filter-ignorecase</b></dt> 
 
<dt><b>--filter-literal</b></dt> 
 
<dt><b>--filter-regexp</b></dt> 
 
<dt><b>--filter-strictcase</b></dt> 
<dd>Change the interpretation of patterns passed to the file selection condition option arguments <b>--exclude</b> and <b>--include</b> (and variations thereof, including file lists). These options can appear multiple times to switch between shell globbing (default), literal strings, and regular expressions, case sensitive (default) or not. The specified interpretation applies for all subsequent selection conditions up until the next <b>--filter</b> option. <p>See the <b>FILE SELECTION</b> section for more information.</p>  </dd> 
<dt><b>--force</b></dt> 
<dd>Proceed even if data loss might result. Duplicity will let the user know when this option is required.  </dd> 
<dt><b>--ftp-passive</b></dt> 
<dd>Use passive (PASV) data connections. The default is to use passive, but to fallback to regular if the passive connection fails or times out.  </dd> 
<dt><b>--ftp-regular</b></dt> 
<dd>Use regular (PORT) data connections.  </dd> 
<dt><b>--full-if-older-than </b><i>time</i></dt> 
<dd>Perform a full backup if an incremental backup is requested, but the latest full backup in the collection is older than the given <i>time</i>. See the <b>TIME FORMATS</b> section for more information.  </dd> 
<dt><b>--full-if-n-inc </b><i>number</i></dt> 
<dd>Perform a full backup if an incremental backup is requested, but the latest backup chain already has <i>number</i> or more incremental backups.  </dd> 
<dt><b>--gio</b></dt> 
<dd>Use the GIO backend and interpret any URLs as GIO would.  </dd> 
<dt><b>--gpg-binary </b><i>file_path</i></dt> 
<dd>Allows you to force duplicity to use <i>file_path</i> as gpg command line binary. Can be an absolute or relative file path or a file name. Default value is 'gpg'. The binary will be localized via the PATH environment variable.  </dd> 
<dt><b>--gpg-options</b><i>='options'</i></dt> 
<dd> <p>Allows you to pass options to gpg encryption. The <i>options</i> list should be of the form '--opt1 --opt2=val2' where the string is quoted and the only spaces allowed are between options.</p> <p><b>NOTE:</b> This options value should be bound with '=' as in</p> <p>--gpg-options='--gpg-option=value'</p> <p>See <b>ARGPARSE PROBLEM</b> for more detail.</p>  </dd> 
<dt><b>--hidden-encrypt-key </b><i>key-id</i></dt> 
<dd>Same as <b>--encrypt-key</b>, but it hides user's key id from encrypted file. It uses the gpg's <b>--hidden-recipient</b> command to obfuscate the owner of the backup. On restore, gpg will automatically try all available secret keys in order to decrypt the backup. See <a href="/docs/linux/man/1-gpg/">gpg</a>(1) for more details.  </dd> 
<dt><b>--ignore-errors</b></dt> 
<dd>Try to ignore certain errors if they happen. This option is only intended to allow the restoration of a backup in the face of certain problems that would otherwise cause the backup to fail. It is not ever recommended to use this option unless you have a situation where you are trying to restore from backup and it is failing because of an issue which you want duplicity to ignore. Even then, depending on the issue, this option may not have an effect. <p>Please note that while ignored errors will be logged, there will be no summary at the end of the operation to tell you what was ignored, if anything. If this is used for emergency restoration of data, it is recommended that you run the backup in such a way that you can revisit the backup log (look for lines containing the string IGNORED_ERROR).</p> <p>If you ever have to use this option for reasons that are not understood or understood but not your own responsibility, please contact duplicity maintainers. The need to use this option under production circumstances would normally be considered a bug.</p>  </dd> 
<dt><b>--imap-full-address </b><i>email_address</i></dt> 
<dd>The full email address of the user name when logging into an imap server. If not supplied just the user name part of the email address is used.  </dd> 
<dt><b>--imap-mailbox </b><i>option</i></dt> 
<dd>Allows you to specify a different mailbox. The default is &quot;INBOX&quot;. Other languages may require a different mailbox than the default.  </dd> 
<dt><b>--idr-fakeroot </b></dt> 
<dd>idrived uses the concept of a &quot;fakeroot&quot; directory, defined via the --idr-fakeroot=... switch. This can be an existing directory, or the directory is created at runtime on the root of the (host) files system. (caveat: you have to have write access to the root!). Directories created at runtime are auto-removed on exit! <br/> So, in the above scheme, we could do: <br/> duplicity --idr-fakeroot=nicepath idrived://DUPLICITY <br/> our files end-up at <br/> &lt;MYBUCKET&gt;/DUPLICITY/nicepath  </dd> 
<dt><b>--idr-fakeroot </b></dt> 
<dd>idrived uses the concept of a &quot;fakeroot&quot; directory, defined via the --idr-fakeroot=... switch. This can be an existing directory, or the directory is created at runtime on the root of the (host) files system. (caveat: you have to have write access to the root!). Directories created at runtime are auto-removed on exit! <br/> So, in the above scheme, we could do: <br/> duplicity --idr-fakeroot=nicepath idrived://DUPLICITY <br/> our files end-up at <br/> &lt;MYBUCKET&gt;/DUPLICITY/nicepath  </dd> 
<dt><b>--include </b><i>shell_pattern</i></dt> 
<dd>Similar to <b>--exclude</b> but include matched files instead. Unlike <b>--exclude</b>, this option will also match parent directories of matched files (although not necessarily their contents). See the <b>FILE SELECTION</b> section for more information.  </dd> 
<dt><b>--include-filelist </b><i>filename</i></dt> 
<dd>Like <b>--exclude-filelist</b>, but include the listed files instead. See the <b>FILE SELECTION</b> section for more information.  </dd> 
<dt><b>--include-regexp </b><i>regexp</i></dt> 
<dd>Include files matching the regular expression <i>regexp</i>. Only files explicitly matched by <i>regexp</i> will be included by this option. See the <b>FILE SELECTION</b> section for more information.  </dd> 
<dt><b>--jsonstat</b></dt> 
<dd>Record statistic data similar to the default stats printed at the end of a backup job, additionally, it includes some meta data about the backup chain, e.g., when the full backup was created and how many incremental backups were made before. Output format is json. It written to stdout at notice level (as classic stats) and the statistics are kept as a separate file next to the manifest but with &quot;jsonstat&quot; as extension. <b>collection-status --show-changes-in-set &lt;index&gt; --jsonstat</b> adds data collected in the backup job and switch the output format to json. If &lt;index&gt; is set to -1 statistics for the whole backup chain are printed.   </dd> 
<dt><b>--log-fd </b><i>number</i></dt> 
<dd>Write specially-formatted versions of output messages to the specified file descriptor. The format used is designed to be easily consumable by other programs.  </dd> 
<dt><b>--log-file </b><i>filename</i></dt> 
<dd>Write specially-formatted versions of output messages to the specified file. The format used is designed to be easily consumable by other programs.  </dd> 
<dt><b>--log-timestamp</b></dt> 
<dd>Write the log with timestamp and log level before the message, similar to syslog.  </dd> 
<dt><b>--max-blocksize </b><i>number</i></dt> 
<dd>limits the maximum size of the blocks examined for changes during the diff process. <p>By default the integer square root of file length is used as the librsync block size. Minimum being 512 byte with no maximum unless --max-blocksize is supplied. Block size is rounded up to the nearest 512 byte boundary.</p> <p>If you specify a larger max_blocksize, your difftar files will be larger, but your sigtar files will be smaller. If you specify a smaller max_blocksize, the reverse occurs.</p> <p>The --max-blocksize option should be in multiples of 512.</p> <p>Max blocksize defaults to not supplied.</p>  </dd> 
<dt><b>--mf-purge</b></dt> 
<dd>Option for mediafire to purge files on delete instead of sending to trash.  </dd> 
<dt><b>--mp-segment-size </b><i>megs</i></dt> 
<dd>Swift backend segment size in megabytes  </dd> 
<dt><b>--name </b><i>symbolicname</i></dt> 
<dd>Set the symbolic name of the backup being operated on. The intent is to use a separate name for each logically distinct backup. For example, someone may use &quot;home_daily_s3&quot; for the daily backup of a home directory to Amazon S3. The structure of the name is up to the user, it is only important that the names be distinct. The symbolic name is currently only used to affect the expansion of <b>--archive-dir</b> , but may be used for additional features in the future. Users running more than one distinct backup are encouraged to use this option. <p>If not specified, the default value is a hash of the backend URL.</p>  </dd> 
<dt><b>--no-check-remote</b></dt> 
<dd>Turn off validation of the remote manifest. Checking is the default. No checking will allow you to backup without the private key, but will mean that the remote manifest may exist and be corrupted, leading to the possibility that the backup might not be recoverable.  </dd> 
<dt><b>--no-compression</b></dt> 
<dd>Do not use GZip to compress files on remote system.  </dd> 
<dt><b>--no-encryption</b></dt> 
<dd>Do not use GnuPG to encrypt files on remote system.  </dd> 
<dt><b>--no-files-changed</b></dt> 
<dd>By default duplicity will collect file names and change action in memory (add, del, chg) during backup. This can be quite expensive in memory use, especially with millions of small files. This flag turns off that collection. This means that the --file-changed option for collection-status will return nothing.  </dd> 
<dt><b>--no-print-statistics</b></dt> 
<dd>By default duplicity will print statistics about the current session after a successful backup. This switch disables that behavior.  </dd> 
<dt><b>--no-restore-ownership</b></dt> 
<dd>Ignores the uid/gid from the archive and keeps the current user's one. Recommended for restoring data to mounted filesystem which do not support Unix ownership or when root privileges are not available.  </dd> 
<dt><b>--null-separator</b></dt> 
<dd>Use nulls (\0) instead of newlines (\n) as line separators, which may help when dealing with filenames containing newlines. This affects the expected format of the files specified by the --{include|exclude}-filelist switches and the --{files-from} option, as well as the format of the directory statistics file.  </dd> 
<dt><b>--numeric-owner</b></dt> 
<dd>On restore always use the numeric uid/gid from the archive and not the archived user/group names, which is the default behaviour. Recommended for restoring from live cds which might have the users with identical names but different uids/gids.  </dd> 
<dt><b>--num-retries </b><i>number</i></dt> 
<dd>Number of retries to make on errors before giving up.  </dd> 
<dt><b>--par2-options</b><i>='options'</i></dt> 
<dd>Verbatim options to pass to par2. <p><b>NOTE:</b> This options value should be bound with '=' as in</p> <p>--par2-options='-a -b'</p> <p>See <b>ARGPARSE PROBLEM</b> for more detail.</p>  </dd> 
<dt><b>--par2-redundancy </b><i>percent</i></dt> 
<dd>Adjust the level of redundancy in <i>percent</i> for Par2 recovery files (default 10%).  </dd> 
<dt><b>--par2-volumes </b><i>number</i></dt> 
<dd>Number of Par2 volumes to create (default 1).  </dd> 
<dt><b>--path-to-restore </b><i>path</i></dt> 
<dd>This option may be given in restore mode, causing only <i>path</i> to be restored instead of the entire contents of the backup archive. <i>path</i> should be given relative to the root of the directory backed up.  </dd> 
<dt><b>--progress</b></dt> 
<dd>When selected, duplicity will output the current upload progress and estimated upload time. To annotate changes, it will perform a first dry-run before a full or incremental, and then runs the real operation estimating the real upload progress.  </dd> 
<dt><b>--progress-rate </b><i>number</i></dt> 
<dd>Sets the update rate at which duplicity will output the upload progress messages (requires <b>--progress</b> option). Default is to print the status each 3 seconds.  </dd> 
<dt><b>--rename </b><i>&lt;original path&gt; &lt;new path&gt;</i></dt> 
<dd>Treats the path <i>orig</i> in the backup as if it were the path <i>new.</i> Can be passed multiple times. An example: <p>duplicity restore --rename Documents/metal Music/metal sftp://uid@other.host/some_dir /home/me</p>  </dd> 
<dt><b>--rsync-options</b><i>='options'</i></dt> 
<dd>Allows you to pass options to the rsync backend. The <i>options</i> list should be of the form &quot;opt1=parm1 opt2=parm2&quot; where the option string is quoted and the only spaces allowed are between options. The option string will be passed verbatim to rsync, after any internally generated option designating the remote port to use. Here is a possibly useful example: <p>duplicity --rsync-options=&quot;--partial-dir=.rsync-partial&quot; /home/me rsync://uid@other.host/some_dir</p> <p><b>NOTE:</b> This options value should be bound with '=' as in</p> <p>--rsync-options='--partial-dir=.rsync-partial'</p> <p>See <b>ARGPARSE PROBLEM</b> for more detail.</p>  </dd> 
<dt><b>--s3-endpoint-url </b><i>url</i></dt> 
<dd>Specifies the endpoint URL of the S3 storage.  </dd> 
<dt><b>--s3-multipart-chunk-size</b></dt> 
<dd>Chunk size (in MB, default is 20MB) used for S3 multipart uploads. Adjust this to maximize bandwidth usage. For example, a chunk size of 10MB and a volsize of 100MB would result in 10 chunks per volume upload. <p><b>NOTE:</b> This value should optimally be an even multiple of your <b>--volsize</b> for optimal performance.</p> <p>See also <b>A NOTE ON AMAZON S3</b> below.</p>  </dd> 
<dt><b>--s3-multipart-max-procs</b></dt> 
<dd>Maximum number of concurrent uploads when performing a multipart upload. The default is 4. You can adjust this number to maximizing bandwidth and CPU utilization. <p><b>NOTE:</b> Too many concurrent uploads may have diminishing returns.</p> <p>See also <b>A NOTE ON AMAZON S3</b> below.</p>  </dd> 
<dt><b>--s3-region-name</b></dt> 
<dd>Specifies the region of the S3 storage. Usually mandatory if the bucket is created in a specific region.  </dd> 
<dt><b>--s3-unencrypted-connection</b></dt> 
<dd>Disable SSL for connections to S3. This may be much faster, at some cost to confidentiality. <p>With this option set, anyone between your computer and S3 can observe the traffic and will be able to tell: that you are using Duplicity, the name of the bucket, your AWS Access Key ID, the increment dates and the amount of data in each increment.</p> <p>This option affects only the connection, not the GPG encryption of the backup increment files. Unless that is disabled, an observer will not be able to see the file names or contents.</p> <p>See also <b>A NOTE ON AMAZON S3</b> below.</p>  </dd> 
<dt><b>--s3-use-deep-archive</b></dt> 
<dd>Store volumes using Glacier Deep Archive S3 when uploading to Amazon S3. This storage class has a lower cost of storage but a higher per-request cost along with delays of up to 48 hours from the time of retrieval request. This storage cost is calculated against a 180-day storage minimum. According to Amazon this storage is ideal for data archiving and long-term backup offering 99.999999999% durability. To restore a backup you will have to manually migrate all data stored on AWS Glacier Deep Archive back to Standard S3 and wait for AWS to complete the migration. <p><b>NOTE:</b> Duplicity will store the manifest.gpg and sigtar.gpg files from full and incremental backups on AWS S3 standard storage to allow quick retrieval for later incremental backups, all other data is stored in S3 Glacier Deep Archive.</p>  </dd> 
<dt><b>--s3-use-glacier</b></dt> 
<dd>Store volumes using Glacier Flexible Storage when uploading to Amazon S3. This storage class has a lower cost of storage but a higher per-request cost along with delays of up to 12 hours from the time of retrieval request. This storage cost is calculated against a 90-day storage minimum. According to Amazon this storage is ideal for data archiving and long-term backup offering 99.999999999% durability. To restore a backup you will have to manually migrate all data stored on AWS Glacier back to Standard S3 and wait for AWS to complete the migration. <p><b>NOTE:</b> Duplicity will store the manifest.gpg and sigtar.gpg files from full and incremental backups on AWS S3 standard storage to allow quick retrieval for later incremental backups, all other data is stored in S3 Glacier.</p>  </dd> 
<dt><b>--s3-use-glacier-ir</b></dt> 
<dd>Store volumes using Glacier Instant Retrieval when uploading to Amazon S3. This storage class is similar to Glacier Flexible Storage but offers instant retrieval at standard speeds. <p><b>NOTE:</b> Duplicity will store the manifest.gpg and sigtar.gpg files from full and incremental backups on AWS S3 standard storage to allow quick retrieval for later incremental backups, all other data is stored in S3 Glacier.</p>  </dd> 
<dt><b>--s3-use-ia</b></dt> 
<dd>Store volumes using Standard - Infrequent Access when uploading to Amazon S3. This storage class has a lower storage cost but a higher per-request cost, and the storage cost is calculated against a 30-day storage minimum. According to Amazon, this storage is ideal for long-term file storage, backups, and disaster recovery.  </dd> 
<dt><b>--s3-use-onezone-ia</b></dt> 
<dd>Store volumes using One Zone - Infrequent Access when uploading to Amazon S3. This storage is similar to Standard - Infrequent Access, but only stores object data in one Availability Zone.  </dd> 
<dt><b>--s3-use-rrs</b></dt> 
<dd>Store volumes using Reduced Redundancy Storage when uploading to Amazon S3. This will lower the cost of storage but also lower the durability of stored volumes to 99.99% instead the 99.999999999% durability offered by Standard Storage on S3.  </dd> 
<dt><b>--s3-use-server-side-kms-encryption</b></dt> 
 
<dt><b>--s3-kms-key-id </b><i>key_id</i></dt> 
 
<dt><b>--s3-kms-grant </b><i>grant</i></dt> 
<dd>Enable server-side encryption using key management service.  </dd> 
<dt><b>--skip-if-no-change </b><i>command</i></dt> 
<dd>By default an empty incremental backup is created if no files have changed. Setting this option will skip creating a backup if no data has changed. Nothing will be sent to the target nor information be cached.  </dd> 
<dt><b>--scp-command </b><i>command</i></dt> 
<dd><b>(only ssh pexpect backend with --use-scp enabled)</b></dd>
</dl>
<p>The <i>command</i> will be used instead of &quot;scp&quot; to send or receive files. To list and delete existing files, the sftp command is used.
<br/>
See also <b>A NOTE ON SSH BACKENDS</b> section <b>SSH pexpect backend</b>.</p>

<dl> 
<dt><b>--sftp-command </b><i>command</i></dt> 
<dd><b>(only ssh pexpect backend)</b></dd>
</dl>
<p>The <i>command</i> will be used instead of &quot;sftp&quot;.
<br/>
See also <b>A NOTE ON SSH BACKENDS</b> section <b>SSH pexpect backend</b>.</p>

<dl> 
<dt><b>--sign-key </b><i>key-id</i></dt> 
<dd>This option can be used when backing up, restoring or verifying. When backing up, all backup files will be signed with keyid <i>key</i>. When restoring, duplicity will signal an error if any remote file is not signed with the given key-id. The key-id can be given in any of the formats supported by GnuPG; see <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), section &quot;HOW TO SPECIFY A USER ID&quot; for details. Should be specified only once because currently only <b>one</b> signing key is supported. Last entry overrides all other entries. <br/> See also <b>A NOTE ON SYMMETRIC ENCRYPTION AND SIGNING</b>  </dd> 
<dt><b>--ssh-askpass</b></dt> 
<dd>Tells the ssh backend to prompt the user for the remote system password, if it was not defined in target url and no BACKEND_PASSWORD env var is set. This password is also used for passphrase-protected ssh keys.  </dd> 
<dt><b>--ssh-options</b><i>='options'</i></dt> 
<dd>Allows you to pass options to the ssh backend. Can be specified multiple times or as a space separated options list. The <i>options</i> list should be of the form &quot;-oOpt1='parm1' -oOpt2='parm2'&quot; where the option string is quoted and the only spaces allowed are between options. The option string will be passed verbatim to both scp and sftp, whose command line syntax differs slightly hence the options should therefore be given in the long option format described in <b><a href="/docs/linux/man/5-ssh_config/">ssh_config</a>(5)</b>. <br/> example of a list:</dd>
</dl> <p>duplicity --ssh-options=&quot;-oProtocol=2 -oIdentityFile='/my/backup/id'&quot; /home/me scp://user@host/some_dir</p><p>example with multiple parameters:</p><p>duplicity --ssh-options=&quot;-oProtocol=2&quot; --ssh-options=&quot;-oIdentityFile='/my/backup/id'&quot; /home/me scp://user@host/some_dir</p>
<p><b>NOTE:</b> The <b>ssh paramiko backend</b> currently supports only the <b>-i</b> or <b>-oIdentityFile</b> or <b>-oUserKnownHostsFile</b> or <b>-oGlobalKnownHostsFile</b> settings. If needed provide more host specific options via ssh_config file.</p>
<p><b>NOTE2:</b> This options value should be bound with '=' as in</p>
<p>--ssh-options='-oProtocol=2 -oIdentityFile=/my/backup/id'</p>
<p>See <b>ARGPARSE PROBLEM</b> for more detail.</p> 
<dl> 
<dt><b>--ssl-cacert-file </b><i>file</i></dt> 
<dd><b>(only webdav &amp; lftp backend)</b> Provide a cacert file for ssl certificate verification. <p>See also <b>A NOTE ON SSL CERTIFICATE VERIFICATION</b>.</p>  </dd> 
<dt><b>--ssl-cacert-path </b><i>path/to/certs/</i></dt> 
<dd><b>(only webdav backend and python 2.7.9+ OR lftp+webdavs and a recent lftp)</b> Provide a path to a folder containing cacert files for ssl certificate verification. <p>See also <b>A NOTE ON SSL CERTIFICATE VERIFICATION</b>.</p>  </dd> 
<dt><b>--ssl-no-check-certificate</b></dt> 
<dd><b>(only webdav &amp; lftp backend)</b> Disable ssl certificate verification. <p>See also <b>A NOTE ON SSL CERTIFICATE VERIFICATION</b>.</p>  </dd> 
<dt><b>--swift-storage-policy</b></dt> 
<dd>Use this storage policy when operating on Swift containers. <p>See also <b>A NOTE ON SWIFT (OPENSTACK OBJECT STORAGE) ACCESS</b>.</p>  </dd> 
<dt><b>--metadata-sync-mode </b><i>mode</i></dt> 
<dd>This option defaults to 'partial', but you can set it to 'full' <p>Use 'partial' to avoid syncing metadata for backup chains that you are not going to use. This saves time when restoring for the first time, and lets you restore an old backup that was encrypted with a different passphrase by supplying only the target passphrase.</p> <p>Use 'full' to sync metadata for all backup chains on the remote.</p>  </dd> 
<dt><b>--tempdir </b><i>directory</i></dt> 
<dd>Use this existing directory for duplicity temporary files instead of the system default, which is usually the /tmp directory. This option supersedes any environment variable. <p>See also <b>ENVIRONMENT VARIABLES</b>.</p>  </dd> 
<dt><b>-t </b><i>time</i><b>, --time </b><i>time</i><b>, --restore-time </b><i>time</i></dt> 
<dd>Specify the time from which to restore or list files. <p>See section <b>TIME FORMATS</b> for details.</p>  </dd> 
<dt><b>--time-separator </b><i>char</i></dt> 
<dd>Use <i>char</i> as the time separator in filenames instead of colon (&quot;:&quot;). <p><b>NOTE:</b> This option only applies to recovery and status style actions. We no longer create or write filenames with time separators, but will read older backups that may need this option.</p>  </dd> 
<dt><b>--timeout </b><i>seconds</i></dt> 
<dd>Use <i>seconds</i> as the socket timeout value if duplicity begins to timeout during network operations. The default is 30 seconds.  </dd> 
<dt><b>--use-agent</b></dt> 
<dd>If this option is specified, then <i>--use-agent</i> is passed to the GnuPG encryption process and it will try to connect to <b>gpg-agent</b> before it asks for a passphrase for <i>--encrypt-key</i> or <i>--sign-key</i> if needed. <p><b>NOTE:</b> Contrary to previous versions of duplicity, this option will also be honored by GnuPG 2 and newer versions. If GnuPG 2 is in use, duplicity passes the option <i>--pinentry-mode=loopback</i> to the the gpg process unless <i>--use-agent</i> is specified on the duplicity command line. This has the effect that GnuPG 2 uses the agent only if <i>--use-agent</i> is given, just like GnuPG 1.</p>  </dd> 
<dt><b>--use-gpgsm</b></dt> 
<dd>If this option is specified, then GnuPG encryption process uses binary <b>gpgsm</b> instead of <b>gpg</b>. This is part of the GnuPG suite, but using the Cryptographic Message Syntax (CMS) file format (aka PKCS#7, this file format is also compatible with other tools, like <b>openssl smime</b>). <p>Encrypted files will have the file extension <b>.p7m</b> instead of <b>.gpg</b>. Any operation which requires decryption (restore, list-current-files, etc.) must also specify <i>--use-gpgsm</i>.</p> <p>gpgsm does not support symmetric (password) encryption or hidden recipients.</p>  </dd> 
<dt><b>--verbosity </b><i>level</i><b>, -v</b><i>level</i></dt> 
<dd>Specify output verbosity level (log level). Named levels and corresponding values are 0 Error, 2 Warning, 4 Notice (default), 8 Info, 9 Debug (noisiest). <br/> <i>level</i> may also be</dd>
</dl> <p><b>a character:</b> e, w, n, i, d
<br/>
<b>a word:</b> error, warning, notice, info, debug</p> <p>The options -v4, -vn and -vnotice are functionally equivalent, as are the mixed/upper-case versions -vN, -vNotice and -vNOTICE.</p>

<dl> 
<dt><b>--version</b></dt> 
<dd>Print duplicity's version and quit.  </dd> 
<dt><b>--volsize </b><i>number</i></dt> 
<dd>Change the volume size to <i>number</i> MB. Default is 200MB.  </dd> 
<dt><b>--webdav-headers </b><i>csv formatted key,value pairs</i></dt> 
<dd>The input format is comma separated list of key,value pairs. Standard CSV encoding may be used. <p>For example to set a Cookie use 'Cookie,name=value', or '&quot;Cookie&quot;,&quot;name=value&quot;'.</p> <p>You can set multiple headers, e.g. '&quot;Cookie&quot;,&quot;name=value&quot;,&quot;Authorization&quot;,&quot;xxx&quot;'.</p>  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>TMPDIR, TEMP, TMP</b></dt> 
<dd>In decreasing order of importance, specifies the directory to use for temporary files (inherited from Python's tempfile module). Eventually the option <b>--tempdir</b> supersedes any of these.  </dd> 
<dt><b>BACKEND_PASSWORD, FTP_PASSWORD (deprecated)</b></dt> 
<dd>Supported by most backends which are password capable. More secure than setting it in the backend url (which might be readable in the operating systems process listing to other users on the same machine).  </dd> 
<dt><b>PASSPHRASE</b></dt> 
<dd>This passphrase is passed to GnuPG. If this is not set, the user will be prompted for the passphrase. GPG uses the AES encryption method for passphrase encryption.  </dd> 
<dt><b>SIGN_PASSPHRASE</b></dt> 
<dd>The passphrase to be used for <b>--sign-key</b>. If omitted <b>and</b> sign key is also one of the keys to encrypt against <b>PASSPHRASE</b> will be reused instead. Otherwise, if passphrase is needed but not set the user will be prompted for it. GPG uses the AES encryption method for passphrase encryption. <p>Other environment variables may be used to configure specific backends. See the notes for the particular backend.</p>  </dd>
</dl> <h2>URL FORMAT</h2>
<p>Duplicity uses the URL format (as standard as possible) to define data locations. Major difference is that the whole host section is optional for some backends. <br/> <b>NOTE:</b> If path starts with an extra '/' it usually denotes an absolute path on the backend.</p>
<p>The generic format for a URL is:</p>

<p>scheme://[[user[:password]@]host[:port]/][/]path</p>
<p>or</p>

<p>scheme://[/]path</p>
 <h3>Use BACKEND_PASSWORD (How to provide password in a secure way)</h3>
<p>It is not recommended to expose the password on the command line e.g. as part of the target url since it can be revealed to anyone with permissions to do process listings. it is possible however.</p>
<p>Consider setting the environment variable <b>BACKEND_PASSWORD</b> or other backend specific environment variables instead which do not suffer the security flaw mentioned above.</p>
 <h3>Details and descriptive examples per backend</h3>
<p>In protocols that support it, the path may be preceded by a single slash, '/path', to represent a relative path to the target home directory, or preceded by a double slash, '//path', to represent an absolute filesystem path.</p>
<p><b>NOTE:</b> Scheme (protocol) access may be provided by more than one backend. In case the default backend is buggy or simply not working in a specific case it might be worth trying an alternative implementation. Alternative backends can be selected by prefixing the scheme with the name of the alternative backend e.g. <b>ncftp+ftp://</b> and are mentioned below the scheme's syntax summary.</p>
<p>Formats for each of the backends follow:</p>

<dl> 
<dt><b>Amazon Drive Backend</b></dt> 
<dd>ad://some_dir <p>See also <b>A NOTE ON AMAZON DRIVE</b></p>  </dd> 
<dt><b>Azure</b></dt> 
<dd>azure://container-name <p>See also <b>A NOTE ON AZURE ACCESS</b></p>  </dd> 
<dt><b>B2</b></dt> 
<dd>b2://account_id[:application_key]@bucket_name/[folder/]  </dd> 
<dt><b>Box</b></dt> 
<dd>box:///some_dir[?config=path_to_config] <p>See also <b>A NOTE ON BOX ACCESS</b></p>  </dd> 
<dt><b>Cloud Files</b> (Rackspace)</dt> 
<dd>cf+http://container_name <p>See also <b>A NOTE ON CLOUD FILES ACCESS</b></p>  </dd> 
<dt><b>Dropbox</b></dt> 
<dd>dpbx:///some_dir <p>Make sure to read <b>A NOTE ON DROPBOX ACCESS</b> first!</p>  </dd> 
<dt><b>File</b> (local file system)</dt> 
<dd>file://[relative|/absolute]/local/path  </dd> 
<dt><b>FISH</b> (Files transferred over Shell protocol) over ssh</dt> 
<dd>fish://user[:pwd]@other.host[:port]/[relative|/absolute]_path  </dd> 
<dt><b>FTP</b></dt> 
<dd>ftp[s]://user[:password]@other.host[:port]/some_dir <p><b>NOTE:</b> use lftp+, ncftp+ prefixes to enforce a specific backend, default is lftp+ftp://...</p>  </dd> 
<dt><b>Google Cloud Storage</b> (GCS via Interoperable Access)</dt> 
<dd>s3://bucket[/path] <p>See <b>A NOTE ON GOOGLE CLOUD STORAGE</b> about <b>needed</b> endpoint option and env vars for authentication.</p>  </dd> 
<dt><b>Google Docs</b></dt> 
<dd>gdocs://user[:password]@other.host/some_dir <p><b>NOTE:</b> use pydrive+, gdata+ prefixes to enforce a specific backend, default is pydrive+gdocs://...</p>  </dd> 
<dt><b>Google Drive</b></dt> 
<dd>gdrive://&lt;service account' email address&gt;@developer.gserviceaccount.com/some_dir <p>See also <b>A NOTE ON GDRIVE BACKEND</b> below.</p>  </dd> 
<dt><b>HSI</b></dt> 
<dd>hsi://user[:password]@other.host/some_dir  </dd> 
<dt><b>hubiC</b></dt> 
<dd>cf+hubic://container_name <p>See also <b>A NOTE ON HUBIC</b></p>  </dd> 
<dt><b>IMAP email storage</b></dt> 
<dd>imap[s]://user[:password]@host.com[/from_address_prefix] <p>See also <b>A NOTE ON IMAP</b></p>  </dd> 
<dt><b>MediaFire</b></dt> 
<dd>mf://user[:password]@mediafire.com/some_dir <p>See also <b>A NOTE ON MEDIAFIRE BACKEND</b> below.</p>  </dd> 
<dt><b>MEGA.nz cloud storage</b> (only works for accounts created prior to November 2018, uses &quot;megatools&quot;)</dt> 
<dd>mega://user[:password]@mega.nz/some_dir <p><b>NOTE:</b> if not given in the URL, relies on password being stored within $HOME/.megarc (as used by the &quot;megatools&quot; utilities)</p>  </dd> 
<dt><b>MEGA.nz cloud storage</b> (works for all MEGA accounts, uses &quot;MEGAcmd&quot; tools)</dt> 
<dd>megav2://user[:password]@mega.nz/some_dir megav3://user[:password]@mega.nz/some_dir[?no_logout=1] (For latest MEGAcmd) <p><b>NOTE:</b> despite &quot;MEGAcmd&quot; no longer uses a configuration file, for convenience storing the user password this backend searches it in the $HOME/.megav2rc file (same syntax as the old $HOME/.megarc)</p> </dd>
</dl> <pre>[Login]
Username = MEGA_USERNAME
Password = MEGA_PASSWORD</pre> 
<dl> 
<dt><b>multi</b></dt> 
<dd>multi:///path/to/config.json <p>See also <b>A NOTE ON MULTI BACKEND</b> below.</p>  </dd> 
<dt><b>OneDrive Backend</b></dt> 
<dd>onedrive://some_dir See also <b>A NOTE ON ONEDRIVE BACKEND</b>  </dd> 
<dt><b>Par2 Wrapper Backend</b></dt> 
<dd>par2+scheme://[user[:password]@]host[:port]/[/]path <p>See also <b>A NOTE ON PAR2 WRAPPER BACKEND</b></p>  </dd> 
<dt><b>Public Cloud Archive</b> (OVH)</dt> 
<dd>pca://container_name[/prefix] <p>See also <b>A NOTE ON PCA ACCESS</b></p>  </dd> 
<dt><b>pydrive</b></dt> 
<dd>pydrive://&lt;service account' email address&gt;@developer.gserviceaccount.com/some_dir <p>See also <b>A NOTE ON PYDRIVE BACKEND</b> below.</p>  </dd> 
<dt><b>Rclone Backend</b></dt> 
<dd>rclone://remote:/some_dir <p>See also <b>A NOTE ON RCLONE BACKEND</b></p>  </dd> 
<dt><b>Rsync via daemon</b></dt> 
<dd>rsync://user[:password]@host.com[:port]::[/]module/some_dir  </dd> 
<dt><b>Rsync over ssh</b> (only key auth)</dt> 
<dd>rsync://user@host.com[:port]/[relative|/absolute]_path  </dd> 
<dt><b>S3 storage</b> (Amazon)</dt> 
<dd>s3:///bucket_name[/path] <p>See also <b>A NOTE ON AMAZON S3</b> below.</p>  </dd> 
<dt><b>SCP/SFTP</b> Secure Copy Protocol/SSH File Transfer Protocol</dt> 
<dd>scp://.. or <br/> sftp://user[:pwd]@other.host[:port]/[relative|/absolute]_path <p><b>defaults</b> are paramiko+scp:// and paramiko+sftp:// <br/> <b>alternatively</b> try pexpect+scp://, pexpect+sftp://, lftp+sftp:// <br/> See also <b>--ssh-askpass</b>, <b>--ssh-options</b> and <b>A NOTE ON SSH BACKENDS</b>.</p>  </dd> 
<dt><b>slate</b></dt> 
<dd>slate://[slate-id] <p>See also <b>A NOTE ON SLATE BACKEND</b></p>  </dd> 
<dt><b>Swift</b> (Openstack)</dt> 
<dd>swift://container_name[/prefix] <p>See also <b>A NOTE ON SWIFT (OPENSTACK OBJECT STORAGE) ACCESS</b></p>  </dd> 
<dt><b>Tahoe-LAFS</b></dt> 
<dd>tahoe://alias/directory  </dd> 
<dt><b>WebDAV</b></dt> 
<dd>webdav[s]://user[:password]@other.host[:port]/some_dir <p><b>alternatively</b> try lftp+webdav[s]://</p>  </dd> 
<dt><b>Optical media (ISO9660 CD/DVD/Bluray using xorriso)</b></dt> 
<dd>xorriso:///dev/byOpticalDrive[:/path/to/directory/on/iso] <br/> xorriso:///path/to/image.iso[:/path/to/directory/on/iso] <p>See also <b>A NOTE ON THE XORRISO BACKEND</b></p>  </dd>
</dl> <h2>TIME FORMATS</h2>
<p>duplicity uses time strings in two places. Firstly, many of the files duplicity creates will have the time in their filenames in the w3 datetime format as described in a w3 note at http://www.w3.org/TR/NOTE-datetime. Basically they look like &quot;2001-07-15T04:09:38-07:00&quot;, which means what it looks like. The &quot;-07:00&quot; section means the time zone is 7 hours behind UTC.</p>
<p>Secondly, the <b>-t</b>, <b>--time</b>, and <b>--restore-time</b> options take a time string, which can be given in any of several formats:</p>
<dl> 
<dt>1.</dt> 
<dd>the string &quot;now&quot; (refers to the current time)</dd> 
<dt>2.</dt> 
<dd>a sequences of digits, like &quot;123456890&quot; (indicating the time in seconds after the epoch)</dd> 
<dt>3.</dt> 
<dd>A string like &quot;2002-01-25T07:00:00+02:00&quot; in datetime format</dd> 
<dt>4.</dt> 
<dd>An interval, which is a number followed by one of the characters s, m, h, D, W, M, or Y (indicating seconds, minutes, hours, days, weeks, months, or years respectively), or a series of such pairs. In this case the string refers to the time that preceded the current time by the length of the interval. For instance, &quot;1h78m&quot; indicates the time that was one hour and 78 minutes ago. The calendar here is unsophisticated: a month is always 30 days, a year is always 365 days, and a day is always 86400 seconds.</dd> 
<dt>5.</dt> 
<dd>A date format of the form YYYY/MM/DD, YYYY-MM-DD, MM/DD/YYYY, or MM-DD-YYYY, which indicates midnight on the day in question, relative to the current time zone settings. For instance, &quot;2002/3/5&quot;, &quot;03-05-2002&quot;, and &quot;2002-3-05&quot; all mean March 5th, 2002.  </dd>
</dl> <h2>FILE SELECTION</h2>
<p>When duplicity is run, it searches through the given source directory and backs up all the files specified by the file selection system, unless <b>--files-from</b> has been specified in which case the passed list of individual files is used instead. During restore, supported file selection options filter archive-relative paths, matching the names printed by <b>list-current-files</b>, and are mutually exclusive with <b>--path-to-restore</b>. Restore file selection patterns must be relative to the archive root, may optionally start with <b>./</b>, and must not be absolute or contain <b>.</b> or <b>..</b> path elements. Options requiring live source filesystem semantics, such as <b>--exclude-if-present</b>, <b>--exclude-other-filesystems</b>, and <b>--files-from</b>, are not supported during restore.</p>
<p>The file selection system comprises a number of file selection conditions, which are set using one of the following command line options:</p>

<p>--exclude
<br/>
--exclude-device-files
<br/>
--exclude-if-present
<br/>
--exclude-filelist
<br/>
--exclude-regexp
<br/>
--include
<br/>
--include-filelist
<br/>
--include-regexp</p>
<p>For each individual file found in the source directory, the file selection conditions are checked in the order they are specified on the command line. Should a selection condition match, the file will be included or excluded accordingly and the file selection system will proceed to the next file without checking the remaining conditions.</p>
<p>Earlier arguments therefore take precedence where multiple conditions match any given file, and are thus usually given in order of decreasing specificity. If no selection conditions match a given file, then the file is implicitly included.</p>
<p>For example,</p>

<p>duplicity --include /usr --exclude /usr /usr scp://user@host/backup</p>
<p>is exactly the same as</p>

<p>duplicity /usr scp://user@host/backup</p>
<p>because the <b>--include</b> directive matches all files in the backup source directory, and takes precedence over the contradicting <b>--exclude</b> option as it comes first.</p>
<p>As a more meaningful example,</p>

<p>duplicity --include /usr/local/bin --exclude /usr/local /usr scp://user@host/backup</p>
<p>would backup the /usr/local/bin directory (and its contents), but not /usr/local/doc. Note that this is not the same as simply specifying /usr/local/bin as the backup source, as other files and folders under /usr will also be (implicitly) included.</p>
<p>The order of the <b>--include</b> and <b>--exclude</b> arguments is important. In the previous example, if the less specific <b>--exclude</b> directive had precedence it would prevent the more specific <b>--include</b> from matching any files.</p>
<p>The patterns passed to the <b>--include</b>, <b>--exclude</b>, <b>--include-filelist</b>, and <b>--exclude-filelist</b> options are interpretted as <i>extended shell globbing patterns</i> by default. This behaviour can be changed with the following filter mode arguments:</p>
<p>--filter-globbing
<br/>
--filter-literal
<br/>
--filter-regexp</p>
<p>These arguments change the interpretation of the patterns used in selection conditions, affecting all subsequent file selection options passed on the command line. They may be specified multiple times in order to switch pattern interpretations as needed.</p>
<p>Literal strings differ from globs in that the pattern must match the filename exactly. This can be useful where filenames contain characters which have special meaning in shell globs or regular expressions. If passing dynamically generated file lists to duplicity using the <b>--include-filelist</b> or <b>--exclude-filelist</b> options, then the use of <b>--filter-literal</b> is recommended unless regular expression or globbing is specifically required.</p>
<p>The regular expression language used for selection conditions specified with <b>--include-regexp</b> , <b>--exclude-regexp</b> , or when <b>--filter-regexp</b> is in effect is as implemented by the Python standard library.</p>
<p>Extended shell globbing pattenrs may contain: <b>*</b>, <b>**</b>, <b>?</b>, and <b>[...]</b> (character ranges). As in a normal shell, <b>*</b> can be expanded to any string of characters not containing &quot;/&quot;, <b>?</b> expands to any single character except &quot;/&quot;, and <b>[...]</b> expands to a single character of those characters specified (ranges are acceptable). The pattern <b>**</b> expands to any string of characters whether or not it contains &quot;/&quot;.</p>
<p>In addition to the above filter mode arguments, the following can be used in the same fashion to enable (default) or disable case sensitivity in the evaluation of file selection conditions:</p>
<p>--filter-ignorecase
<br/>
--filter-strictcase</p>
<p>An example of filter mode switching including case insensitivity is</p>

<p><b>--filter-ignorecase</b> <b>--include</b> /usr/bin/*.PY <b>--filter-literal</b> <b>--filter-include</b> /usr/bin/special?file*name <b>--filter-strictcase</b> <b>--exclude</b> /usr/bin</p>
<p>which would backup *.py, *.pY, *.Py, and *.PY files under /usr/bin and also the single literally specified file with globbing characters in the name. The use of <b>--filter-strictcase</b> is not technically necessary here, but is included as an example which may (depending on the backup source path) cause unexpected interactions between <b>--include</b> and <b>--exclude</b> options, should the directory portion of the path (/usr/bin) contain any uppercase characters.</p>
<p>If the pattern starts with &quot;ignorecase:&quot; (case insensitive), then this prefix will be removed and any character in the string can be replaced with an upper- or lowercase version of itself. This prefix is a legacy feature supported for shell globbing selection conditions only, but for backward compatibility reasons is otherwise considered part of the pattern itself (use <b>--filter-ignorecase</b> instead).</p>
<p>Remember that you may need to quote patterns when typing them into a shell, so the shell does not interpret the globbing patterns or whitespace characters before duplicity sees them.</p>
<p>Selection patterns should generally be thought of <i>as filesystem paths</i> rather than arbitrary strings. For selection conditions using extended shell globbing patterns, the <b>--exclude</b> <i>pattern</i> option matches a file if:</p>

<dl> 
<dt>1.</dt> 
<dd><i>pattern</i> can be expanded into the file's filename, or</dd> 
<dt>2.</dt> 
<dd>the file is inside a directory matched by the option. <p>Conversely, the <b>--include </b> <i>pattern</i> option matches a file if:</p>  </dd> 
<dt>1.</dt> 
<dd><i>pattern</i> can be expanded into the file's filename, or</dd> 
<dt>2.</dt> 
<dd>the file is inside a directory matched by the option, or</dd> 
<dt>3.</dt> 
<dd>the file is a directory which contains a file matched by the option. <p>For example,</p>  </dd>
</dl>
<p><b>--exclude</b> /usr/local</p>
<p>matches e.g. /usr/local, /usr/local/lib, and /usr/local/lib/netscape. It is the same as --exclude /usr/local --exclude '/usr/local/**'.</p>
<p>On the other hand</p>

<p><b>--include</b> /usr/local</p>
<p>specifies that /usr, /usr/local, /usr/local/lib, and /usr/local/lib/netscape (but not /usr/doc) all be backed up. Thus you don't have to worry about including parent directories to make sure that included subdirectories have somewhere to go.</p>
<p>Finally,</p>

<p><b>--include</b> ignorecase:'/usr/[a-z0-9]foo/*/**.py'</p>
<p>would match a file like /usR/5fOO/hello/there/world.py. If it did match anything, it would also match /usr. If there is no existing file that the given pattern can be expanded into, the option will not match /usr alone.</p>
<p>This treatment of patterns in globbing and literal selection conditions as filesystem paths reduces the number of explicit conditions required. However, it does require that the paths described by all variants of the <b>--include </b> or <b>--include </b> option are fully specified relative to the backup source directory.</p>
<p>For selection conditions using literal strings, the same logic applies except that scenario <b>1</b> is for an exact match of the pattern.</p>
<p>For selection conditions using regular expressions the pattern is evaluated as a regular expression rather than a filesystem path. Scenario <b>3</b> in the above therefore does not apply, the implications of which are discussed at the end of this section.</p>
<p>The <b>--include-filelist</b>, and <b>--exclude-filelist</b>, options also introduce file selection conditions. They direct duplicity to read in a text file (either ASCII or UTF-8), each line of which is a file specification, and to include or exclude the matching files. Lines are separated by newlines or nulls, depending on whether the --null-separator switch was given.</p>
<p>Each line in the filelist will be interpreted as a selection pattern in the same way <b>--include</b> and <b>--exclude</b> options are interpreted, except that lines starting with &quot;+ &quot; are interpreted as include directives, even if found in a filelist referenced by <b>--exclude-filelist</b>. Similarly, lines starting with &quot;- &quot; exclude files even if they are found within an include filelist.</p>
<p>For example, if file &quot;list.txt&quot; contains the lines:</p>
 <pre>/usr/local
- /usr/local/doc
/usr/local/bin
+ /var
- /var</pre> <p>then <b>--include-filelist list.txt</b> would include /usr, /usr/local, and /usr/local/bin. It would exclude /usr/local/doc, /usr/local/doc/python, etc. It would also include /usr/local/man, as this is included within /usr/local. Finally, it is undefined what happens with /var. A single file list should not contain conflicting file specifications.</p>
<p>Each line in the filelist will be interpreted as per the current filter mode in the same way <b>--include</b> and <b>--exclude</b> options are interpreted. For instance, if the file &quot;list.txt&quot; contains the lines:</p>
 <pre>dir/foo
+ dir/bar
- **</pre> <p>Then <b>--include-filelist list.txt</b> would be exactly the same as specifying <b>--include dir/foo --include dir/bar --exclude **</b> on the command line.</p>
<p>Note that specifying very large numbers numbers of selection rules as filelists can incur a substantial performance penalty as these rules will (potentially) be checked for every file in the backup source directory. If you need to backup arbitrary lists of specific files (i.e. not described by regexp patterns or shell globs) then <b>--files-from</b> is likely to be more performant.</p>
<p>Finally, the <b>--include-regexp</b> and <b>--exclude-regexp</b> options allow files to be included and excluded if their filenames match a regular expression. Regular expression syntax is too complicated to explain here, but is covered in Python's library reference. Unlike the <b>--include</b> and <b>--exclude</b> options, the regular expression options don't match files containing or contained in matched files. So for instance</p>

<p>--include-regexp '[0-9]{7}(?!foo)'</p><p>matches any files whose full pathnames contain 7 consecutive digits which aren't followed by 'foo'. However, it wouldn't match /home even if /home/ben/1234567 existed.</p> <h2>A NOTE ON AMAZON DRIVE</h2>
<dl> 
<dt>1.</dt> 
<dd>The API Keys used for Amazon Drive have not been granted production limits. Amazon do not say what the development limits are and are not replying to to requests to whitelist duplicity. A related tool, acd_cli, was demoted to development limits, but continues to work fine except for cases of excessive usage. If you experience throttling and similar issues with Amazon Drive using this backend, please report them to the mailing list.</dd> 
<dt>2.</dt> 
<dd>If you previously used the <b>acd+acdcli</b> backend, it is strongly recommended to update to the <b>ad</b> backend instead, since it interfaces directly with Amazon Drive. You will need to setup the OAuth once again, but can otherwise keep your backups and config.  </dd>
</dl> <h2>A NOTE ON AMAZON S3</h2>
<p>Backing up to Amazon S3 utilizes the <b>boto3</b> library.</p>
<p>The <b>boto3</b> backend does not support bucket creation. This deliberate choice simplifies the code, and side steps problems related to region selection. Additionally, it is probably not a good practice to give your backup role bucket creation rights. In most cases the role used for backups should probably be limited to specific buckets.</p>
<p>The <b>boto3</b> backend only supports newer domain style buckets. Amazon is moving to deprecate the older bucket style, so migration is recommended.</p>
<p>The <b>boto3</b> backend does not currently support initiating restores from the glacier storage class. When restoring a backup from glacier or glacier deep archive, the backup files must first be restored out of band. There are multiple options when restoring backups from cold storage, which vary in both cost and speed. See Amazon's documentation for details.</p>
<p>The following environment variables are <b>required</b> for authentication: <br/>
</p>
<p><b>AWS_ACCESS_KEY_ID</b> (required),
<br/>
<b>AWS_SECRET_ACCESS_KEY</b> (required)
<br/>
or
<br/>
<b>BOTO_CONFIG</b> (required) pointing to a boto config file.</p><p>For simplicity's sake we will document the use of the AWS_* vars only. Research <b>boto3</b> documentation available in the web if you want to use the config file.</p><p><b>boto3 backend</b> example backup command line:</p>

<p>AWS_ACCESS_KEY_ID=&lt;key_id&gt; AWS_SECRET_ACCESS_KEY=&lt;access_key&gt; duplicity /some/path s3:///&lt;bucket&gt;/&lt;subfolder&gt;</p>
<p>you may add <b>--s3-endpoint-url</b> (to access non Amazon S3 services or regional endpoints) and may need <b>--s3-region-name</b> (for buckets created in specific regions) and other <b>--s3-...</b> options documented above.</p>
 <h2>A NOTE ON AZURE ACCESS</h2>
<p>The Azure backend requires the Microsoft Azure Storage Blobs client library for Python to be installed on the system. See <b>REQUIREMENTS</b>.</p>
<p>It uses the environment variable <b>AZURE_CONNECTION_STRING</b> (required). This string contains all necessary information such as Storage Account name and the key for authentication. You can find it under Access Keys for the storage account.</p>
<p>Duplicity will take care to create the container when performing the backup. Do not create it manually before.</p>
<p>A container name (as given as the backup url) must be a valid DNS name, conforming to the following naming rules:</p>
 <dl> 
<dt>1.</dt> 
<dd>Container names must start with a letter or number, and can contain only letters, numbers, and the dash (-) character.</dd> 
<dt>2.</dt> 
<dd>Every dash (-) character must be immediately preceded and followed by a letter or number; consecutive dashes are not permitted in container names.</dd> 
<dt>3.</dt> 
<dd>All letters in a container name must be lowercase.</dd> 
<dt>4.</dt> 
<dd>Container names must be from 3 through 63 characters long.</dd>
</dl> <p>These rules come from Azure; see https://docs.microsoft.com/en-us/rest/api/storageservices/naming-and-referencing-containers--blobs--and-metadata</p>
 <h2>A NOTE ON BOX ACCESS</h2>
<p>The box backend requires boxsdk with jwt support to be installed on the system. See <b>REQUIREMENTS</b>.</p>
<p>It uses the environment variable <b>BOX_CONFIG_PATH</b> (optional). This string contains the path to box custom app's config.json. Either this environment variable or the <b>config</b> query parameter in the url need to be specified, if both are specified, query parameter takes precedence.</p>
 <h3>Create a Box custom app</h3>
<p>In order to use box backend, user need to create a box custom app in the box developer console (https://app.box.com/developers/console).</p>
<p>After create a new custom app, please make sure it is configured as follow:</p>
 <dl> 
<dt>1.</dt> 
<dd>Choose &quot;App Access Only&quot; for &quot;App Access Level&quot;</dd> 
<dt>2.</dt> 
<dd>Check &quot;Write all files and folders stored in Box&quot;</dd> 
<dt>3.</dt> 
<dd>Generate a Public/Private Keypair</dd>
</dl> <p>The user also need to grant the created custom app permission in the admin console (https://app.box.com/master/custom-apps) by clicking the &quot;+&quot; button and enter the client_id which can be found on the custom app's configuration page.</p>
 <h2>A NOTE ON CLOUD FILES ACCESS</h2>
<p>Pyrax is Rackspace's next-generation Cloud management API, including Cloud Files access. The cfpyrax backend requires the pyrax library to be installed on the system. See <b>REQUIREMENTS</b>.</p>
<p>Cloudfiles is Rackspace's now deprecated implementation of OpenStack Object Storage protocol. Users wishing to use Duplicity with Rackspace Cloud Files should migrate to the new Pyrax plugin to ensure support.</p>
<p>The backend requires python-cloudfiles to be installed on the system. See <b>REQUIREMENTS</b>.</p>
<p>It uses three environment variables for authentication: <b>CLOUDFILES_USERNAME</b> (required), <b>CLOUDFILES_APIKEY</b> (required), <b>CLOUDFILES_AUTHURL</b> (optional)</p>
<p>If <b>CLOUDFILES_AUTHURL</b> is unspecified it will default to the value provided by python-cloudfiles, which points to rackspace, hence this value <i>must</i> be set in order to use other cloud files providers.</p>
 <h2>A NOTE ON DROPBOX ACCESS</h2>
<dl> 
<dt>1.</dt> 
<dd>First of all Dropbox backend requires valid authentication token. It should be passed via <b>DPBX_ACCESS_TOKEN</b> environment variable. <br/> To obtain it please create 'Dropbox API' application at: https://www.dropbox.com/developers/apps/create <br/> Then visit app settings and just use 'Generated access token' under OAuth2 section. <br/> Alternatively you can let duplicity generate access token itself. In such case temporary export <b>DPBX_APP_KEY ,</b> <b>DPBX_APP_SECRET</b> using values from app settings page and run duplicity interactively. <br/> It will print the URL that you need to open in the browser to obtain OAuth2 token for the application. Just follow on-screen instructions and then put generated token to <b>DPBX_ACCESS_TOKEN</b> variable. Once done, feel free to unset <b>DPBX_APP_KEY and</b> <b>DPBX_APP_SECRET</b>  </dd> 
<dt>2.</dt> 
<dd>&quot;some_dir&quot; must already exist in the Dropbox folder. Depending on access token kind it may be:</dd>
</dl> <p><b>Full Dropbox:</b> path is absolute and starts from 'Dropbox' root folder.
<br/>
<b>App Folder:</b> path is related to application folder. Dropbox client will show it in <b>~/Dropbox/Apps/&lt;app-name&gt;</b></p> 
<dl> 
<dt>3.</dt> 
<dd>When using Dropbox for storage, be aware that all files, including the ones in the Apps folder, will be synced to all connected computers. You may prefer to use a separate Dropbox account specially for the backups, and not connect any computers to that account. Alternatively you can configure selective sync on all computers to avoid syncing of backup files  </dd>
</dl> <h2>A NOTE ON FILENAME PREFIXES</h2>
<p>Filename prefixes can be used in <b>multi backend </b> with <b>mirror </b> mode to define affinity rules. They can also be used in conjunction with S3 lifecycle rules to transition archive files to Glacier, while keeping metadata (signature and manifest files) on S3.</p>
<p>Duplicity does not require access to archive files except when restoring from backup.</p>
 <h2>A NOTE ON GOOGLE CLOUD STORAGE (GCS via Interoperable Access)</h2> <h3>Overview</h3>
<p>Duplicity access to GCS currently relies on it's Interoperability API (basically S3 for GCS). This needs to actively be enabled before access is possible. For details read the next section <b>Preparations</b> below.</p>
 <h3>Preparations</h3>
<dl> 
<dt>1.</dt> 
<dd>login on https://console.cloud.google.com/</dd> 
<dt>2.</dt> 
<dd>go to <b>Cloud Storage-&gt;Settings-&gt;Interoperability</b></dd> 
<dt>3.</dt> 
<dd>create a <b>Service account</b> (if needed)</dd> 
<dt>4.</dt> 
<dd>create <b>Service account HMAC</b> access key and secret (<b>!!instantly copy!!</b> the secret, it can NOT be recovered later)</dd> 
<dt>5.</dt> 
<dd>go to <b>Cloud Storage-&gt;Browser</b></dd> 
<dt>6.</dt> 
<dd>create a bucket</dd> 
<dt>7.</dt> 
<dd>add permissions for <b>Service account</b> that was used to set up Interoperability access above  </dd>
</dl>
<p>Once set up you can use the generated Interoperable Storage Access key and secret and pass them to duplicity as described in the next section.</p>
 <h3>Usage</h3>
<p>The following examples show accessing GCS via S3 for a collection-status action. The shown env vars, options and url format can be applied for all other actions as well of course.</p>
<p>using <b>boto3</b> supplying the <b>--s3-endpoint-url</b> manually.</p>

<p>AWS_ACCESS_KEY_ID=&lt;keyid&gt; AWS_SECRET_ACCESS_KEY=&lt;secret&gt; duplicity collection-status s3:///&lt;bucket&gt;/&lt;folder&gt; --s3-endpoint-url=https://storage.googleapis.com</p>
 <h2>A NOTE ON GDRIVE BACKEND</h2>
<p>GDrive: is a rewritten PyDrive: backend with less dependencies, and a simpler setup - it uses the JSON keys downloaded directly from Google Cloud Console.</p>
<p>Note Google has 2 drive methods, `Shared(previously Team) Drives` and `My Drive`, both can be shared but require different addressing</p>
<p><b>For a Google Shared Drives folder</b></p>
<p>Share Drive ID specified as a query parameter, driveID, in the backend URL. Example: <br/> gdrive://developer.gserviceaccount.com/target-folder/?driveID=&lt;SHARED DRIVE ID&gt;</p>
<p><b>For a Google My Drive based shared folder</b></p>
<p>MyDrive folder ID specified as a query parameter, myDriveFolderID, in the backend URL Example <br/> export GOOGLE_SERVICE_ACCOUNT_URL=&lt;serviceaccount-name&gt;@&lt;serviceaccount-name&gt;.iam.gserviceaccount.com <br/> gdrive://${GOOGLE_SERVICE_ACCOUNT_URL}/&lt;target-folder-name-in-myDriveFolder&gt;?myDriveFolderID=root</p>

<p>There are also two ways to authenticate to use GDrive: with a regular account or with a &quot;service account&quot;. With a service account, a separate account is created, that is only accessible with Google APIs and not a web login. With a regular account, you can store backups in your normal Google Drive.</p>
<p>To use a service account, go to the Google developers console at https://console.developers.google.com. Create a project, and make sure Drive API is enabled for the project. In the &quot;Credentials&quot; section, click &quot;Create credentials&quot;, then select Service Account with JSON key.</p>
<p>The GOOGLE_SERVICE_JSON_FILE environment variable needs to contain the path to the JSON file on duplicity invocation.</p>
<p>export GOOGLE_SERVICE_JSON_FILE=&lt;path-to-serviceaccount-credentials.json&gt;</p>

<p>The alternative is to use a regular account. To do this, start as above, but when creating a new Client ID, select &quot;Create OAuth client ID&quot;, with application type of &quot;Desktop app&quot;. Download the client_secret.json file for the new client, and set the GOOGLE_CLIENT_SECRET_JSON_FILE environment variable to the path to this file, and GOOGLE_CREDENTIALS_FILE to a path to a file where duplicity will keep the authentication token - this location must be writable.</p>
<p><b>NOTE:</b> As a sanity check, GDrive checks the host and username from the URL against the JSON key, and refuses to proceed if the addresses do not match. Either the email (for the service accounts) or Client ID (for regular OAuth accounts) must be present in the URL. See <b>URL FORMAT</b> above.</p>
 <h3>First run / OAuth 2.0 authorization</h3>
<p>During the first run, you will be prompted to visit an URL in your browser to grant access to your Google Drive. A temporary HTTP-service will be started on a <b>local network interface</b> for this purpose (by default on http://localhost:8080/). Ip-address/host and port can be adjusted if need be by providing the environment variables GOOGLE_OAUTH_LOCAL_SERVER_HOST, GOOGLE_OAUTH_LOCAL_SERVER_PORT respectively.</p>
<p>If you are running duplicity in a remote location, you will need to make sure that you will be able to access the above HTTP-service with a browser utilizing e.g. port forwarding or temporary firewall permission.</p>
<p>The access credentials will be saved in the JSON file mentioned above for future use after a successful authorization.</p>
 <h2>A NOTE ON HUBIC</h2>
<p>The hubic backend requires the pyrax library to be installed on the system. See <b>REQUIREMENTS</b>. You will need to set your credentials for hubiC in a file called ~/.hubic_credentials, following this pattern:</p>
 <pre>[hubic]
email = your_email
password = your_password
client_id = api_client_id
client_secret = api_secret_key
redirect_uri = http://localhost/</pre>  <h2>A NOTE ON IMAP</h2>
<p>An IMAP account can be used as a target for the upload. The userid may be specified and the password will be requested.</p>
<p>The <b>from_address_prefix</b> may be specified (and probably should be). The text will be used as the &quot;From&quot; address in the IMAP server. Then on a restore (or list) action the <b>from_address_prefix</b> will distinguish between different backups.</p>
 <h2>A NOTE ON MEDIAFIRE BACKEND</h2>
<p>This backend requires <b>mediafire</b> python library to be installed on the system. See <b>REQUIREMENTS</b>.</p>
<p>Use URL escaping for username (and password, if provided via command line):</p>

<p>mf://duplicity%40example.com@mediafire.com/some_folder</p>
<p>The destination folder will be created for you if it does not exist.</p>
 <h2>A NOTE ON MULTI BACKEND</h2>
<p>The multi backend allows duplicity to combine the storage available in more than one backend store (e.g., you can store across a google drive account and a onedrive account to get effectively the combined storage available in both). The URL path specifies a JSON formatted config file containing a list of the backends it will use. The URL may also specify &quot;query&quot; parameters to configure overall behavior. Each element of the list must have a &quot;url&quot; element, and may also contain an optional &quot;description&quot; and an optional &quot;env&quot; list of environment variables used to configure that backend.</p> <h3>Query Parameters</h3>
<p>Query parameters come after the file URL in standard HTTP format for example:</p> <pre>multi:///path/to/config.json?mode=mirror&amp;onfail=abort
multi:///path/to/config.json?mode=stripe&amp;onfail=continue
multi:///path/to/config.json?onfail=abort&amp;mode=stripe
multi:///path/to/config.json?onfail=abort</pre><p>Order does not matter, however unrecognized parameters are considered an error.</p>
<dl> 
<dt><b>mode=</b><i>stripe</i></dt> 
<dd>This mode (the default) performs round-robin access to the list of backends. In this mode, all backends must be reliable as a loss of one means a loss of one of the archive files.  </dd> 
<dt><b>mode=</b><i>mirror</i></dt> 
<dd>This mode accesses backends as a RAID1-store, storing every file in every backend and reading files from the first-successful backend. A loss of any backend should result in no failure. Note that backends added later will only get new files and may require a manual sync with one of the other operating ones.  </dd> 
<dt><b>onfail=</b><i>continue</i></dt> 
<dd>This setting (the default) continues all write operations in as best-effort. Any failure results in the next backend tried. Failure is reported only when all backends fail a given operation with the error result from the last failure.  </dd> 
<dt><b>onfail=</b><i>abort</i></dt> 
<dd>This setting considers any backend write failure as a terminating condition and reports the error. Data reading and listing operations are independent of this and will try with the next backend on failure.</dd>
</dl> <h3>JSON File Example</h3> <pre>[
 {
  &quot;description&quot;: &quot;a comment about the backend&quot;
  &quot;url&quot;: &quot;abackend://myuser@domain.com/backup&quot;,
  &quot;env&quot;: [
    {
     &quot;name&quot; : &quot;MYENV&quot;,
     &quot;value&quot; : &quot;xyz&quot;
    },
    {
     &quot;name&quot; : &quot;FOO&quot;,
     &quot;value&quot; : &quot;bar&quot;
    }
   ],
   &quot;prefixes&quot;: [&quot;prefix1_&quot;, &quot;prefix2_&quot;]
 },
 {
  &quot;url&quot;: &quot;file:///path/to/dir&quot;
 }
]</pre>  <h2>A NOTE ON ONEDRIVE BACKEND</h2>
<p>onedrive:// works with both personal and business onedrive as well as sharepoint drives. On first use you be provided with an URL to with a microsoft account. Open it in your web browser.</p>
<p>After authenticating, copy the redirected URL back to duplicity. Duplicity will fetch a token and store it in ~/.duplicity_onedrive_oauthtoken.json. This location can be overridden by setting the DUPLICITY_ONEDRIVE_TOKEN environment variable.</p>
<p>Duplicity uses a default App ID registered with Microsoft Azure AD. It will need to be approved by an administrator of your Office365 Tenant on a business account.</p>
 <h3>Register and set your own microsoft app id</h3>
<dl> 
<dt>1.</dt> 
<dd>visit https://portal.azure.com  </dd> 
<dt>2.</dt> 
<dd>Choose &quot;Enterprise Applications&quot;, then &quot;Create your own Application&quot;  </dd> 
<dt>3.</dt> 
<dd>Input your application name and select &quot;Register an application to integrate with Azure AD&quot;.  </dd> 
<dt>4.</dt> 
<dd>Continue to the next page and set the redirect uri to &quot;https://login.microsoftonline.com/common/oauth2/nativeclient&quot;, choosing &quot;Public client/native&quot; from the dropdown. Click create.  </dd> 
<dt>5.</dt> 
<dd>Find the application id in &quot;Enterprise Applications&quot; and set the environment variable DUPLICITY_ONEDRIVE_CLIENT_ID to it. <p>More information on Microsoft Apps at: https://learn.microsoft.com/en-us/azure/active-directory/develop/quickstart-register-app</p>  </dd>
</dl> <h3>Backup to a sharepoint site instead of onedrive</h3>
<p>to use a sharepoint site you need to find and provide the site's tenant and site id.</p>

<dl> 
<dt>1.</dt> 
<dd>Login with your Microsoft Account at https://&lt;o365_tenant&gt;.sharepoint.com/  </dd> 
<dt>2.</dt> 
<dd>Navigate to https://&lt;o365_tenant&gt;.sharepoint.com/sites/&lt;path_to_site&gt;/_api/site/id  </dd> 
<dt>3.</dt> 
<dd>Copy the disyplayed UUID (site_id) and set the DUPLICITY_ONEDRIVE_ROOT environment variable to &quot;sites/&lt;o365_tenant&gt;.sharepoint.com,&lt;site_id&gt;/drive&quot;  </dd>
</dl> <h2>A NOTE ON PAR2 WRAPPER BACKEND</h2>
<p>Par2 Wrapper Backend can be used in combination with all other backends to create recovery files. Just add <b>par2+</b> before a regular scheme (e.g. <i>par2+ftp://user@host/dir</i> or <i>par2+s3+http://bucket_name</i> ). This will create par2 recovery files for each archive and upload them all to the wrapped backend.</p>
<p>Before restoring, archives will be verified. Corrupt archives will be repaired on the fly if there are enough recovery blocks available.</p>
<p>Use <b>--par2-redundancy </b><i>percent</i> to adjust the size (and redundancy) of recovery files in <i>percent.</i></p>
 <h2>A NOTE ON PCA ACCESS</h2>
<p>PCA is a long-term data archival solution by OVH. It runs a slightly modified version of Openstack Swift introducing latency in the data retrieval process. It is a good pick for a <b>multi backend </b> configuration where receiving volumes while another backend is used to store manifests and signatures.</p>
<p>The backend requires python-switclient to be installed on the system. python-keystoneclient is also needed to interact with OpenStack's Keystone Identity service. See <b>REQUIREMENTS</b>.</p>
<p>It uses following environment variables for authentication: <b>PCA_USERNAME</b> (required), <b>PCA_PASSWORD</b> (required), <b>PCA_AUTHURL</b> (required), <b>PCA_USERID</b> (optional), <b>PCA_TENANTID</b> (optional, but either the tenant name or tenant id must be supplied) <b>PCA_REGIONNAME</b> (optional), <b>PCA_TENANTNAME</b> (optional, but either the tenant name or tenant id must be supplied)</p>
<p>If the user was previously authenticated, the following environment variables can be used instead: <b>PCA_PREAUTHURL</b> (required), <b>PCA_PREAUTHTOKEN</b> (required)</p>
<p>If <b>PCA_AUTHVERSION</b> is unspecified, it will default to version 2.</p>
 <h2>A NOTE ON PYDRIVE BACKEND</h2>
<p>The pydrive backend requires Python PyDrive package to be installed on the system. See <b>REQUIREMENTS</b>.</p>
<p>There are two ways to use PyDrive: with a regular account or with a &quot;service account&quot;. With a service account, a separate account is created, that is only accessible with Google APIs and not a web login. With a regular account, you can store backups in your normal Google Drive.</p>
<p>To use a service account, go to the Google developers console at https://console.developers.google.com. Create a project, and make sure Drive API is enabled for the project. Under &quot;APIs and auth&quot;, click Create New Client ID, then select Service Account with P12 key.</p>
<p>Download the .p12 key file of the account and convert it to the .pem format: <br/> openssl pkcs12 -in XXX.p12 -nodes -nocerts &gt; pydriveprivatekey.pem</p>
<p>The content of .pem file should be passed to <b>GOOGLE_DRIVE_ACCOUNT_KEY</b> environment variable for authentication.</p>
<p>The email address of the account will be used as part of URL. See <b>URL FORMAT</b> above.</p>
<p>The alternative is to use a regular account. To do this, start as above, but when creating a new Client ID, select &quot;Installed application&quot; of type &quot;Other&quot;. Create a file with the following content, and pass its filename in the <b>GOOGLE_DRIVE_SETTINGS</b> environment variable:</p>
 <pre>client_config_backend: settings
client_config:
    client_id: &lt;Client ID from developers' console&gt;
    client_secret: &lt;Client secret from developers' console&gt;
save_credentials: True
save_credentials_backend: file
save_credentials_file: &lt;filename to cache credentials&gt;
get_refresh_token: True</pre> <p>In this scenario, the username and host parts of the URL play no role; only the path matters. During the first run, you will be prompted to visit an URL in your browser to grant access to your drive. Once granted, you will receive a verification code to paste back into Duplicity. The credentials are then cached in the file references above for future use.</p>
 <h2>A NOTE ON RCLONE BACKEND</h2>
<p>Rclone is a powerful command line program to sync files and directories to and from various cloud storage providers.</p>
 <h3>Usage</h3>
<p>Once you have configured an rclone remote via</p>

<p>rclone config</p>
<p>and successfully set up a remote (e.g. gdrive for Google Drive), assuming you can list your remote files with</p>

<p>rclone ls gdrive:mydocuments</p>
<p>you can start your backup with</p>

<p>duplicity /mydocuments rclone://gdrive:/mydocuments</p>
<p>Please note the slash after the second colon. Some storage provider will work with or without slash after colon, but some other will not. Since duplicity will complain about malformed URL if a slash is not present, always put it after the colon, and the backend will handle it for you.</p>
 <h3>Options</h3>
<p>Note that all rclone options can be set by env vars as well. This is properly documented here</p>

<p>https://rclone.org/docs/</p>
<p>but in a nutshell you need to take the long option name, strip the leading --, change - to _, make upper case and prepend RCLONE_. for example</p>

<p>the equivalent of '--stats 5s' would be the env var RCLONE_STATS=5s</p>
 <h2>A NOTE ON SLATE BACKEND</h2>
<p>Three environment variables are used with the slate backend: <br/> 1. <b>`SLATE_API_KEY`</b> - Your slate API key <br/> 2. <b>`SLATE_SSL_VERIFY`</b> - either '1'(True) or '0'(False) for ssl verification (optional - True by default) <br/> 3. <b>`PASSPHRASE`</b> - your gpg passhprase for encryption (optional - will be prompted if not set or not used at all if using the `--no-encryption` parameter)</p>
<p>To use the slate backend, use the following scheme:</p>
<p>slate://[slate-id]</p>
<p>e.g. Full backup of current directory to slate:</p>
<p>duplicity full . &quot;slate://6920df43-5c3w-2x7i-69aw-2390567uav75&quot;</p>
<p>Here's a demo: https://gitlab.com/Shr1ftyy/duplicity/uploads/675664ef0eb431d14c8e20045e3fafb6/slate_demo.mp4</p>
 <h2>A NOTE ON SSH BACKENDS</h2>
<p>The <i>ssh backends</i> support <i>sftp</i> and <i>scp/ssh</i> transport protocols. This is a known user-confusing issue as these are fundamentally different. If you plan to access your backend via one of those please inform yourself about the requirements for a server to support <i>sftp</i> or <i>scp/ssh</i> access. To make it even more confusing the user can choose between several ssh backends via a scheme prefix: paramiko+ (default), pexpect+, lftp+... . <br/> paramiko &amp; pexpect support <b>--use-scp</b>, <b>--ssh-askpass</b> and <b>--ssh-options</b>. Only the <b>pexpect</b> backend allows one to define <b>--scp-command</b> and <b>--sftp-command</b>.</p>
<p><b>SSH paramiko backend </b>(default) is a complete reimplementation of ssh protocols natively in python. Advantages are speed and maintainability. Minor disadvantage is that extra packages are needed as listed in <b>REQUIREMENTS</b>. In <i>sftp</i> (default) mode all operations are done via the according sftp commands. In <i>scp</i> mode ( <i>--use-scp</i> ) though scp access is used for put/get operations but listing is done via ssh remote shell.</p>
<p><b>SSH pexpect backend</b> is the legacy ssh backend using the command line ssh binaries via pexpect. Older versions used <i>scp</i> for get and put operations and <i>sftp</i> for list and delete operations. The current version uses <i>sftp</i> for all four supported operations, unless the <i>--use-scp</i> option is used to revert to old behavior.</p>
<p><b>SSH lftp backend</b> is simply there because lftp can interact with the ssh cmd line binaries. It is meant as a last resort in case the above options fail for some reason.</p>
 <h3>Why use sftp instead of scp?</h3>
<p>The change to sftp was made in order to allow the remote system to chroot the backup, thus providing better security and because it does not suffer from shell quoting issues like scp. Scp also does not support any kind of file listing, so sftp or ssh access will always be needed in addition for this backend mode to work properly. Sftp does not have these limitations but needs an sftp service running on the backend server, which is sometimes not an option.</p>
 <h2>A NOTE ON SSL CERTIFICATE VERIFICATION</h2>
<p>Certificate verification as implemented right now [02.2016] only in the webdav and lftp backends. older pythons 2.7.8- and older lftp binaries need a file based database of certification authority certificates (cacert file). <br/> Newer python 2.7.9+ and recent lftp versions however support the system default certificates (usually in /etc/ssl/certs) and also giving an alternative ca cert folder via <b>--ssl-cacert-path</b>.</p>
<p>The cacert file has to be a <b>PEM</b> formatted text file as currently provided by the <b>CURL</b> project. See</p>

<p>http://curl.haxx.se/docs/caextract.html</p>
<p>After creating/retrieving a valid cacert file you should copy it to either</p>

<p>~/.duplicity/cacert.pem
<br/>
~/duplicity_cacert.pem
<br/>
/etc/duplicity/cacert.pem</p>
<p>Duplicity searches it there in the same order and will fail if it can't find it. You can however specify the option <b>--ssl-cacert-file</b><i> &lt;file&gt;</i> to point duplicity to a copy in a different location.</p>
<p>Finally there is the <b>--ssl-no-check-certificate</b> option to disable certificate verification altogether, in case some ssl library is missing or verification is not wanted. Use it with care, as even with self signed servers manually providing the private ca certificate is definitely the safer option.</p>
 <h2>A NOTE ON SWIFT (OPENSTACK OBJECT STORAGE) ACCESS</h2>
<p>Swift is the OpenStack Object Storage service. <br/> The backend requires python-switclient to be installed on the system. python-keystoneclient is also needed to use OpenStack's Keystone Identity service. See <b>REQUIREMENTS</b>.</p>
<p>It uses following environment variables for authentication:</p>

<p><b>SWIFT_USERNAME</b> (required),
<br/>
<b>SWIFT_PASSWORD</b> (required),
<br/>
<b>SWIFT_AUTHURL</b> (required),
<br/>
<b>SWIFT_TENANTID</b> or <b>SWIFT_TENANTNAME</b> (required with SWIFT_AUTHVERSION=2, can alternatively be defined in SWIFT_USERNAME like e.g. SWIFT_USERNAME=&quot;tenantname:user&quot;),
<br/>
<b>SWIFT_PROJECT_ID</b> or <b>SWIFT_PROJECT_NAME</b> (required with SWIFT_AUTHVERSION=3),
<br/>
<b>SWIFT_USERID</b> (optional, required only for IBM Bluemix ObjectStorage),
<br/>
<b>SWIFT_REGIONNAME</b> (optional).</p>
<p>If the user was previously authenticated, the following environment variables can be used instead: <b>SWIFT_PREAUTHURL</b> (required), <b>SWIFT_PREAUTHTOKEN</b> (required)</p>
<p>If <b>SWIFT_AUTHVERSION</b> is unspecified, it will default to version 1.</p>
 <h2>A NOTE ON SYMMETRIC ENCRYPTION AND SIGNING</h2>
<p>Signing and symmetrically encrypt at the same time with the gpg binary on the command line, as used within duplicity, is a specifically challenging issue. Tests showed that the following combinations proved working.</p>
<p>1. Setup gpg-agent properly. Use the option <b>--use-agent</b> and enter both passphrases (symmetric and sign key) in the gpg-agent's dialog.</p>
<p>2. Use a <b>PASSPHRASE</b> for symmetric encryption of your choice but the signing key has an <b>empty</b> passphrase.</p>
<p>3. The used <b>PASSPHRASE</b> for symmetric encryption and the passphrase of the signing key are identical.</p>
 <h2>A NOTE ON THE XORRISO BACKEND</h2>
<p>This backend uses the xorriso tool to append backups to optical media or ISO9660 images.</p>
<p>Use the following environment variables for more settings:</p>
<p><b>XORRISO_PATH</b>, set an alternative path to the xorriso executable
<br/>
<b>XORRISO_WRITE_SPEED</b>, specify the speed for writing to the optical disc. One of [min, max]
<br/>
<b>XORRISO_ASSERT_VOLID</b>, specify the required volume ID of the ISO. Aborts when the actual volume ID is different.
<br/>
<b>XORRISO_ARGS</b>, for expert use only. Pass arbitrary arguments to xorriso. Example: XORRISO_ARGS='-md5 all'</p>
 <h2>ARGPARSE PROBLEM</h2>
<p>Since we converted command line parsing from <b>optparse</b> to <b>argparse</b> one bug has haunted our efforts. Values that look like options are interpreted as options. That means that something like</p>
<p>--gpg-options '--homedir=/home/user'</p>
<p>is not treated as option and corresponding value, but as two different options leading --gpg-options to complain that it misses it's value. To work around this problem, you will need to bind them with '=' like so:</p>
<p>--gpg-options=&quot;--homedir=/home/user&quot;</p>
<p>The argparse bug is here:</p>
<p>https://github.com/python/cpython/issues/53580 .</p>
<p>If you feel inclined to go there and add a supporting comment to push for a fix. With enough upvotes the bug may be fixed.</p>
<p>Note that in the bug report itself, the '=' workaround is never mentioned, but we have found this to be the cleanest and most readable of the workarounds we have seen.</p>
 <h2>KNOWN ISSUES / BUGS</h2>
<p>Hard links currently unsupported (they will be treated as non-linked regular files).</p>
<p>Bad signatures will be treated as empty instead of logging appropriate error message.</p>
 <h2>OPERATION AND DATA FORMATS</h2>
<p>This section describes duplicity's basic operation and the format of its data files. It should not be necessary to read this section to use duplicity.</p>
<p>The files used by duplicity to store backup data are tarfiles in GNU tar format. For incremental backups, new files are saved normally in the tarfile. But when a file changes, instead of storing a complete copy of the file, only a diff is stored, as generated by <b><a href="/docs/linux/man/1-rdiff/">rdiff</a></b>(1). If a file is deleted, a 0 length file is stored in the tar. It is possible to restore a duplicity archive &quot;manually&quot; by using <b>tar</b> and then <b>cp</b>, <b>rdiff</b>, and <b>rm</b> as necessary. These duplicity archives have the extension <b>difftar</b>.</p>
<p>Both full and incremental backup sets have the same format. In effect, a full backup set is an incremental one generated from an empty signature (see below). The files in full backup sets will start with <b>duplicity-full</b> while the incremental sets start with <b>duplicity-inc</b>. When restoring, duplicity applies patches in order, so deleting, for instance, a full backup set may make related incremental backup sets unusable.</p>
<p>In order to determine which files have been deleted, and to calculate diffs for changed files, duplicity needs to process information about previous sessions. It stores this information in the form of tarfiles where each entry's data contains the signature (as produced by <b>rdiff</b>) of the file instead of the file's contents. These signature sets have the extension <b>sigtar</b>.</p>
<p>Signature files are not required to restore a backup set, but without an up-to-date signature, duplicity cannot append an incremental backup to an existing archive.</p>
<p>To save bandwidth, duplicity generates full signature sets and incremental signature sets. A full signature set is generated for each full backup, and an incremental one for each incremental backup. These start with <b>duplicity-full-signatures</b> and <b>duplicity-new-signatures</b> respectively. These signatures will be stored both locally and remotely. The remote signatures will be encrypted if encryption is enabled. The local signatures will not be encrypted and stored in the archive dir (see <b>--archive-dir</b>).</p>
 <h2>REQUIREMENTS</h2>
<p>Duplicity requires a POSIX-like operating system with a <b>python</b> interpreter version 3.9+ installed. It is best used under GNU/Linux.</p>
<p>Some backends also require additional components (probably available as packages for your specific platform):</p>

<dl> 
<dt><b>Amazon Drive backend</b></dt> 
<dd><b>python-requests</b> - http://python-requests.org <br/> <b>python-requests-oauthlib</b> - https://github.com/requests/requests-oauthlib  </dd> 
<dt><b>azure backend</b> (Azure Storage Blob Service)</dt> 
<dd><b>Microsoft Azure Storage Blobs client library for Python</b> - https://pypi.org/project/azure-storage-blob/  </dd> 
<dt><b>boto3 backend</b> (S3 Amazon Web Services, Google Cloud Storage) (default)</dt> 
<dd><b>boto3 version 1.x</b> - https://github.com/boto/boto3  </dd> 
<dt><b>box backend</b> (box.com)</dt> 
<dd><b>boxsdk</b> - https://github.com/box/box-python-sdk  </dd> 
<dt><b>cfpyrax backend</b> (Rackspace Cloud) and <b>hubic backend</b> (hubic.com)</dt> 
<dd><b>Rackspace CloudFiles Pyrax API</b> - http://docs.rackspace.com/sdks/guide/content/python.html  </dd> 
<dt><b>dpbx backend</b> (Dropbox)</dt> 
<dd><b>Dropbox Python SDK</b> - https://www.dropbox.com/developers/reference/sdk  </dd> 
<dt><b>gdocs gdata backend</b> (legacy)</dt> 
<dd><b>Google Data APIs Python Client Library</b> - http://code.google.com/p/gdata-python-client/  </dd> 
<dt><b>gdocs pydrive backend</b>(default)</dt> 
<dd>see pydrive backend  </dd> 
<dt><b>gio backend</b> (Gnome VFS API)</dt> 
<dd><b>PyGObject</b> - http://live.gnome.org/PyGObject <br/> <b>D-Bus</b> (dbus)- http://www.freedesktop.org/wiki/Software/dbus  </dd> 
<dt><b>lftp backend</b> (needed for ftp, ftps, fish [over ssh] - also supports sftp, webdav[s])</dt> 
<dd><b>LFTP Client</b> - http://lftp.yar.ru/  </dd> 
<dt><b>MEGA backend (only works for accounts created prior to November 2018)</b> (mega.nz)</dt> 
<dd><b>megatools client</b> - https://github.com/megous/megatools  </dd> 
<dt><b>MEGA v2 and v3 backend (works for all MEGA accounts)</b> (mega.nz)</dt> 
<dd><b>MEGAcmd client</b> - https://mega.nz/cmd  </dd> 
<dt><b>multi backend</b></dt> 
<dd><b>Multi -- store to more than one backend</b> <br/> (also see <b>A NOTE ON MULTI BACKEND</b> ) below.  </dd> 
<dt><b>ncftp backend</b> (ftp, select via ncftp+ftp://)</dt> 
<dd><b>NcFTP</b> - http://www.ncftp.com/  </dd> 
<dt><b>OneDrive backend</b> (Microsoft OneDrive)</dt> 
<dd><b>python-requests-oauthlib</b> - https://github.com/requests/requests-oauthlib  </dd> 
<dt><b>Par2 Wrapper Backend</b></dt> 
<dd><b>par2cmdline</b> - http://parchive.sourceforge.net/  </dd> 
<dt><b>pydrive backend</b></dt> 
<dd><b>PyDrive -- a wrapper library of google-api-python-client</b> - https://pypi.python.org/pypi/PyDrive <br/> (also see <b>A NOTE ON PYDRIVE BACKEND</b> ) below.  </dd> 
<dt><b>rclone backend</b></dt> 
<dd><b>rclone</b> - https://rclone.org/  </dd> 
<dt><b>rsync backend</b></dt> 
<dd><b>rsync client binary</b> - http://rsync.samba.org/  </dd> 
<dt><b>ssh paramiko backend</b> (default)</dt> 
<dd><b>paramiko</b> (SSH2 for python) - http://pypi.python.org/pypi/paramiko (downloads); http://github.com/paramiko/paramiko (project page) <br/> <b>pycrypto</b> (Python Cryptography Toolkit) - http://www.dlitz.net/software/pycrypto/  </dd> 
<dt><b>ssh pexpect backend</b>(legacy)</dt> 
<dd><b>sftp/scp client binaries</b> OpenSSH - http://www.openssh.com/ <br/> <b>Python pexpect module</b> - http://pexpect.sourceforge.net/pexpect.html  </dd> 
<dt><b>swift backend (OpenStack Object Storage)</b></dt> 
<dd><b>Python swiftclient module</b> - https://github.com/openstack/python-swiftclient/ <br/> <b>Python keystoneclient module</b> - https://github.com/openstack/python-keystoneclient/  </dd> 
<dt><b>webdav backend</b></dt> 
<dd><b>certificate authority database file</b> for ssl certificate verification of HTTPS connections - http://curl.haxx.se/docs/caextract.html <br/> (also see <b>A NOTE ON SSL CERTIFICATE VERIFICATION</b>). <br/> <b>Python kerberos module</b> for kerberos authentication - https://github.com/02strich/pykerberos  </dd> 
<dt><b>MediaFire backend</b></dt> 
<dd><b>MediaFire Python Open SDK</b> - https://pypi.python.org/pypi/mediafire/  </dd> 
<dt><b>xorriso backend</b></dt> 
<dd><b>xorriso</b> - https://www.gnu.org/software/xorriso/  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>Original Author</b> - Ben Escoto &lt;bescoto@stanford.edu&gt;</p>
<p><b>Current Maintainer</b> - Kenneth Loafman &lt;kenneth@loafman.com&gt;</p>

<dl> 
<dt><b>Continuous Contributors</b></dt> 
<dd>Edgar Soldin, Mike Terry</dd>
</dl>
<p>Most backends were contributed individually. Information about their authorship may be found in the according file's header.</p>
<p>Also we'd like to thank everybody posting issues to the mailing list or on launchpad, sending in patches or contributing otherwise. Duplicity wouldn't be as stable and useful if it weren't for you.</p>
<p>A special thanks goes to rsync.net, a Cloud Storage provider with explicit support for duplicity, for several monetary donations and for providing a special &quot;duplicity friends&quot; rate for their offsite backup service. Email info@rsync.net for details.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-python/">python</a>(1)</b>, <b><a href="/docs/linux/man/1-rdiff/">rdiff</a>(1)</b>.</p>
