---
title: "storeBackup(1)"
name: "storebackup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storebackup/"
description: "storeBackup.pl – fancy compressing managing checksumming hard-linking deduplicating 'cp -ua'"
---

<p>storeBackup.pl – fancy compressing managing checksumming <br/> hard-linking deduplicating 'cp -ua'</p> <h2>DESCRIPTION</h2>
<p>This program copies trees to another location. Every file copied is potentially compressed (see --exceptSuffix). The backups after the first backup will compare the files with an md5 checksum with the last stored version. If they are equal, it will only make an hard link to it. It will also check mtime, ctime and size to recognize idential files in older backups very fast. It can also backup big image files fast and efficiently on a per block basis (data deduplication).</p>
<p>You can overwrite options in the configuration file on the command line.</p> <h2>SYNOPSIS</h2>
<pre><code>        storeBackup.pl --help
or    
        storeBackup.pl -g configFile
or
        storeBackup.pl [-f configFile] [-s sourceDir]
              [-b backupDirectory] [-S series] [--checkCompr] [--print]
              [-T tmpdir] [-L lockFile] [--unlockBeforeDel] 
              [--exceptDirs dir1] [--contExceptDirsErr]
              [--includeDirs dir1]
              [--exceptRule rule] [--includeRule rule]
              [--exceptTypes types]
              [--specialTypeArchiver archiver [--archiveTypes types]]
              [--cpIsGnu] [--linkSymlinks]
              [--precommand job] [--postcommand job]
              [--followLinks depth] [--stayInFileSystem] [--highLatency]
              [--ignorePerms] [--lateLinks [--lateCompress]] [--autorepair]
              [--checkBlocksSuffix suffix] [--checkBlocksMinSize size]
              [--checkBlocksBS] [--checkBlocksCompr check|yes|no]
              [--checkBlocksParallel] [--queueBlock]
              [--checkBlocksRule0 rule [--checkBlocksBS0 size]
               [--checkBlocksCompr0 key] [--checkBlocksRead0 filter]
               [--checkBlocksParallel0]]
              [--checkBlocksRule1 rule [--checkBlocksBS1 size]
               [--checkBlocksCompr1 key] [--checkBlocksRead1 filter]
               [--checkBlocksParallel1]]
              [--checkBlocksRule2 rule [--checkBlocksBS2 size]
               [--checkBlocksCompr2 kdey] [--checkBlocksRead2 filter]
               [--checkBlocksParallel2]]
              [--checkBlocksRule3 rule [--checkBlocksBS3 size]
               [--checkBlocksCompr3 key] [--checkBlocksRead3 filter]
               [--checkBlocksParallel3]]
              [--checkBlocksRule4 rule [--checkBlocksBS4 size]
               [--checkBlocksCompr4 key] [--checkBlocksRead4 filter]
               [--checkBlocksParallel4]]
              [--checkDevices0 list [--checkDevicesDir0]
               [--checkDevicesBS0] [checkDevicesCompr0 key]
               [--checkDevicesParallel0]]
              [--checkDevices1 list [--checkDevicesDir1]
               [--checkDevicesBS1] [checkDevicesCompr1 key]
               [--checkDevicesParallel1]]
              [--checkDevices2 list [--checkDevicesDir2]
               [--checkDevicesBS2] [checkDevicesCompr2 key]
               [--checkDevicesParallel2]]
              [--checkDevices3 list [--checkDevicesDir3]
               [--checkDevicesBS3] [checkDevicesCompr3 key]
               [--checkDevicesParallel3]]
              [--checkDevices4 list [--checkDevicesDir4]
               [--checkDevicesBS4] [checkDevicesCompr4 key]
               [--checkDevicesParallel1]]
              [--saveRAM] [-c compress] [-u uncompress] [-p postfix]
              [--noCompress number] [--queueCompress number]
              [--noCopy number] [--queueCopy number]
              [--withUserGroupStat] [--userGroupStatFile filename]
              [--exceptSuffix suffixes] [--addExceptSuffix suffixes]
              [--compressSuffix] [--minCompressSize size] [--comprRule]
              [--doNotCompressMD5File] [--chmodMD5File] [-v]
              [-d level] [--progressReport number[,timeframe]]
              [--ignoreReadError] [--suppressInfo]
              [--suppressWarning key] [--linkToRecent name]
              [--doNotDelete] [--deleteNotFinishedDirs] [--maxHardLinks]
              [--resetAtime] [--keepAll timePeriod] [--keepWeekday entry]
              [[--keepFirstOfYear] [--keepLastOfYear]
               [--keepFirstOfMonth] [--keepLastOfMonth]
               [--firstDayOfWeek day] [--keepFirstOfWeek]
               [--keepLastOfWeek] [--keepDuplicate] [--keepMinNumber]
               [--keepMaxNumber]
                | [--keepRelative] ]
              [-l logFile
               [--plusLogStdout] [--suppressTime] [-m maxFilelen]
               [[-n noOfOldFiles] | [--saveLogs]]
               [--compressWith compressprog]]
              [--logInBackupDir [--compressLogInBackupDir]
               [--logInBackupDirFileName logFile]]
              [otherBackupSeries ...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd> <pre>    show this help
    </pre> </dd> 
<dt><b>--generate</b>, <b>-g</b></dt> 
<dd> <pre>    generate a template of the configuration file
    </pre> </dd> 
<dt><b>--checkCompr</b>, <b>-C</b></dt> 
<dd> <pre>    check compression for all files bigger than 1k to check if
    it makes sense to compress them
    overwrites options
        exceptSuffix, addExceptSuffix, minCompressSize, comprRule
    </pre> </dd> 
<dt><b>--print</b></dt> 
<dd> <pre>    print configuration read from configuration file
    or command line and stop
    </pre> </dd> 
<dt><b>--file</b>, <b>-f</b></dt> 
<dd> <pre>    configuration file (instead of or additionally to options
    on command line)
    </pre> </dd> 
<dt><b>--sourceDir</b>, <b>-s</b></dt> 
<dd> <pre>    source directory (must exist)
    </pre> </dd> 
<dt><b>--backupDir</b>, <b>-b</b></dt> 
<dd> <pre>    top level directory of all backups (must exist)
    </pre> </dd> 
<dt><b>--series</b>, <b>-S</b></dt> 
<dd> <pre>    series directory, default is 'default'
    relative path from backupDir
    </pre> </dd> 
<dt><b>--tmpdir</b>, <b>-T</b></dt> 
<dd> <pre>    directory for temporary files, default is &lt;/tmp&gt;
    </pre> </dd> 
<dt><b>--lockFile</b>, <b>-L</b></dt> 
<dd> <pre>    lock file, if exists, new instances will finish if an old
    is already running, default is $lockFile
    this type of lock files does not work across multiple servers
    and is not designed to separate storeBackup.pl and
    storeBackupUpdateBackup.pl or any other storeBackup
    process in a separate PID space.
    Default lock file for root is in /var/lock, for others in \$HOME
    </pre> </dd> 
<dt><b>--unlockBeforeDel</b></dt> 
<dd> <pre>    remove the lock file before deleting old backups
    default is to delete the lock file after removing old
    backups
    </pre> </dd> 
<dt><b>--exceptDirs</b>, <b>-e</b></dt> 
<dd> <pre>    directories to except from backing up (relative path),
    wildcards are possible and should be quoted to avoid
    replacements by the shell
    use this parameter multiple times for multiple
    directories
    </pre> </dd> 
<dt><b>--contExceptDirsErr</b></dt> 
<dd> <pre>    continue if one or more of the exceptional directories
    do not exist (default is to stop processing)
    </pre> </dd> 
<dt><b>--includeDirs</b>, <b>-i</b></dt> 
<dd> <pre>    directories to include in the backup (relative path),
    wildcards are possible and have to be quoted
    use this parameter multiple times for multiple directories
    </pre> </dd> 
<dt><b>--exceptRule</b></dt> 
<dd> <pre>    Files to exclude from backing up.
    see README: 'including / excluding files and directories'
    </pre> </dd> 
<dt><b>--includeRule</b></dt> 
<dd> <pre>    Files to include in the backug up - like exceptRule
    see README: 'including / excluding files and directories'
    </pre> </dd> 
<dt><b>--writeExcludeLog</b></dt> 
<dd> <pre>    write a file name .storeBackup.notSaved.bz2 with the names
    of all skipped files
    </pre> </dd> 
<dt><b>--exceptTypes</b></dt> 
<dd> <pre>    do not save the specified type of files, allowed: Sbcfpl
        S - file is a socket
        b - file is a block special file
        c - file is a character special file
        f - file is a plain file
        p - file is a named pipe
        l - file is a symbolic link
        Sbc can only be saved when using option [cpIsGnu]
    </pre> </dd> 
<dt><b>--archiveTypes</b></dt> 
<dd> <pre>    save the specified type of files in an archive instead saving
    them directly in the file system
    use this if you want to backup those file types but your target
    file or transport (eg. sshfs or non gnu-cp) system does not support
    those types of files
        S - file is a socket
        b - file is a block special file
        c - file is a character special file
        p - file is a named pipe
    you also have to set --specialTypeArchiver when using this option
    </pre> </dd> 
<dt><b>--specialTypeArchiver</b></dt> 
<dd> <pre>    possible values are 'cpio' or 'tar'. default is 'cpio'
    tar is not able to archive sockets
    cpio is not part of the actual posix standard any more
    </pre> </dd> 
<dt><b>--cpIsGnu</b></dt> 
<dd> <pre>    Activate this option if your systems cp is a full-featured
    GNU version. In this case you will be able to also backup
    several special file types like sockets.
    </pre> </dd> 
<dt><b>--linkSymlinks</b></dt> 
<dd> <pre>    hard link identical symlinks
    </pre> </dd> 
<dt><b>--precommand</b></dt> 
<dd> <pre>    exec job before starting the backup, checks lockFile (-L)
    before starting (e.g. can be used for rsync)
    stops execution if job returns exit status != 0
    This parameter is parsed like a line in the configuration
    file and normally has to be quoted.
    </pre> </dd> 
<dt><b>--postcommand</b></dt> 
<dd> <pre>    exec job after finishing the backup, but before erasing of
    old backups  reports if job returns exit status != 0
    This parameter is parsed like a line in the configuration
    file and normally has to be quoted.
    </pre> </dd> 
<dt><b>--followLinks</b></dt> 
<dd> <pre>    follow symbolic links like directories up to depth
    default = 0 -&gt; do not follow links
    </pre> </dd> 
<dt><b>--stayInFileSystem</b></dt> 
<dd> <pre>    only store the contents of file systems named by
    --sourceDir and symlinked via --followLinks
    </pre> </dd> 
<dt><b>--highLatency</b></dt> 
<dd> <pre>    use this for a very high latency line (eg. vpn over
    the internet) for better parallelization
    </pre> </dd> 
<dt><b>--ignorePerms</b></dt> 
<dd> <pre>    If this option is selected, files will not necessarily have
    the same permissions and owner as the originals. This
    speeds up backups on network drives a lot. Recovery with
    storeBackupRecover.pl will restore them correctly.
    </pre> </dd> 
<dt><b>--lateLinks</b></dt> 
<dd> <pre>    do *not* write hard links to existing files in the backup
    during the backup
    you have to call the program storeBackupWriteLateLink.pl
    later on your server if you set this flag to 'yes'
    you have to run storeBackupUpdateBackup.pl later - see
    description for that program
    </pre> </dd> 
<dt><b>--lateCompress</b></dt> 
<dd> <pre>    only in combination with --lateLinks
    compression from files &gt;= minCompressSize will be done
    later, the file is (temporarily) copied into the backup
    </pre> </dd> 
<dt><b>--autorepair</b>, <b>-a</b></dt> 
<dd> <pre>    repair simple inconsistencies (from lateLinks) automatically
    without requesting the action
    </pre> </dd> 
<dt><b>--checkBlocksSuffix</b></dt> 
<dd> <pre>    Files with suffix for which storeBackup will make an md5
    check on blocks of that file. Executed after
    --checkBlocksRule(n)
    This option can be repeated multiple times
    </pre> </dd> 
<dt><b>--checkBlocksMinSize</b></dt> 
<dd> <pre>    Only check files specified in --checkBlocksSuffix if there
    file size is at least this value, default is 100M
    </pre> </dd> 
<dt><b>--checkBlocksBS</b></dt> 
<dd> <pre>    Block size for files specified with --checkBlocksSuffix
    Default is $checkBlocksBSdefault (1 megabyte)
    </pre> </dd> 
<dt><b>--checkBlocksCompr</b></dt> 
<dd> <pre>    if set, the blocks generated due to checkBlocksSuffix
    are compressed, default is 'no'
    if set to 'check', tries to estimate if compression helps
    </pre> </dd> 
<dt><b>--checkBlocksParallel</b></dt> 
<dd> <pre>    Read files specified here in parallel to &quot;normal&quot; ones.
    This only makes sense if they are on a different disk.
    Default value is 'no'
    </pre> </dd> 
<dt><b>--queueBlock</b></dt> 
<dd> <pre>    length of queue to store files before block checking,
    default = $queueBlock
    </pre> </dd> 
<dt><b>--checkBlocksRule0</b></dt> 
<dd> <pre>    Files for which storeBackup will make an md5 check
    depending on blocks of that file.
    </pre> </dd> 
<dt><b>--checkBlocksBS0</b></dt> 
<dd> <pre>    Block size for option checkBlocksRule
    Default is $checkBlocksBSdefault (1 megabyte)
    </pre> </dd> 
<dt><b>--checkBlocksCompr0</b></dt> 
<dd> <pre>    if set, the blocks generated due to this rule are
    compressed
    </pre> </dd> 
<dt><b>--checkBlocksRead0</b></dt> 
<dd> <pre>    Filter for reading the file to treat as a blocked file
    eg. 'gzip -d' if the file is compressed. Default is no
    read filter.
    This parameter is parsed like the line in the
    configuration file and normally has to be quoted,
    eg. 'gzip -9'
    </pre> </dd> 
<dt><b>--checkBlocksParallel0</b></dt> 
<dd> <pre>    Read files specified here in parallel to &quot;normal&quot; ones.
    This only makes sense if they are on a different disk.
    Default value is 'no'
    </pre> </dd> 
<dt><b>--checkBlocksRule1</b></dt> 
 
<dt><b>--checkBlocksBS1</b></dt> 
 
<dt><b>--checkBlocksCompr1</b></dt> 
 
<dt><b>--checkBlocksRead1</b></dt> 
 
<dt><b>--checkBlocksParallel1</b></dt> 
 
<dt><b>--checkBlocksRule2</b></dt> 
 
<dt><b>--checkBlocksBS2</b></dt> 
 
<dt><b>--checkBlocksCompr2</b></dt> 
 
<dt><b>--checkBlocksRead2</b></dt> 
 
<dt><b>--checkBlocksParallel2</b></dt> 
 
<dt><b>--checkBlocksRule3</b></dt> 
 
<dt><b>--checkBlocksBS3</b></dt> 
 
<dt><b>--checkBlocksCompr3</b></dt> 
 
<dt><b>--checkBlocksRead3</b></dt> 
 
<dt><b>--checkBlocksParallel3</b></dt> 
 
<dt><b>--checkBlocksRule4</b></dt> 
 
<dt><b>--checkBlocksBS4</b></dt> 
 
<dt><b>--checkBlocksCompr4</b></dt> 
 
<dt><b>--checkBlocksRead4</b></dt> 
 
<dt><b>--checkBlocksParallel4</b></dt> 
 
<dt><b>--checkDevices0</b></dt> 
<dd> <pre>    List of devices for md5 ckeck depending on blocks of these
    devices (eg. /dev/sdb or /dev/sdb1)
    </pre> </dd> 
<dt><b>--checkDevicesDir0</b></dt> 
<dd> <pre>    Directory where to store the backup of the device
    </pre> </dd> 
<dt><b>--checkDevicesBS0</b></dt> 
<dd> <pre>    Block size of option checkDevices0,
    default is 1M (1 megabyte)
    </pre> </dd> 
<dt><b>--checkDevicesCompr0</b></dt> 
<dd> <pre>    Compress blocks resulting from option checkDevices0
    possible values are 'check', 'yes' or 'no', default is 'no'
    </pre> </dd> 
<dt><b>--checkDevicesParallel0</b></dt> 
<dd> <pre>    Read devices specified in parallel to the rest of the
    backup. This only makes sense if they are on a different
    disk. Default value is 'no'
    </pre> </dd> 
<dt><b>--checkDevices1</b></dt> 
 
<dt><b>--checkDevicesDir1</b></dt> 
 
<dt><b>--checkDevicesBS1</b></dt> 
 
<dt><b>--checkDevicesCompr1</b></dt> 
 
<dt><b>--checkDevicesParallel1</b></dt> 
 
<dt><b>--checkDevices2</b></dt> 
 
<dt><b>--checkDevicesDir2</b></dt> 
 
<dt><b>--checkDevicesBS2</b></dt> 
 
<dt><b>--checkDevicesCompr2</b></dt> 
 
<dt><b>--checkDevicesParallel2</b></dt> 
 
<dt><b>--checkDevices3</b></dt> 
 
<dt><b>--checkDevicesDir3</b></dt> 
 
<dt><b>--checkDevicesBS3</b></dt> 
 
<dt><b>--checkDevicesCompr3</b></dt> 
 
<dt><b>--checkDevicesParallel3</b></dt> 
 
<dt><b>--checkDevices4</b></dt> 
 
<dt><b>--checkDevicesDir4</b></dt> 
 
<dt><b>--checkDevicesBS4</b></dt> 
 
<dt><b>--checkDevicesCompr4</b></dt> 
 
<dt><b>--checkDevicesParallel4</b></dt> 
 
<dt><b>--saveRAM</b></dt> 
<dd> <pre>    write temporary dbm files in --tmpdir
    use this if you do not have enough RAM
    </pre> </dd> 
<dt><b>--compress</b>, <b>-c</b></dt> 
<dd> <pre>    compress command (with options), default is &lt;bzip2&gt;
    This parameter is parsed like the line in the
    configuration file and normally has to be quoted,
    eg. 'gzip -9'
    </pre> </dd> 
<dt><b>--uncompress</b>, <b>-u</b></dt> 
<dd> <pre>    uncompress command (with options), default is  &lt;bzip2 -d&gt;
    This parameter is parsed like the line in the
    configuration file and normally has to be quoted, eg.
    'gzip -d'
    </pre> </dd> 
<dt><b>--postfix</b>, <b>-p</b></dt> 
<dd> <pre>    postfix to add after compression, default is &lt;.bz2&gt;
    </pre> </dd> 
<dt><b>--exceptSuffix</b></dt> 
<dd> <pre>    do not compress files with the following
    suffix (uppercase included):
    '\.zip', '\.bz2', '\.gz', '\.tgz', '\.jpg', '\.gif',
    '\.tiff?', '\.mpeg', '\.mpe?g', '\.mpe?[34]', '\.ogg',
    '\.gpg', '\.png', '\.lzma', '\.xz', '\.mov'
    This option can be repeated multiple times
    If you do not want any compression, set this option
    to '.*'
    </pre> </dd> 
<dt><b>--addExceptSuffix</b></dt> 
<dd> <pre>    like --exceptSuffix, but do not replace defaults, add
    </pre> </dd> 
<dt><b>--compressSuffix</b></dt> 
<dd> <pre>    Like --exceptSuffix, but mentioned files will be
    compressed. If you chose this option, then files not
    affected be execptSuffix, addExceptSuffix or this Suffixes
    will be rated by the rule function COMPRESSION_CHECK wether
    to compress or not
    </pre> </dd> 
<dt><b>--minCompressSize</b></dt> 
<dd> <pre>    Files smaller than this size will never be compressed
    but copied
    </pre> </dd> 
<dt><b>--comprRule</b></dt> 
<dd> <pre>    alternative to --exceptSuffix, compressSuffix and minCompressSize:
    definition of a rule which files will be compressed
    </pre> </dd> 
<dt><b>--noCompress</b></dt> 
<dd> <pre>    maximal number of parallel compress operations,
    default = chosen automatically
    </pre> </dd> 
<dt><b>--queueCompress</b></dt> 
<dd> <pre>    length of queue to store files before compression,
    default = 1000
    </pre> </dd> 
<dt><b>--noCopy</b></dt> 
<dd> <pre>    maximal number of parallel copy operations,
    default = 1
    </pre> </dd> 
<dt><b>--queueCopy</b></dt> 
<dd> <pre>    length of queue to store files before copying,
    default = 1000
    </pre> </dd> 
<dt><b>--withUserGroupStat</b></dt> 
<dd> <pre>    write statistics about used space in log file
    </pre> </dd> 
<dt><b>--userGroupStatFile</b></dt> 
<dd> <pre>    write statistics about used space in name file
    will be overridden each time
    </pre> </dd> 
<dt><b>--doNotCompressMD5File</b></dt> 
<dd> <pre>    do not compress .md5CheckSumFile
    </pre> </dd> 
<dt><b>--chmodMD5File</b></dt> 
<dd> <pre>    permissions of .md5CheckSumFile and corresponding
    .storeBackupLinks directory, default is 0600
    </pre> </dd> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd> <pre>    verbose messages
    </pre> </dd> 
<dt><b>--debug</b>, <b>-d</b></dt> 
<dd> <pre>    generate debug messages, levels are 0 (none, default),
    1 (some), 2 (many) messages, especially in
    --exceptRule and --includeRule
    </pre> </dd> 
<dt><b>--resetAtime</b></dt> 
<dd> <pre>    reset access time in the source directory - but this will
    change ctime (time of last modification of file status
    information)
    </pre> </dd> 
<dt><b>--doNotDelete</b></dt> 
<dd> <pre>    check only, do not delete any backup
    </pre> </dd> 
<dt><b>--deleteNotFinishedDirs</b></dt> 
<dd> <pre>    delete old backups which have not been finished
    this will only happen if doNotDelete is set
    </pre> </dd> 
<dt><b>--maxHardLinks</b></dt> 
<dd> <pre>    maximum number of hard links to use
    zero (default) means limit depends on file system used only
    </pre> </dd> 
<dt><b>--keepAll</b></dt> 
<dd> <pre>    keep backups which are not older than the specified amount
    of time. This is like a default value for all days in
    --keepWeekday. Begins deleting at the end of the script
    the time range has to be specified in format 'dhms', e.g.
      10d4h means 10 days and 4 hours
      default = 20d
    </pre> </dd> 
<dt><b>--keepWeekday</b></dt> 
<dd> <pre>    keep backups for the specified days for the specified
    amount of time. Overwrites the default values chosen in
    --keepAll. 'Mon,Wed:40d Sat:60d10m' means:
      keep backups from Mon and Wed 40days + 5mins
      keep backups from Sat 60days + 10mins
      keep backups from the rest of the days like spcified in
      --keepAll (default $keepAll)
    if you also use the 'archive flag' it means to not
    delete the affected directories via --keepMaxNumber:
      a10d4h means 10 days and 4 hours and 'archive flag'
    e.g. 'Mon,Wed:a40d5m Sat:60d10m' means:
      keep backups from Mon and Wed 40days + 5mins + 'archive'
      keep backups from Sat 60days + 10mins
      keep backups from the rest of the days like specified in
      --keepAll (default 30d)
    </pre> </dd> 
<dt><b>--keepFirstOfYear</b></dt> 
<dd> <pre>    do not delete the first backup of a year
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepLastOfYear</b></dt> 
<dd> <pre>    do not delete the last backup of a year
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepFirstOfMonth</b></dt> 
<dd> <pre>    do not delete the first backup of a month
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepLastOfMonth</b></dt> 
<dd> <pre>    do not delete the last backup of a month
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--firstDayOfWeek</b></dt> 
<dd> <pre>    default: 'Sun'. This value is used for calculating
    --keepFirstOfWeek and --keepLastOfWeek
    </pre> </dd> 
<dt><b>--keepFirstOfWeek</b></dt> 
<dd> <pre>    do not delete the first backup of a week
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepLastOfWeek</b></dt> 
<dd> <pre>    do not delete the last backup of a week
    format is timePeriod with possible 'archive flag'
    </pre> </dd> 
<dt><b>--keepDuplicate</b></dt> 
<dd> <pre>    keep multiple backups of one day up to timePeriod
    format is timePeriod, 'archive flag' is not possible
    default = 7d
    </pre> </dd> 
<dt><b>--keepMinNumber</b></dt> 
<dd> <pre>    Keep that miminum of backups. Multiple backups of one
    day are counted as one backup. Default is 10.
    </pre> </dd> 
<dt><b>--keepMaxNumber</b></dt> 
<dd> <pre>    Try to keep only that maximum of backups. If you have more
    backups, the following sequence of deleting will happen:
    - delete all duplicates of a day, beginning with the old
      once, except the last of every day
    - if this is not enough, delete the rest of the backups
      beginning with the oldest, but *never* a backup with
      the 'archive flag' or the last backup
    </pre> </dd> 
<dt><b>--keepRelative</b>, <b>-R</b></dt> 
<dd> <pre>    Alternative deletion scheme. If you use this option, all
    other keep options are ignored. Preserves backups depending
    on their *relative* age. Example:
    -R '1d 7d 61d 92d'
    will (try to) ensure that there is always
    - One backup between 1 day and 7 days old
    - One backup between 5 days and ~2 months old
    - One backup between ~2 months and ~3 months old
    If there is no backup for a specified timespan
    (e.g. because the last backup was done more than 2 weeks
    ago) the next older backup will be used for this timespan.
    </pre> </dd> 
<dt><b>--progressReport</b>, <b>-P</b></dt> 
<dd> <pre>    print progress report after each 'number' files
    additional you may add a time frame after which a message is
    printed
    if you want to print a report each 1000 files and after
    one minute and 10 seconds, use: -P 1000,1m10s
    </pre> </dd> 
<dt><b>--printDepth</b>, <b>-D</b></dt> 
<dd> <pre>    print depth of actual read directory during backup
    </pre> </dd> 
<dt><b>--ignoreReadError</b></dt> 
<dd> <pre>    ignore read errors in source directory; not readable
    directories do not cause storeBackup.pl to stop processing
    </pre> </dd> 
<dt><b>--suppressWarning</b></dt> 
<dd> <pre>    suppress (unwanted) warnings in the log files;
    to suppress warnings, the following keys can be used:
      excDir (suppresses the warning that excluded directories
             do not exist)
      fileChange (suppresses the warning that a file has changed
                 during the backup)
      crSeries (suppresses the warning that storeBackup had to
               create the 'default' series)
      hashCollision (suppresses the warning if a possible
                    hash collision is detected)
     fileNameWithLineFeed (suppresses the warning if a filename
                          contains a line feed)
     use_DB_File (suppresses the warning that you should install
                  perl module DB_File for better perforamnce)
     use_MLDBM (suppresses the warning that you should install
                perl module MLDBM if you want to use rule functions
                MARK_DIR or MARK_DIR_REC together with option saveRAM)
     use_IOCompressBzip2 (suppresses the warning that you should
                          instal perl module IO::Compress::Bzip2
                          for better performance)
     noBackupForPeriod (suppresses warning that there are
                        no backups for certain periods when using
                        option keepRelative)
    This option can be repeated multiple times on the command line.
    </pre> </dd> 
<dt><b>--suppressInfo</b></dt> 
<dd> <pre>    suppress (unwanted) infos in the log files;
    to suppress infos, the following keys can be used:
      readCheckSums (suppress the information that checksums
                    of blocked files are read)
    This option can be repeated multiple times on the command line.
    </pre> </dd> 
<dt><b>--linkToRecent</b></dt> 
<dd> <pre>    after a successful backup, set a symbolic link to
    that backup and delete existing older links with the
    same name
    </pre> </dd> 
<dt><b>--logFile</b>, <b>-l</b></dt> 
<dd> <pre>    log file (default is STDOUT)
    </pre> </dd> 
<dt><b>--plusLogStdout</b></dt> 
<dd> <pre>    if you specify a log file with --logFile you can
    additionally print the output to STDOUT with this flag
    </pre> </dd> 
<dt><b>--suppressTime</b></dt> 
<dd> <pre>    suppress output of time in logfile
    </pre> </dd> 
<dt><b>--maxFilelen</b>, <b>-m</b></dt> 
<dd> <pre>    maximal length of log file, default = 1e6
    </pre> </dd> 
<dt><b>--noOfOldFiles</b>, <b>-n</b></dt> 
<dd> <pre>    number of old log files, default = 5
    </pre> </dd> 
<dt><b>--saveLogs</b></dt> 
<dd> <pre>    save log files with date and time instead of deleting the
    old (with [-noOfOldFiles])
    </pre> </dd> 
<dt><b>--compressWith</b></dt> 
<dd> <pre>    compress saved log files (e.g. with 'gzip -9')
    default is 'bzip2'
    This parameter is parsed like a line in the configuration
    file and normally has to be quoted.
    </pre> </dd> 
<dt><b>--logInBackupDir</b></dt> 
<dd> <pre>    write log file (also) in the backup directory
    Be aware that this log does not contain all error
    messages of the one specified with --logFile!
    </pre> </dd> 
<dt><b>--compressLogInBackupDir</b></dt> 
<dd> <pre>    compress the log file in the backup directory
    </pre> </dd> 
<dt><b>--logInBackupDirFileName</b></dt> 
<dd> <pre>    filename to use for writing the above log file,
    default is .storeBackup.log
    </pre> </dd> 
<dt><b>otherBackupSeries</b></dt> 
<dd> <pre>    List of other backup series to consider for
    hard linking. Relative path from backupDir!
    Format (examples):
    backupSeries/2002.08.29_08.25.28 -&gt; consider this backup
    or
    0:backupSeries -&gt;last (youngest) in &lt;backupDir&gt;/backupSeries
    1:backupSeries -&gt;one before last in &lt;backupDir&gt;/backupSeries
    n:backupSeries -&gt;
      n'th before last in &lt;backupDir&gt;/backupSeries
    3-5:backupSeries -&gt;
      3rd, 4th and 5th in &lt;backupDir&gt;/backupSeries
    all:backupSeries -&gt; all in &lt;backupDir&gt;/backupSeries
    You can also use wildcards in series names. See documentation,
    section 'Using Wildcards for Replication' for details.
    Default is to link to the last backup in every series
    </pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2000-2022 by Heinz-Josef Claes (see README). Published under the GNU General Public License, either version 3 of the License, or (at your option) any later version.</p>
