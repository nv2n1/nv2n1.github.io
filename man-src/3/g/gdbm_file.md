---
title: "GDBM_File(3)"
name: "gdbm_file"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gdbm_file/"
description: "GDBM_File – Perl5 access to the gdbm library."
---

<p>GDBM_File – Perl5 access to the gdbm library.</p> <h2>SYNOPSIS</h2>
<pre><code>    use GDBM_File;
    [$db =] tie %hash, 'GDBM_File', $filename, GDBM_WRCREAT, 0640
                or die "$GDBM_File::gdbm_errno";
    # Use the %hash...
    $e = $db-&gt;errno;
    $e = $db-&gt;syserrno;
    $str = $db-&gt;strerror;
    $bool = $db-&gt;needs_recovery;
    $db-&gt;clear_error;
    $db-&gt;reorganize;
    $db-&gt;sync;
    $n = $db-&gt;count;
    $n = $db-&gt;flags;
    $str = $db-&gt;dbname;
    $db-&gt;cache_size;
    $db-&gt;cache_size($newsize);
    $n = $db-&gt;block_size;
    $bool = $db-&gt;sync_mode;
    $db-&gt;sync_mode($bool);
    $bool = $db-&gt;centfree;
    $db-&gt;centfree($bool);
    $bool = $db-&gt;coalesce;
    $db-&gt;coalesce($bool);
    $bool = $db-&gt;mmap;
    $size = $db-&gt;mmapsize;
    $db-&gt;mmapsize($newsize);
    $db-&gt;recover(%args);
    untie %hash ;</code></pre><h2>DESCRIPTION</h2>
<p><b>GDBM_File</b> is a module which allows Perl programs to make use of the facilities provided by the GNU gdbm library. If you intend to use this module you should really have a copy of the <b>GDBM manual</b> at hand. The manual is avaialble online at &lt;https://www.gnu.org.ua/software/gdbm/manual&gt;.</p>
<p>Most of the <b>gdbm</b> functions are available through the <b>GDBM_File</b> interface.</p>
<p>Unlike Perl's built-in hashes, it is not safe to &quot;delete&quot; the current item from a GDBM_File tied hash while iterating over it with &quot;each&quot;. This is a limitation of the gdbm library.</p> <h3>Tie</h3>
<p>Use the Perl built-in <b>tie</b> to associate a <b>GDBM</b> database with a Perl hash:</p>

<pre>   tie %hash, 'GDBM_File', $filename, $flags, $mode;
</pre>
<p>Here, <i>$filename</i><i></i> is the name of the database file to open or create. <i></i><i>$flags</i><i></i> is a bitwise OR of <i>access mode</i> and optional <i>modifiers</i>. Access mode is one of:</p>
<dl> 
<dt><b>GDBM_READER</b></dt> 
<dd>Open existing database file in read-only mode.</dd> 
<dt><b>GDBM_WRITER</b></dt> 
<dd>Open existing database file in read-write mode.</dd> 
<dt><b>GDBM_WRCREAT</b></dt> 
<dd>If the database file exists, open it in read-write mode. If it doesn't, create it first and open read-write.</dd> 
<dt><b>GDBM_NEWDB</b></dt> 
<dd>Create new database and open it read-write. If the database already exists, truncate it first.</dd>
</dl>
<p>A number of modifiers can be OR'd to the access mode. Most of them are rarely needed (see &lt;https://www.gnu.org.ua/software/gdbm/manual/Open.html&gt; for a complete list), but one is worth mentioning. The <b>GDBM_NUMSYNC</b> modifier, when used with <b>GDBM_NEWDB</b>, instructs <b>GDBM</b> to create the database in <i>extended</i> (so called <i>numsync</i>) format. This format is best suited for crash-tolerant implementations. See <b>CRASH TOLERANCE</b> below for more information.</p>
<p>The <i>$mode</i><i></i> parameter is the file mode for creating new database file. Use an octal constant or a combination of &quot;S_I*&quot; constants from the <b>Fcntl</b> module. This parameter is used if <i></i><i>$flags</i><i></i> is <b>GDBM_NEWDB</b> or <b>GDBM_WRCREAT</b>.</p>
<p>On success, <b>tie</b> returns an object of class <b>GDBM_File</b>. On failure, it returns <b>undef</b>. It is recommended to always check the return value, to make sure your hash is successfully associated with the database file. See <b>ERROR HANDLING</b> below for examples.</p> <h2>STATIC METHODS</h2> <h3>GDBM_version</h3>
<pre>    $str = GDBM_File-&gt;GDBM_version;
    @ar = GDBM_File-&gt;GDBM_version;
