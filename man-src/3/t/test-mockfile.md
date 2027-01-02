---
title: "Test::MockFile(3)"
name: "test-mockfile"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockfile/"
description: "Test::MockFile – Allows tests to validate code that can interact with files without touching the file system."
---

<p>Test::MockFile – Allows tests to validate code that can interact with files without touching the file system.</p> <h2>VERSION</h2>
<p>Version 0.039</p> <h2>SYNOPSIS</h2>
<p>Intercepts file system calls for specific files so unit testing can take place without any files being altered on disk.</p><p>This is useful for small tests &lt;https://testing.googleblog.com/2010/12/test-sizes.html&gt; where file interaction is discouraged.</p><p>A strict mode is even provided (and turned on by default) which can throw a die when files are accessed during your tests!</p><pre><code>    # Loaded before Test::MockFile so uses the core perl functions without any hooks.
    use Module::I::Dont::Want::To::Alter;
    # strict mode by default
    use Test::MockFile ();
    # non-strict mode
    use Test::MockFile qw&lt; nostrict &gt;;
    # trace mode - logs unmocked file accesses to STDERR
    use Test::MockFile qw&lt; :trace &gt;;
    # warn mode (like strict, but warns instead of dying)
    use Test::MockFile qw&lt; warnstrict &gt;;
    # Load with one or more plugins
    use Test::MockFile plugin =&gt; 'FileTemp';
    use Test::MockFile plugin =&gt; [ 'FileTemp', ... ];
    # Be sure to assign the output of mocks, they disappear when they go out of scope
    my $foobar = Test::MockFile-&gt;file( "/foo/bar", "contents\ngo\nhere" );
    open my $fh, '&lt;', '/foo/bar' or die;    # Does not actually open the file on disk
    say '/foo/bar exists' if -e $fh;
    close $fh;
    say '/foo/bar is a file' if -f '/foo/bar';
    say '/foo/bar is THIS BIG: ' . -s '/foo/bar';
    my $foobaz = Test::MockFile-&gt;file('/foo/baz');    # File starts out missing
    my $opened = open my $baz_fh, '&lt;', '/foo/baz';    # File reports as missing so fails
    say '/foo/baz does not exist yet' if !-e '/foo/baz';
    open $baz_fh, '&gt;', '/foo/baz' or die;             # open for writing
    print {$baz_fh} "first line\n";
    open $baz_fh, '&gt;&gt;', '/foo/baz' or die;            # open for append.
    print {$baz_fh} "second line";
    close $baz_fh;
    say "Contents of /foo/baz:\n&gt;&gt;" . $foobaz-&gt;contents() . '&lt;&lt;';
    # Unmock your file.
    # (same as the variable going out of scope
    undef $foobaz;
    # The file check will now happen on file system now the file is no longer mocked.
    say '/foo/baz is missing again (no longer mocked)' if !-e '/foo/baz';
    my $quux    = Test::MockFile-&gt;file( '/foo/bar/quux.txt', '' );
    my @matches = &lt;/foo/bar/*.txt&gt;;
    # ( '/foo/bar/quux.txt' )
    say "Contents of /foo/bar directory: " . join "\n", @matches;
    @matches = glob('/foo/bar/*.txt');
    # same as above
    say "Contents of /foo/bar directory (using glob()): " . join "\n", @matches;
    # Create a symlink using the builtin
    my $target_mock = Test::MockFile-&gt;file('/foo/target', "data");
    my $link_mock   = Test::MockFile-&gt;file('/foo/mylink');  # start as non-existent
    symlink('/foo/target', '/foo/mylink');                   # now it's a symlink
    say 'is a symlink!' if -l '/foo/mylink';
    # Create a hard link using the builtin
    my $orig_mock = Test::MockFile-&gt;file('/foo/original', "shared data");
    my $hard_mock = Test::MockFile-&gt;file('/foo/hardlink');
    link('/foo/original', '/foo/hardlink');
    say 'hard link exists!' if -f '/foo/hardlink';</code></pre><h2>IMPORT</h2>
<p>When the module is loaded with no parameters, strict mode is turned on. Any file checks, &quot;open&quot;, &quot;sysopen&quot;, &quot;opendir&quot;, &quot;stat&quot;, &quot;lstat&quot;, &quot;symlink&quot;, or &quot;link&quot; will throw a die.</p>
<p>For example:</p>

<pre>    use Test::MockFile;
    # This will not die.
    my $file    = Test::MockFile-&gt;file(&quot;/bar&quot;, &quot;...&quot;);
    my $symlink = Test::MockFile-&gt;symlink(&quot;/foo&quot;, &quot;/bar&quot;);
    -l '/foo' or print &quot;ok\n&quot;;
    open my $fh, '&gt;', '/foo';
    # All of these will die
    open my $fh, '&gt;', '/unmocked/file'; # Dies
    sysopen my $fh, '/other/file', O_RDONLY;
    opendir my $fh, '/dir';
    -e '/file';
    -l '/file';
</pre>
<p>If we want to load the module without strict mode:</p>

<pre>    use Test::MockFile qw&lt; nostrict &gt;;
</pre>
<p><i>Trace mode</i></p>
<p>Trace mode logs all unmocked file access operations to STDERR. This is useful during development to discover which files your code touches, so you know what to mock.</p>

<pre>    use Test::MockFile qw&lt; :trace &gt;;
</pre>
<p>Each unmocked file operation produces a line like:</p>

<pre>    [trace] open('/etc/hosts') at t/mytest.t line 42
</pre>
<p>Trace mode can be combined with nostrict to log all accesses without dying:</p>

<pre>    use Test::MockFile qw&lt; :trace :nostrict &gt;;
</pre>
<p>Tags may also be used without the colon prefix for backwards compatibility:</p>

<pre>    use Test::MockFile qw&lt; trace nostrict &gt;;
</pre>
<p>If we want to be warned about unmocked file access without dying:</p>

<pre>    use Test::MockFile qw&lt; warnstrict &gt;;
</pre>
<p>This is useful when migrating an existing test suite to strict mode. It allows you to discover all unmocked file accesses at once, rather than fixing them one at a time.</p>
<p>Relative paths are not supported:</p>

<pre>    use Test::MockFile;
    # Checking relative vs absolute paths
    $file = Test::MockFile-&gt;file( '/foo/../bar', '...' ); # not ok - relative path
    $file = Test::MockFile-&gt;file( '/bar',        '...' ); # ok     - absolute path
    $file = Test::MockFile-&gt;file( 'bar', '...' );         # ok     - current dir
</pre> <h3>authorized_strict_mode_for_package( $pkg )</h3>
<p>Add a package namespace to the list of authorize namespaces.</p>

<pre>    authorized_strict_mode_for_package( 'Your::Package' );
</pre> <h3>file_arg_position_for_command</h3>
<p>Args: ($command)</p>
<p>Provides a hint with the position of the argument most likely holding the file name for the current $command call.</p>
<p>This is used internaly to provide better error messages. This can be used when plugging hooks to know what's the filename we currently try to access.</p> <h3>add_strict_rule( $command_rule, $file_rule, $action )</h3>
<p>Args: ($command_rule, $file_rule, $action)</p>
<p>Add a custom rule to validate strictness mode. This is the fundation to add strict rules. You should use it, when none of the other helper to add rules work for you.</p>
<dl> 
<dt>$command_rule a string or regexp or list of any to indicate which command to match</dt> 
 
<dt>$file_rule a string or regexp or undef or list of any to indicate which files your rules apply to.</dt> 
 
<dt>$action a CODE ref or scalar to handle the exception. Returning '1' skip all other rules and indicate an exception.</dt> 

</dl>

<pre>    # Check open() on /this/file
    add_strict_rule( 'open', '/this/file', sub { ... } );
    # always bypass the strict rule
    add_strict_rule( 'open', '/this/file', 1 );
    # all available options
    add_strict_rule( 'open', '/this/file', sub {
        my ($context) = @_;
        return;   # Skip this rule and continue from the next one
        return 0; # Strict violation, stop testing rules and die
        return 1; # Strict passing, stop testing rules
    } );
    # Disallow open(), close() on everything in /tmp/
    add_strict_rule(
        [ qw&lt; open close &gt; ],
        qr{^/tmp}xms,
        0,
    );
    # Disallow open(), close() on everything (ignore filenames)
    # Use add_strict_rule_for_command() instead!
    add_strict_rule(
        [ qw&lt; open close &gt; ],
        undef,
        0,
    );
</pre> <h3><b>clear_strict_rules()</b></h3>
<p>Args: none</p>
<p>Clear all previously defined rules. (Mainly used for testing purpose)</p> <h3>add_strict_rule_for_filename( $file_rule, $action )</h3>
<p>Args: ($file_rule, $action)</p>
<p>Prefer using that helper when trying to add strict rules targeting files.</p>
<p>Apply a rule to one or more files.</p>

<pre>    add_strict_rule_for_filename( '/that/file' =&gt; sub { ... } );
    add_strict_rule_for_filename( [ qw{list of files} ] =&gt; sub { ... } );
    add_strict_rule_for_filename( qr{*\.t$} =&gt; sub { ... } );
    add_strict_rule_for_filename( [ $dir, qr{^${dir}/} ] =&gt; 1 );
</pre> <h3>add_strict_rule_for_command( $command_rule, $action )</h3>
<p>Args: ($command_rule, $action)</p>
<p>Prefer using that helper when trying to add strict rules targeting specici commands.</p>
<p>Apply a rule to one or more files.</p>

<pre>    add_strict_rule_for_command( 'open' =&gt; sub { ... } );
    add_strict_rule_for_command( [ qw{open readdir} ] =&gt; sub { ... } );
    add_strict_rule_for_command( qr{open.*} =&gt; sub { ... } );
    Test::MockFile::add_strict_rule_for_command(
        [qw{ readdir closedir readlink }],
        sub {
            my ($ctx) = @_;
            my $command = $ctx-&gt;{command} // 'unknown';
            warn( &quot;Ignoring strict mode violation for $command&quot; );
            return 1;
        }
    );
</pre> <h3>add_strict_rule_generic( $action )</h3>
<p>Args: ($action)</p>
<p>Prefer using that helper when adding a rule which is global and does not apply to a specific command or file.</p>
<p>Apply a rule to one or more files.</p>

<pre>    add_strict_rule_generic( sub { ... } );
    add_strict_rule_generic( sub  {
        my ($ctx) = @_;
        my $filename = $ctx-&gt;{filename};
        return unless defined $filename;
        return 1 if UNIVERSAL::isa( $filename, 'GLOB' );
        return;
    } );
</pre> <h3>is_strict_mode</h3>
<p>Boolean helper to determine if strict mode is currently enabled.</p> <h3>is_warn_mode</h3>
<p>Boolean helper to determine if warn mode is currently enabled. When warn mode is active, strict mode violations produce warnings instead of fatal errors.</p> <h3>set_user</h3>
<p>Args: ($uid, @gids)</p>
<p>Sets a mock user identity for permission checking. When set, all mocked file operations will check Unix permissions (owner/group/other) against this identity instead of the real process credentials.</p>
<p>The first gid in @gids is the primary group. If no gids are provided, the primary group defaults to 0.</p>

<pre>    Test::MockFile-&gt;set_user(1000, 1000);  # uid=1000, gid=1000
    my $f = Test::MockFile-&gt;file('/foo', 'bar', { mode =&gt; 0600, uid =&gt; 0 });
    open(my $fh, '&lt;', '/foo') or die;  # dies: EACCES (not owner)
    Test::MockFile-&gt;set_user(0, 0);  # root can read anything
    open(my $fh, '&lt;', '/foo') or die;  # succeeds
</pre> <h3>clear_user</h3>
<p>Clears the mock user identity, disabling permission checks. File operations will succeed regardless of mode bits (the default behavior).</p>

<pre>    Test::MockFile-&gt;clear_user();
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>file</h3>
<p>Args: ($file, $contents, $stats)</p>
<p>This will make cause $file to be mocked in all file checks, opens, etc.</p>
<p>&quot;undef&quot; contents means that the file should act like it's not there. You can only set the stats if you provide content.</p>
<p>If you give file content, the directory inside it will be mocked as well.</p>

<pre>    my $f = Test::MockFile-&gt;file( '/foo/bar' );
    -d '/foo' # not ok
    my $f = Test::MockFile-&gt;file( '/foo/bar', 'some content' );
    -d '/foo' # ok
</pre>
<p>See &quot;Mock Stats&quot; for what goes into the stats hashref.</p> <h3>file_from_disk</h3>
<p>Args: &quot;($file_to_mock, $file_on_disk, $stats)&quot;</p>
<p>This will make cause $file to be mocked in all file checks, opens, etc.</p>
<p>If &quot;file_on_disk&quot; isn't present, then this will die.</p>
<p>See &quot;Mock Stats&quot; for what goes into the stats hashref.</p> <h3>file_passthrough</h3>
<p>Args: &quot;($file_or_glob)&quot;</p>
<p>Registers a path (or shell glob pattern) with Test::MockFile but delegates <b>all</b> file operations (&quot;stat&quot;, &quot;open&quot;, &quot;-f&quot;, etc.) to the real filesystem. The path is not actually mocked: it is simply allowed through strict mode so that XS-based modules (e.g. DBD::SQLite, DBI) that perform C-level I/O can create and use the file while Perl-level checks remain consistent.</p>
<p>A glob pattern (containing &quot;*&quot;, &quot;?&quot; or &quot;[&quot;&quot;]&quot;) matches any path that fits the pattern. This is useful for modules like DBD::SQLite that create auxiliary files alongside the main database (e.g. &quot;.db-wal&quot;, &quot;.db-shm&quot;):</p>

<pre>    use Test::MockFile;    # strict mode by default
    use DBI;
    # Allow the SQLite database and any auxiliary files it creates.
    my $mock = Test::MockFile-&gt;file_passthrough('/tmp/test.db*');
    my $dbh  = DBI-&gt;connect(&quot;dbi:SQLite:dbname=/tmp/test.db&quot;, &quot;&quot;, &quot;&quot;);
    ok $dbh-&gt;ping,        'ping works';
    ok -f '/tmp/test.db', 'file exists on disk';
</pre>
<p>For a single, exact path:</p>

<pre>    my $mock = Test::MockFile-&gt;file_passthrough('/tmp/test.db');
</pre>
<p>When the returned object goes out of scope, the strict-mode rule is removed but the real file is <b>not</b> deleted. Clean up the file yourself if needed:</p>

<pre>    undef $mock;
    unlink '/tmp/test.db';
</pre> <h3>symlink</h3>
<p>Args: ($readlink, $file )</p>
<p>This will cause $file to be mocked in all file checks, opens, etc.</p>
<p>$readlink indicates what &quot;fake&quot; file it points to. If the file $readlink points to is not mocked, it will act like a broken link, regardless of what's on disk.</p>
<p>If $readlink is undef, then the symlink is mocked but not present.(lstat $file is empty.)</p>
<p>Stats are not able to be specified on instantiation but can in theory be altered after the object is created. People don't normally mess with the permissions on a symlink.</p> <h3>dir</h3>
<p>Args: ($dir)</p>
<p>This will cause $dir to be mocked in all file checks, and &quot;opendir&quot; interactions.</p>
<p>The directory name is normalized so any trailing slash is removed.</p>

<pre>    $dir = Test::MockFile-&gt;dir( 'mydir/', ... ); # ok
    $dir-&gt;path();                                # mydir
</pre>
<p>If there were previously mocked files (within the same scope), the directory will exist. Otherwise, the directory will be nonexistent.</p>

<pre>    my $dir = Test::MockFile-&gt;dir('/etc');
    -d $dir;          # not ok since directory wasn't created yet
    $dir-&gt;contents(); # undef
    # Now we can create an empty directory
    mkdir '/etc';
    $dir_etc-&gt;contents(); # . ..
    # Alternatively, we can already create files with -&gt;file()
    $dir_log  = Test::MockFile-&gt;dir('/var');
    $file_log = Test::MockFile-&gt;file( '/var/log/access_log', $some_content );
    $dir_log-&gt;contents(); # . .. access_log
    # If you create a nonexistent file but then give it content, it will create
    # the directory for you
    my $file = Test::MockFile-&gt;file('/foo/bar');
    my $dir  = Test::MockFile-&gt;dir('/foo');
    -d '/foo'                 # false
    -e '/foo/bar';            # false
    $dir-&gt;contents();         # undef
    $file-&gt;contents('hello');
    -e '/foo/bar';            # true
    -d '/foo';                # true
    $dir-&gt;contents();         # . .. bar
</pre>
<p>NOTE: Because &quot;.&quot; and &quot;..&quot; will always be the first things &quot;readdir&quot; returns, These files are automatically inserted at the front of the array. The order of files is sorted.</p>
<p>If you want to affect the stat information of a directory, you need to use the available core Perl keywords. (We might introduce a special helper method for it in the future.)</p>

<pre>    $d = Test::MockFile-&gt;dir( '/foo', [], { 'mode' =&gt; 0755 } );    # dies
    $d = Test::MockFile-&gt;dir( '/foo', undef, { 'mode' =&gt; 0755 } ); # dies
    $d = Test::MockFile-&gt;dir('/foo');
    mkdir $d, 0755;                   # ok
</pre>
<p><i>autovivify</i></p>
<p>When &quot;autovivify&quot; is enabled, any file operation (open, stat, rename, mkdir, etc.) on a path under the directory will automatically create a mocked file entry. This supports the common pattern of writing to a temp file and renaming it into place.</p>

<pre>    my $dir = Test::MockFile-&gt;new_dir( '/data', { 'autovivify' =&gt; 1 } );
    # Files are auto-mocked when accessed -- no need to declare them
    open my $fh, '&gt;', '/data/.tmp.cfg' or die;
    print $fh $config;
    close $fh;
    rename '/data/.tmp.cfg', '/data/config.ini';
    -e '/data/config.ini';   # true
</pre>
<p>Auto-vivified files are tied to the parent directory's lifetime: when the directory mock goes out of scope, all auto-vivified children are cleaned up.</p> <h3>new_dir</h3>
<pre>    # short form
    $new_dir = Test::MockFile-&gt;new_dir( '/path' );
    $new_dir = Test::MockFile-&gt;new_dir( '/path', { 'mode' =&gt; 0755 } );
    # longer form 1
    $dir = Test::MockFile-&gt;dir('/path');
    mkdir $dir-&gt;path(), 0755;
    # longer form 2
    $dir = Test::MockFile-&gt;dir('/path');
    mkdir $dir-&gt;path();
    chmod $dir-&gt;path();
</pre>
<p>This creates a new directory with an optional mode. This is a short-hand that might be removed in the future when a stable, new interface is introduced.</p> <h3>Mock Stats</h3>
<p>When creating mocked files or directories, we default their stats to:</p>

<pre>    my $attrs = Test::MockFile-&gt;file( $file, $contents, {
            'dev'       =&gt; 0,            # stat[0]
            'inode'     =&gt; $next_inode,   # stat[1] - auto-assigned unique value
            'mode'      =&gt; $mode,         # stat[2]
            'nlink'     =&gt; 1,             # stat[3] - 1 for files/symlinks, 2 for dirs
            'uid'       =&gt; int $&gt;,        # stat[4]
            'gid'       =&gt; int $),        # stat[5]
            'rdev'      =&gt; 0,             # stat[6]
            'atime'     =&gt; $now,          # stat[8]
            'mtime'     =&gt; $now,          # stat[9]
            'ctime'     =&gt; $now,          # stat[10]
            'blksize'   =&gt; 4096,          # stat[11]
            'fileno'    =&gt; undef,         # fileno()
    } );
</pre>
<p>You'll notice that mode, size, and blocks have been left out of this. Mode is set to 666 (for files) or 777 (for directories), xored against the current umask. Size and blocks are calculated based on the size of 'contents' a.k.a. the fake file. Each mock is assigned a unique inode number, and nlink defaults to 1 for files and symlinks, 2 for directories.</p>
<p>When you want to override one of the defaults, all you need to do is specify that when you declare the file or directory. The rest will continue to default.</p>

<pre>    my $mfile = Test::MockFile-&gt;file(&quot;/root/abc&quot;, &quot;...&quot;, {inode =&gt; 65, uid =&gt; 123, mtime =&gt; int((2000-1970) * 365.25 * 24 * 60 * 60 }));
    my $mdir = Test::MockFile-&gt;dir(&quot;/sbin&quot;, &quot;...&quot;, { mode =&gt; 0700 }));
</pre> <h3>new</h3>
<p>This class method is called by file/symlink/dir. There is no good reason to call this directly.</p> <h3>contents</h3>
<p>Optional Arg: $contents</p>
<p>Retrieves or updates the current contents of the file.</p>
<p>Only retrieves the content of the directory (as an arrayref). You can set directory contents with calling the file() method described above.</p>
<p>Symlinks have no contents.</p> <h3>read</h3>
<p>Returns the contents of a mocked file. Dies if called on a directory or symlink.</p>
<p>In scalar context, returns the entire file contents as a single string. In list context, splits the contents into lines using $/ as the input record separator (preserving the separator in each element), consistent with Perl's &quot;readline&quot; behavior.</p>
<p>Returns &quot;undef&quot; in scalar context (or an empty list in list context) if the file does not currently exist.</p>

<pre>    my $bar  = Test::MockFile-&gt;file( '/foo/bar', &quot;line1\nline2\n&quot; );
    my $text = $bar-&gt;read;     # &quot;line1\nline2\n&quot;
    my @lines = $bar-&gt;read;    # ( &quot;line1\n&quot;, &quot;line2\n&quot; )
</pre> <h3>write</h3>
<p>Sets the contents of a mocked file. Dies if called on a directory or symlink.</p>
<p>Multiple arguments are concatenated. If the file does not currently exist, calling &quot;write&quot; brings it into existence.</p>
<p>Returns the mock object for chaining.</p>

<pre>    my $bar = Test::MockFile-&gt;file( '/foo/bar' );  # non-existent file
    $bar-&gt;write(&quot;hello world&quot;);                     # now exists
    $bar-&gt;write(&quot;line1\n&quot;, &quot;line2\n&quot;);              # concatenated
</pre> <h3>append</h3>
<p>Appends to the contents of a mocked file. Dies if called on a directory or symlink.</p>
<p>Multiple arguments are concatenated before appending. If the file does not currently exist, calling &quot;append&quot; brings it into existence (as if writing to an empty file).</p>
<p>Returns the mock object for chaining.</p>

<pre>    my $bar = Test::MockFile-&gt;file( '/foo/bar', &quot;first\n&quot; );
    $bar-&gt;append(&quot;second\n&quot;);                        # &quot;first\nsecond\n&quot;
    $bar-&gt;append(&quot;third\n&quot;, &quot;fourth\n&quot;);             # concatenated
</pre> <h3>filename</h3>
<p>Deprecated. Same as &quot;path&quot;.</p> <h3>path</h3>
<p>The path (filename or dirname) of the file or directory this mock object is controlling.</p> <h3>unlink</h3>
<p>Makes the virtual file go away. NOTE: This also works for directories.</p> <h3>touch</h3>
<p>Optional Args: ($epoch_time)</p>
<p>This function acts like the UNIX utility touch. It sets atime, mtime, ctime to $epoch_time.</p>
<p>If no arguments are passed, $epoch_time is set to <b>time()</b>. If the file does not exist, contents are set to an empty string.</p> <h3>stat</h3>
<p>Returns the stat of a mocked file (does not follow symlinks.)</p> <h3>readlink</h3>
<p>Optional Arg: $readlink</p>
<p>Returns the stat of a mocked file (does not follow symlinks.) You can also use this to change what your symlink is pointing to.</p> <h3>is_link</h3>
<p>returns true/false, depending on whether this object is a symlink.</p> <h3>is_dir</h3>
<p>returns true/false, depending on whether this object is a directory.</p> <h3>is_file</h3>
<p>returns true/false, depending on whether this object is a regular file.</p> <h3>size</h3>
<p>returns the size of the file based on its contents.</p> <h3>exists</h3>
<p>returns true or false based on if the file exists right now.</p> <h3>blocks</h3>
<p>Calculates the block count of the file based on its size.</p> <h3>chmod</h3>
<p>Optional Arg: $perms</p>
<p>Allows you to alter the permissions of a file. This only allows you to change the 07777 bits of the file permissions. The number passed should be the octal 0755 form, not the alphabetic &quot;755&quot; form</p> <h3>permissions</h3>
<p>Returns the permissions of the file.</p> <h3>mtime</h3>
<p>Optional Arg: $new_epoch_time</p>
<p>Returns and optionally sets the mtime of the file if passed as an integer.</p> <h3>ctime</h3>
<p>Optional Arg: $new_epoch_time</p>
<p>Returns and optionally sets the ctime of the file if passed as an integer.</p> <h3>atime</h3>
<p>Optional Arg: $new_epoch_time</p>
<p>Returns and optionally sets the atime of the file if passed as an integer.</p> <h3>add_file_access_hook</h3>
<p>Args: ( $code_ref )</p>
<p>You can use <b>add_file_access_hook</b> to add a code ref that gets called every time a real file (not mocked) operation happens. We use this for strict mode to die if we detect your program is unexpectedly accessing files. You are welcome to use it for whatever you like.</p>
<p>Whenever the code ref is called, we pass 2 arguments: &quot;$code-&gt;($access_type, $at_under_ref)&quot;. Be aware that altering the variables in $at_under_ref will affect the variables passed to open / sysopen, etc.</p>
<p>One use might be:</p>

<pre>    Test::MockFile::add_file_access_hook(sub { my $type = shift; print &quot;$type called at: &quot; . Carp::longmess() } );
</pre> <h3>clear_file_access_hooks</h3>
<p>Calling this subroutine will clear everything that was passed to <b>add_file_access_hook</b></p> <h3>How this mocking is done:</h3>
<p>Test::MockFile uses 2 methods to mock file access:</p>
<p><i>-X via Overload::FileCheck</i></p>
<p>It is currently not possible in pure perl to override stat &lt;http://perldoc.perl.org/functions/stat.html&gt;, lstat &lt;http://perldoc.perl.org/functions/lstat.html&gt; and -X operators &lt;http://perldoc.perl.org/functions/-X.html&gt;. In conjunction with this module, we've developed Overload::FileCheck.</p>
<p>This enables us to intercept calls to stat, lstat and -X operators (like -e, -f, -d, -s, etc.) and pass them to our control. If the file is currently being mocked, we return the stat (or lstat) information on the file to be used to determine the answer to whatever check was made. This even works for things like &quot;-e _&quot;. If we do not control the file in question, we return FALLBACK_TO_REAL_OP() which then makes a normal check.</p>
<p><i>CORE::GLOBAL:: overrides</i></p>
<p>Since 5.10, it has been possible to override function calls by defining them. like:</p>

<pre>    *CORE::GLOBAL::open = sub(*;$@) {...}
</pre>
<p>Any code which is loaded <b>AFTER</b> this happens will use the alternate open. This means you can place your &quot;use Test::MockFile&quot; statement after statements you don't want to be mocked and there is no risk that the code will ever be altered by Test::MockFile.</p>
<p>We oveload the following statements and then return tied handles to enable the rest of the IO functions to work properly. Only <b>open</b> / <b>sysopen</b> are needed to address file operations. However <b>opendir</b> file handles were never setup for tie so we have to override all of <b>opendir</b>'s related functions.</p>
<ul> <li>open</li> <li>sysopen</li> <li>opendir</li> <li>readdir</li> <li>telldir</li> <li>seekdir</li> <li>rewinddir</li> <li>closedir</li>
</ul> <h2>CAVEATS AND LIMITATIONS</h2> <h3>DEBUGGER UNDER STRICT MODE</h3>
<p>If you want to use the Perl debugger (perldebug) on any code that uses Test::MockFile in strict mode, you will need to load Term::ReadLine beforehand, because it loads a file. Under the debugger, the debugger will load the module after Test::MockFile and get mad.</p>

<pre>    # Load it from the command line
    perl -MTerm::ReadLine -d code.pl
    # Or alternatively, add this to the top of your code:
    use Term::ReadLine
</pre> <h3>HARD LINKS</h3>
<p>The link() override copies file contents and metadata from the source to the destination mock. However, unlike real hard links, writes to one file will <b>not</b> be reflected in the other. The &quot;nlink&quot; count is incremented on both files.</p>
<p>The destination path must be a pre-declared mock (via file() or dir()). Attempting to link() a mocked source to an unmocked destination will fail with &quot;EXDEV&quot;.</p> <h3>FILENO IS UNSUPPORTED</h3>
<p>Filehandles can provide the file descriptor (in number) using the &quot;fileno&quot; keyword but this is purposefully unsupported in Test::MockFile.</p>
<p>The reason is that by mocking a file, we're creating an alternative file system. Returning a &quot;fileno&quot; (file descriptor number) would require creating file descriptor numbers that would possibly conflict with the file descriptors you receive from the real filesystem.</p>
<p>In short, this is a recipe for buggy tests or worse - truly destructive behavior. If you have a need for a real file, we suggest File::Temp.</p> <h3>BAREWORD FILEHANDLE FAILURES</h3>
<p>There is a particular type of bareword filehandle failures that cannot be fixed.</p>
<p>These errors occur because there's compile-time code that uses bareword filehandles in a function call that cannot be expressed by this module's prototypes for core functions.</p>
<p>The only solution to these is loading `Test::MockFile` after the other code:</p>
<p>This will fail:</p>

<pre>    # This will fail because Test2::V0 will eventually load Term::Table::Util
    # which calls open() with a bareword filehandle that is misparsed by this module's
    # opendir prototypes
    use Test::MockFile ();
    use Test2::V0;
</pre>
<p>This will succeed:</p>

<pre>    # This will succeed because open() will be parsed by perl
    # and only then we override those functions
    use Test2::V0;
    use Test::MockFile ();
</pre>
<p>(Using strict-mode will not fix it, even though you should use it.)</p> <h2>AUTHOR</h2>
<p>Todd Rinaldo, &quot;&lt;toddr at cpan.org&gt;&quot;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &lt;https://github.com/cpanel/Test-MockFile&gt;.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Test::MockFile
</pre>
<p>You can also look for information at:</p>
<ul> <li>CPAN Ratings <p>&lt;https://cpanratings.perl.org/d/Test-MockFile&gt;</p> </li> <li>Search CPAN <p>&lt;https://metacpan.org/release/Test-MockFile&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Nicolas R., &quot;&lt;atoomic at cpan.org&gt;&quot; for help with Overload::FileCheck. This module could not have been completed without it.</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2018 cPanel L.L.C.</p>
<p>All rights reserved.</p>
<p>&lt;http://cpanel.net&gt;</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See perlartistic.</p>