</pre>
<p>Returns the version number of the underlying <b>libgdbm</b> library. In scalar context, returns the library version formatted as string:</p>

<pre>    MINOR.MAJOR[.PATCH][ (GUESS)]
</pre>
<p>where <i>MINOR</i>, <i>MAJOR</i>, and <i>PATCH</i> are version numbers, and <i>GUESS</i> is a guess level (see below).</p>
<p>In list context, returns a list:</p>

<pre>    ( MINOR, MAJOR, PATCH [, GUESS] )
</pre>
<p>The <i>GUESS</i> component is present only if <b>libgdbm</b> version is 1.8.3 or earlier. This is because earlier releases of <b>libgdbm</b> did not include information about their version and the <b>GDBM_File</b> module has to implement certain guesswork in order to determine it. <i>GUESS</i> is a textual description in string context, and a positive number indicating how rough the guess is in list context. Possible values are:</p>
<dl> 
<dt>1 - exact guess</dt> 
<dd>The major and minor version numbers are guaranteed to be correct. The actual patchlevel is most probably guessed right, but can be 1-2 less than indicated.</dd> 
<dt>2 - approximate</dt> 
<dd>The major and minor number are guaranteed to be correct. The patchlevel is set to the upper bound.</dd> 
<dt>3 - rough guess</dt> 
<dd>The version is guaranteed to be not newer than <b><i>MAJOR</i></b><b>.</b><b><i>MINOR</i></b><b></b>.</dd>
</dl> <h2>ERROR HANDLING</h2> <h3>$GDBM_File::gdbm_errno</h3>
<p>When referenced in numeric context, retrieves the current value of the <b>gdbm_errno</b> variable, i.e. a numeric code describing the state of the most recent operation on any <b>gdbm</b> database. Each numeric code has a symbolic name associated with it. For a comprehensive list of these, see &lt;https://www.gnu.org.ua/software/gdbm/manual/Error-codes.html&gt;. Notice, that this list includes all error codes defined for the most recent version of <b>gdbm</b>. Depending on the actual version of the library <b>GDBM_File</b> is built with, some of these may be missing.</p>
<p>In string context, <b>$gdbm_errno</b><b></b> returns a human-readable description of the error. If necessary, this description includes the value of <b>$!</b>. This makes it possible to use it in diagnostic messages. For example, the usual tying sequence is</p>

<pre>    tie %hash, 'GDBM_File', $filename, GDBM_WRCREAT, 0640
         or die &quot;$GDBM_File::gdbm_errno&quot;;
</pre>
<p>The following, more complex, example illustrates how you can fall back to read-only mode if the database file permissions forbid read-write access:</p>

<pre>    use Errno qw(EACCES);
    unless (tie(%hash, 'GDBM_File', $filename, GDBM_WRCREAT, 0640)) {
        if ($GDBM_File::gdbm_errno == GDBM_FILE_OPEN_ERROR
            &amp;&amp; $!{EACCES}) {
            if (tie(%hash, 'GDBM_File', $filename, GDBM_READER, 0640)) {
                die &quot;$GDBM_File::gdbm_errno&quot;;
            }
        } else {
            die &quot;$GDBM_File::gdbm_errno&quot;;
        }
    }
</pre> <h3>gdbm_check_syserr</h3>
<pre>    if (gdbm_check_syserr(gdbm_errno)) ...
</pre>
<p>Returns true if the system error number (<b>$!</b>) gives more information on the cause of the error.</p> <h2>DATABASE METHODS</h2> <h3>close</h3>
<pre>    $db-&gt;close;
</pre>
<p>Closes the database. Normally you would just do <b>untie</b>. However, you will need to use this function if you have explicitly assigned the result of <b>tie</b> to a variable, and wish to release the database to another users. Consider the following code:</p>

<pre>    $db = tie %hash, 'GDBM_File', $filename, GDBM_WRCREAT, 0640;
    # Do something with %hash or $db...
    untie %hash;
    $db-&gt;close;
</pre>
<p>In this example, doing <b>untie</b> alone is not enough, since the database would remain referenced by <b>$db</b><b></b>, and, as a consequence, the database file would remain locked. Calling <b></b><b>$db</b><b>-&gt;close</b> ensures the database file is closed and unlocked.</p> <h3>errno</h3>
<pre>    $db-&gt;errno
</pre>
<p>Returns the last error status associated with this database. In string context, returns a human-readable description of the error. See also <b>$GDBM_File::gdbm_errno</b><b></b> variable above.</p> <h3>syserrno</h3>
<pre>    $db-&gt;syserrno
</pre>
<p>Returns the last system error status (C &quot;errno&quot; variable), associated with this database,</p> <h3>strerror</h3>
<pre>    $db-&gt;strerror
</pre>
<p>Returns textual description of the last error that occurred in this database.</p> <h3>clear_error</h3>
<pre>    $db-&gt;clear_error
</pre>
<p>Clear error status.</p> <h3>needs_recovery</h3>
<pre>    $db-&gt;needs_recovery
</pre>
<p>Returns true if the database needs recovery.</p> <h3>reorganize</h3>
<pre>    $db-&gt;reorganize;
</pre>
<p>Reorganizes the database.</p> <h3>sync</h3>
<pre>    $db-&gt;sync;
</pre>
<p>Synchronizes recent changes to the database with its disk copy.</p> <h3>count</h3>
<pre>    $n = $db-&gt;count;
</pre>
<p>Returns number of keys in the database.</p> <h3>flags</h3>
<pre>    $db-&gt;flags;
</pre>
<p>Returns flags passed as 4th argument to <b>tie</b>.</p> <h3>dbname</h3>
<pre>    $db-&gt;dbname;
</pre>
<p>Returns the database name (i.e. 3rd argument to <b>tie</b>.</p> <h3>cache_size</h3>
<pre>    $db-&gt;cache_size;
    $db-&gt;cache_size($newsize);
</pre>
<p>Returns the size of the internal <b>GDBM</b> cache for that database.</p>
<p>Called with argument, sets the size to <i>$newsize</i><i></i>.</p> <h3>block_size</h3>
<pre>    $db-&gt;block_size;
</pre>
<p>Returns the block size of the database.</p> <h3>sync_mode</h3>
<pre>    $db-&gt;sync_mode;
    $db-&gt;sync_mode($bool);
</pre>
<p>Returns the status of the automatic synchronization mode. Called with argument, enables or disables the sync mode, depending on whether $bool is <b>true</b> or <b>false</b>.</p>
<p>When synchronization mode is on (<b>true</b>), any changes to the database are immediately written to the disk. This ensures database consistency in case of any unforeseen errors (e.g. power failures), at the expense of considerable slowdown of operation.</p>
<p>Synchronization mode is off by default.</p> <h3>centfree</h3>
<pre>    $db-&gt;centfree;
    $db-&gt;centfree($bool);
</pre>
<p>Returns status of the central free block pool (<b>0</b> - disabled, <b>1</b> - enabled).</p>
<p>With argument, changes its status.</p>
<p>By default, central free block pool is disabled.</p> <h3>coalesce</h3>
<pre>    $db-&gt;coalesce;
    $db-&gt;coalesce($bool);
</pre> <h3>mmap</h3>
<pre>    $db-&gt;mmap;
</pre>
<p>Returns true if memory mapping is enabled.</p>
<p>This method will <b>croak</b> if the <b>libgdbm</b> library is complied without memory mapping support.</p> <h3>mmapsize</h3>
<pre>    $db-&gt;mmapsize;
    $db-&gt;mmapsize($newsize);
</pre>
<p>If memory mapping is enabled, returns the size of memory mapping. With argument, sets the size to <b>$newsize</b><b></b>.</p>
<p>This method will <b>croak</b> if the <b>libgdbm</b> library is complied without memory mapping support.</p> <h3>recover</h3>
<pre>    $db-&gt;recover(%args);
</pre>
<p>Recovers data from a failed database. <b>%args</b><b></b> is optional and can contain following keys:</p>
<dl> 
<dt>err =&gt; sub { ... }</dt> 
<dd>Reference to code for detailed error reporting. Upon encountering an error, <b>recover</b> will call this sub with a single argument - a description of the error.</dd> 
<dt>backup =&gt; \$str</dt> 
<dd>Creates a backup copy of the database before recovery and returns its filename in <b>$str</b><b></b>.</dd> 
<dt>max_failed_keys =&gt; $n</dt> 
<dd>Maximum allowed number of failed keys. If the actual number becomes equal to <i>$n</i><i></i>, <b>recover</b> aborts and returns error.</dd> 
<dt>max_failed_buckets =&gt; $n</dt> 
<dd>Maximum allowed number of failed buckets. If the actual number becomes equal to <i>$n</i><i></i>, <b>recover</b> aborts and returns error.</dd> 
<dt>max_failures =&gt; $n</dt> 
<dd>Maximum allowed number of failures during recovery.</dd> 
<dt>stat =&gt; \%hash</dt> 
<dd>Return recovery statistics in <i>%hash</i><i></i>. Upon return, the following keys will be present:</dd>
</dl> <dl> 
<dt>recovered_keys</dt> 
<dd>Number of successfully recovered keys.</dd> 
<dt>recovered_buckets</dt> 
<dd>Number of successfully recovered buckets.</dd> 
<dt>failed_keys</dt> 
<dd>Number of keys that failed to be retrieved.</dd> 
<dt>failed_buckets</dt> 
<dd>Number of buckets that failed to be retrieved.</dd>
</dl>  <h3>convert</h3>
<pre>    $db-&gt;convert($format);
</pre>
<p>Changes the format of the database file referred to by <b>$db</b><b></b>.</p>
<p>Starting from version 1.20, <b>gdbm</b> supports two database file formats: <i>standard</i> and <i>extended</i>. The former is the traditional database format, used by previous <b>gdbm</b> versions. The <i>extended</i> format contains additional data and is recommended for use in crash tolerant applications.</p>
<p>&lt;https://www.gnu.org.ua/software/gdbm/manual/Numsync.html&gt;, for the discussion of both formats.</p>
<p>The <b>$format</b><b></b> argument sets the new desired database format. It is <b>GDBM_NUMSYNC</b> to convert the database from standard to extended format, and <b>0</b> to convert it from extended to standard format.</p>
<p>If the database is already in the requested format, the function returns success without doing anything.</p> <h3>dump</h3>
<pre>    $db-&gt;dump($filename, %options)
</pre>
<p>Creates a dump of the database file in <i>$filename</i><i></i>. Such file can be used as a backup copy or sent over a wire to recreate the database on another machine. To create a database from the dump file, use the <b>load</b> method.</p>
<p><b>GDBM</b> supports two dump formats: old <i>binary</i> and new <i>ascii</i>. The binary format is not portable across architectures and is deprecated. It is supported for backward compatibility. The ascii format is portable and stores additional meta-data about the file. It was introduced with the <b>gdbm</b> version 1.11 and is the preferred dump format. The <b>dump</b> method creates ascii dumps by default.</p>
<p>If the named file already exists, the function will refuse to overwrite and will croak an error. If it doesn't exist, it will be created with the mode <b>0666</b> modified by the current <b>umask</b>.</p>
<p>These defaults can be altered using the following <i>%options</i><i></i>:</p>
<dl> 
<dt><b>binary</b> =&gt; 1</dt> 
<dd>Create dump in <i>binary</i> format.</dd> 
<dt><b>mode</b> =&gt; <i>MODE</i></dt> 
<dd>Set file mode to <i>MODE</i>.</dd> 
<dt><b>overwrite</b> =&gt; 1</dt> 
<dd>Silently overwrite existing files.</dd>
</dl> <h3>load</h3>
<pre>    $db-&gt;load($filename, %options)
</pre>
<p>Load the data from the dump file <i>$filename</i><i></i> into the database <i></i><i>$db</i><i></i>. The file must have been previously created using the <b>dump</b> method. File format is recognized automatically. By default, the function will croak if the dump contains a key that already exists in the database. It will silently ignore the failure to restore database mode and/or ownership. These defaults can be altered using the following <i></i><i>%options</i><i></i>:</p>
<dl> 
<dt><b>replace</b> =&gt; 1</dt> 
<dd>Replace existing keys.</dd> 
<dt><b>restore_mode</b> =&gt; 0 | 1</dt> 
<dd>If <i>0</i>, don't try to restore the mode of the database file to that stored in the dump.</dd> 
<dt><b>restore_owner</b> =&gt; 0 | 1</dt> 
<dd>If <i>0</i>, don't try to restore the owner of the database file to that stored in the dump.</dd> 
<dt><b>strict_errors</b> =&gt; 1</dt> 
<dd>Croak if failed to restore ownership and/or mode.</dd>
</dl>
<p>The usual sequence to recreate a database from the dump file is:</p>

<pre>    my %hash;
    my $db = tie %hash, 'GDBM_File', 'a.db', GDBM_NEWDB, 0640;
    $db-&gt;load('a.dump');
</pre> <h2>CRASH TOLERANCE</h2>
<p>Crash tolerance is a new feature that, given appropriate support from the OS and the filesystem, guarantees that a logically consistent recent state of the database can be recovered following a crash, such as power outage, OS kernel panic, or the like.</p>
<p>Crash tolerance support appeared in <b>gdbm</b> version 1.21. The theory behind it is explained in &quot;Crashproofing the Original NoSQL Key-Value Store&quot;, by Terence Kelly (&lt;https://queue.acm.org/detail.cfm?id=3487353&gt;). A detailed discussion of the <b>gdbm</b> implementation is available in the <b>GDBM Manual</b> (&lt;https://www.gnu.org.ua/software/gdbm/manual/Crash-Tolerance.html&gt;). The information below describes the Perl interface.</p>
<p>For maximum robustness, we recommend to use <i>extended database format</i> for crash tolerant databases. To create a database in extended format, use the <b>GDBM_NEWDB|GDBM_NUMSYNC</b> when opening the database, e.g.:</p>

<pre>    $db = tie %hash, 'GDBM_File', $filename,
              GDBM_NEWDB|GDBM_NUMSYNC, 0640;
</pre>
<p>To convert existing database to the extended format, use the <b>convert</b> method, described above, e.g.:</p>

<pre>    $db-&gt;convert(GDBM_NUMSYNC);
</pre> <h3>crash_tolerance_status</h3>
<pre>    GDBM_File-&gt;crash_tolerance_status;
</pre>
<p>This static method returns the status of crash tolerance support. A non-zero value means crash tolerance is compiled in and supported by the operating system.</p> <h3>failure_atomic</h3>
<pre>    $db-&gt;failure_atomic($even, $odd)
</pre>
<p>Enables crash tolerance for the database <b>$db</b><b></b>, Arguments are the pathnames of two files that will be created and filled with <i>snapshots</i> of the database file. The two files must not exist when this method is called and must reside on the same filesystem as the database file. This filesystem must be support the <i>reflink</i> operation (https://www.gnu.org.ua/software/gdbm/manual/Filesystems-supporting-crash-tolerance.html&gt;.</p>
<p>After a successful call to <b>failure_atomic</b>, every call to <b>$db</b><b>-</b>sync&gt; method will make an efficient reflink snapshot of the database file in one of these files; consecutive calls to <b>sync</b> alternate between the two, hence the names.</p>
<p>The most recent of these files can be used to recover the database after a crash. To select the right snapshot, use the <b>latest_snapshot</b> static method.</p> <h3>latest_snapshot</h3>
<pre>    $file = GDBM_File-&gt;latest_snapshot($even, $odd);
    ($file, $error) = GDBM_File-&gt;latest_snapshot($even, $odd);
</pre>
<p>Given the two snapshot names (the ones used previously in a call to <b>failure_atomic</b>), this method selects the one suitable for database recovery, i.e. the file which contains the most recent database snapshot.</p>
<p>In scalar context, it returns the selected file name or <b>undef</b> in case of failure.</p>
<p>In array context, the returns a list of two elements: the file name and status code. On success, the file name is defined and the code is <b>GDBM_SNAPSHOT_OK</b>. On error, the file name is <b>undef</b>, and the status is one of the following:</p>
<dl> 
<dt>GDBM_SNAPSHOT_BAD</dt> 
<dd>Neither snapshot file is applicable. This means that the crash has occurred before a call to <b>failure_atomic</b> completed. In this case, it is best to fall back on a safe backup copy of the data file.</dd> 
<dt>GDBM_SNAPSHOT_ERR</dt> 
<dd>A system error occurred. Examine <b>$!</b> for details. See &lt;https://www.gnu.org.ua/software/gdbm/manual/Crash-recovery.html&gt; for a comprehensive list of error codes and their meaning.</dd> 
<dt>GDBM_SNAPSHOT_SAME</dt> 
<dd>The file modes and modification dates of both snapshot files are exactly the same. This can happen only for databases in standard format.</dd> 
<dt>GDBM_SNAPSHOT_SUSPICIOUS</dt> 
<dd>The <i>numsync</i> counters of the two snapshots differ by more than one. The most probable reason is programmer's error: the two parameters refer to snapshots belonging to different database files.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>gdbm is available from any GNU archive. The master site is &quot;ftp.gnu.org&quot;, but you are strongly urged to use one of the many mirrors. You can obtain a list of mirror sites from &lt;http://www.gnu.org/order/ftp.html&gt;.</p> <h2>SECURITY AND PORTABILITY</h2>
<p>GDBM files are not portable across platforms. If you wish to transfer a GDBM file over the wire, dump it to a portable format first.</p>
<p><b>Do not accept GDBM files from untrusted sources.</b></p>
<p>Robustness of GDBM against corrupted databases depends highly on its version. Versions prior to 1.15 did not implement any validity checking, so that a corrupted or maliciously crafted database file could cause perl to crash or even expose a security vulnerability. Versions between 1.15 and 1.20 were progressively strengthened against invalid inputs. Finally, version 1.21 had undergone extensive fuzzy checking which proved its ability to withstand any kinds of inputs without crashing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), <b>DB_File</b>(3), perldbmfilter, <b><a href="/docs/linux/man/3-gdbm/">gdbm</a></b>(3), &lt;https://www.gnu.org.ua/software/gdbm/manual.html&gt;.</p>
