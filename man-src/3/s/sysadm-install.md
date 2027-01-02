---
title: "Sysadm::Install(3)"
name: "sysadm-install"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sysadm-install/"
description: "Sysadm::Install – Typical installation tasks for system administrators"
---

<p>Sysadm::Install – Typical installation tasks for system administrators</p> <h2>SYNOPSIS</h2>
<pre><code>  use Sysadm::Install qw(:all);
  my $INST_DIR = '/home/me/install/';
  cd($INST_DIR);
  cp("/deliver/someproj.tgz", ".");
  untar("someproj.tgz");
  cd("someproj");
     # Write out ...
  blurt("Builder: Mike\nDate: Today\n", "build.dat");
     # Slurp back in ...
  my $data = slurp("build.dat");
     # or edit in place ...
  pie(sub { s/Today/scalar localtime()/ge; $_; }, "build.dat");
  make("test install");
     # run a cmd and tap into stdout and stderr
  my($stdout, $stderr, $exit_code) = tap("ls", "-R");</code></pre><h2>DESCRIPTION</h2>
<p>Have you ever wished for your installation shell scripts to run reproducibly, without much programming fuzz, and even with optional logging enabled? Then give up shell programming, use Perl.</p>
<p>&quot;Sysadm::Install&quot; executes shell-like commands performing typical installation tasks: Copying files, extracting tarballs, calling &quot;make&quot;. It has a &quot;fail once and die&quot; policy, meticulously checking the result of every operation and calling &quot;die()&quot; immediately if anything fails.</p>
<p>&quot;Sysadm::Install&quot; also supports a <i>dry_run</i> mode, in which it logs everything, but suppresses any write actions. Dry run mode is enabled by calling Sysadm::Install::dry_run(1). To switch back to normal, call Sysadm::Install::dry_run(0).</p>
<p>As of version 0.17, &quot;Sysadm::Install&quot; supports a <i>confirm</i> mode, in which it interactively asks the user before running any of its functions (just like &quot;rm -i&quot;). <i>confirm</i> mode is enabled by calling Sysadm::Install::confirm(1). To switch back to normal, call Sysadm::Install::confirm(0).</p>
<p>&quot;Sysadm::Install&quot; is fully Log4perl-enabled. To start logging, just initialize &quot;Log::Log4perl&quot;. &quot;Sysadm::Install&quot; acts as a wrapper class, meaning that file names and line numbers are reported from the calling program's point of view.</p> <h3>FUNCTIONS</h3>
<dl> 
<dt>&quot;cp($source, $target)&quot;</dt> 
<dd>Copy a file from $source to $target. &quot;target&quot; can be a directory. Note that &quot;cp&quot; doesn't copy file permissions. If you want the target file to reflect the source file's user rights, use &quot;perm_cp()&quot; shown below.</dd> 
<dt>&quot;mv($source, $target)&quot;</dt> 
<dd>Move a file from $source to $target. &quot;target&quot; can be a directory.</dd> 
<dt>&quot;download($url)&quot;</dt> 
<dd>Download a file specified by $url and store it under the name returned by &quot;basename($url)&quot;.</dd> 
<dt>&quot;untar($tarball)&quot;</dt> 
<dd>Untar the tarball in $tarball, which typically adheres to the &quot;someproject-X.XX.tgz&quot; convention. But regardless of whether the archive actually contains a top directory &quot;someproject-X.XX&quot;, this function will behave if it had one. If it doesn't have one, a new directory is created before the unpacking takes place. Unpacks the tarball into the current directory, no matter where the tarfile is located. Please note that if you're using a compressed tarball (.tar.gz or .tgz), you'll need IO::Zlib installed.</dd> 
<dt>&quot;untar_in($tar_file, $dir)&quot;</dt> 
<dd>Untar the tarball in $tgz_file in directory $dir. Create $dir if it doesn't exist yet.</dd> 
<dt>&quot;pick($prompt, $options, $default, $opts)&quot;</dt> 
<dd>Ask the user to pick an item from a displayed list. $prompt is the text displayed, $options is a referenc to an array of choices, and $default is the number (starting from 1, not 0) of the default item. For example,  <pre>    pick(&quot;Pick a fruit&quot;, [&quot;apple&quot;, &quot;pear&quot;, &quot;pineapple&quot;], 3);
    </pre> <p>will display the following:</p>  <pre>    [1] apple
    [2] pear
    [3] pineapple
    Pick a fruit [3]&gt;
    </pre> <p>If the user just hits <i>Enter</i>, &quot;pineapple&quot; (the default value) will be returned. Note that 3 marks the 3rd element of the list, and is <i>not</i> an index value into the array.</p> <p>If the user enters 1, 2 or 3, the corresponding text string (&quot;apple&quot;, &quot;pear&quot;, &quot;pineapple&quot; will be returned by &quot;pick()&quot;.</p> <p>If the optional $opts hash has &quot;{ tty =&gt; 1 }&quot; set, then the user response will be expected from the console, not STDIN.</p> </dd> 
<dt>&quot;ask($prompt, $default, $opts)&quot;</dt> 
<dd>Ask the user to either hit <i>Enter</i> and select the displayed default or to type in another string. <p>If the optional $opts hash has &quot;{ tty =&gt; 1 }&quot; set, then the user response will be expected from the console, not STDIN.</p> </dd> 
<dt>&quot;mkd($dir)&quot;</dt> 
<dd>Create a directory of arbitrary depth, just like &quot;File::Path::mkpath&quot;.</dd> 
<dt>&quot;rmf($dir)&quot;</dt> 
<dd>Delete a directory and all of its descendents, just like &quot;rm -rf&quot; in the shell.</dd> 
<dt>&quot;cd($dir)&quot;</dt> 
<dd>chdir to the given directory. If you don't want to have <b>cd()</b> modify the internal directory stack (used for subsequent <b>cdback()</b> calls), set the stack_update parameter to a false value:  <pre>    cd($dir, {stack_update =&gt; 0});
    </pre> </dd> 
<dt>&quot;cdback()&quot;</dt> 
<dd>chdir back to the last directory before a previous &quot;cd&quot;. If the option &quot;reset&quot; is set, it goes all the way back to the beginning of the directory stack, i.e. no matter how many <b>cd()</b> calls were made in between, it'll go back to the original directory:  <pre>      # go all the way back
    cdback( { reset =&gt; 1 } );
    </pre> </dd> 
<dt>&quot;make()&quot;</dt> 
<dd>Call &quot;make&quot; in the shell.</dd> 
<dt>&quot;pie($coderef, $filename, ...)&quot;</dt> 
<dd>Simulate &quot;perl -pie 'do something' file&quot;. Edits files in-place. Expects a reference to a subroutine as its first argument. It will read out the file $filename line by line and calls the subroutine setting a localized $_ to the current line. The return value of the subroutine will replace the previous value of the line. <p>Example:</p>  <pre>    # Replace all 'foo's by 'bar' in test.dat
        pie(sub { s/foo/bar/g; $_; }, &quot;test.dat&quot;);
    </pre> <p>Works with one or more file names.</p> <p>If the files are known to contain UTF-8 encoded data, and you want it to be read/written as a Unicode strings, use the &quot;utf8&quot; option:</p>  <pre>    pie(sub { s/foo/bar/g; $_; }, &quot;test.dat&quot;, { utf8 =&gt; 1 });
    </pre> </dd> 
<dt>&quot;plough($coderef, $filename, ...)&quot;</dt> 
<dd>Simulate &quot;perl -ne 'do something' file&quot;. Iterates over all lines of all input files and calls the subroutine provided as the first argument. <p>Example:</p>  <pre>    # Print all lines containing 'foobar'
        plough(sub { print if /foobar/ }, &quot;test.dat&quot;);
    </pre> <p>Works with one or more file names.</p> <p>If the files are known to contain UTF-8 encoded data, and you want it to be read into Unicode strings, use the &quot;utf8&quot; option:</p>  <pre>    plough(sub { print if /foobar/ }, &quot;test.dat&quot;, { utf8 =&gt; 1 });
    </pre> </dd> 
<dt>&quot;my $data = slurp($file, $options)&quot;</dt> 
<dd>Slurps in the file and returns a scalar with the file's content. If called without argument, data is slurped from STDIN or from any files provided on the command line (like &lt;&gt; operates). <p>If the file is known to contain UTF-8 encoded data and you want to read it in as a Unicode string, use the &quot;utf8&quot; option:</p>  <pre>    my $unicode_string = slurp( $file, {utf8 =&gt; 1} );
    </pre> </dd> 
<dt>&quot;blurt($data, $file, $options)&quot;</dt> 
<dd>Opens a new file, prints the data in $data to it and closes the file. If &quot;$options-&gt;{append}&quot; is set to a true value, data will be appended to the file. Default is false, existing files will be overwritten. <p>If the string is a Unicode string, use the &quot;utf8&quot; option:</p>  <pre>    blurt( $unicode_string, $file, {utf8 =&gt; 1} );
    </pre> </dd> 
<dt>&quot;blurt_atomic($data, $file, $options)&quot;</dt> 
<dd>Write the data in $data to a file $file, guaranteeing that the operation will either complete fully or not at all. This is accomplished by first writing to a temporary file which is then <b>rename()</b>ed to the target file. <p>Unlike in &quot;blurt&quot;, there is no $append mode in &quot;blurt_atomic&quot;.</p> <p>If the string is a Unicode string, use the &quot;utf8&quot; option:</p>  <pre>    blurt_atomic( $unicode_string, $file, {utf8 =&gt; 1} );
    </pre> </dd> 
<dt>&quot;($stdout, $stderr, $exit_code) = tap($cmd, @args)&quot;</dt> 
<dd>Run a command $cmd in the shell, and pass it @args as args. Capture STDOUT and STDERR, and return them as strings. If $exit_code is 0, the command succeeded. If it is different, the command failed and $exit_code holds its exit code. <p>Please note that &quot;tap()&quot; is limited to single shell commands, it won't work with output redirectors (&quot;ls &gt;/tmp/foo&quot; 2&gt;&amp;1).</p> <p>In default mode, &quot;tap()&quot; will concatenate the command and args given and create a shell command line by redirecting STDERR to a temporary file. &quot;tap(&quot;ls&quot;, &quot;/tmp&quot;)&quot;, for example, will result in</p>  <pre>    'ls' '/tmp' 2&gt;/tmp/sometempfile |
    </pre> <p>Note that all commands are protected by single quotes to make sure arguments containing spaces are processed as singles, and no globbing happens on wildcards. Arguments containing single quotes or backslashes are escaped properly.</p> <p>If quoting is undesirable, &quot;tap()&quot; accepts an option hash as its first parameter,</p>  <pre>    tap({no_quotes =&gt; 1}, &quot;ls&quot;, &quot;/tmp/*&quot;);
    </pre> <p>which will suppress any quoting:</p>  <pre>    ls /tmp/* 2&gt;/tmp/sometempfile |
    </pre> <p>Or, if you prefer double quotes, use</p>  <pre>    tap({double_quotes =&gt; 1}, &quot;ls&quot;, &quot;/tmp/$VAR&quot;);
    </pre> <p>wrapping all args so that shell variables are interpolated properly:</p>  <pre>    &quot;ls&quot; &quot;/tmp/$VAR&quot; 2&gt;/tmp/sometempfile |
    </pre> <p>Another option is &quot;utf8&quot; which runs the command in a terminal set to UTF8.</p> <p>Error handling: By default, <b>tap()</b> won't raise an error if the command's return code is nonzero, indicating an error reported by the shell. If bailing out on errors is requested to avoid return code checking by the script, use the raise_error option:</p>  <pre>    tap({raise_error =&gt; 1}, &quot;ls&quot;, &quot;doesn't exist&quot;);
    </pre> <p>In DEBUG mode, &quot;tap&quot; logs the entire stdout/stderr output, which can get too verbose at times. To limit the number of bytes logged, use the &quot;stdout_limit&quot; and &quot;stderr_limit&quot; options</p>  <pre>    tap({stdout_limit =&gt; 10}, &quot;echo&quot;, &quot;123456789101112&quot;);
    </pre> </dd> 
<dt>&quot;$quoted_string = qquote($string, [$metachars])&quot;</dt> 
<dd>Put a string in double quotes and escape all sensitive characters so there's no unwanted interpolation. E.g., if you have something like  <pre>   print &quot;foo!\n&quot;;
    </pre> <p>and want to put it into a double-quoted string, it will look like</p>  <pre>    &quot;print \&quot;foo!\\n\&quot;&quot;
    </pre> <p>Sometimes, not only backslashes and double quotes need to be escaped, but also the target environment's meta chars. A string containing</p>  <pre>    print &quot;$&lt;\n&quot;;
    </pre> <p>needs to have the '$' escaped like</p>  <pre>    &quot;print \&quot;\$&lt;\\n\&quot;;&quot;
    </pre> <p>if you want to reuse it later in a shell context:</p>  <pre>    $ perl -le &quot;print \&quot;\$&lt;\\n\&quot;;&quot;
    1212
    </pre> <p>&quot;qquote()&quot; supports escaping these extra characters with its second, optional argument, consisting of a string listing all escapable characters:</p>  <pre>    my $script  = 'print &quot;$&lt; rocks!\\n&quot;;';
    my $escaped = qquote($script, '!$'); # Escape for shell use
    system(&quot;perl -e $escaped&quot;);
    =&gt; 1212 rocks!
    </pre> <p>And there's a shortcut for shells: By specifying ':shell' as the metacharacters string, <b>qquote()</b> will actually use '!$`'.</p> <p>For example, if you wanted to run the perl code</p>  <pre>    print &quot;foobar\n&quot;;
    </pre> <p>via</p>  <pre>    perl -e ...
    </pre> <p>on a box via ssh, you would use</p>  <pre>    use Sysadm::Install qw(qquote);
    my $cmd = 'print &quot;foobar!\n&quot;';
       $cmd = &quot;perl -e &quot; . qquote($cmd, ':shell');
       $cmd = &quot;ssh somehost &quot; . qquote($cmd, ':shell');
    print &quot;$cmd\n&quot;;
    system($cmd);
    </pre> <p>and get</p>  <pre>    ssh somehost &quot;perl -e \&quot;print \\\&quot;foobar\\\!\\\\n\\\&quot;\&quot;&quot;
    </pre> <p>which runs on &quot;somehost&quot; without hickup and prints &quot;foobar!&quot;.</p> <p>Sysadm::Install comes with a script &quot;one-liner&quot; (installed in bin), which takes arbitrary perl code on STDIN and transforms it into a one-liner:</p>  <pre>    $ one-liner
    Type perl code, terminate by CTRL-D
    print &quot;hello\n&quot;;
    print &quot;world\n&quot;;
    ^D
    perl -e &quot;print \&quot;hello\\n\&quot;; print \&quot;world\\n\&quot;; &quot;
    </pre> </dd> 
<dt>&quot;$quoted_string = quote($string, [$metachars])&quot;</dt> 
<dd>Similar to &quot;qquote()&quot;, just puts a string in single quotes and escapes what needs to be escaped. <p>Note that shells typically don't support escaped single quotes within single quotes, which means that</p>  <pre>    $ echo 'foo\'bar'
    &gt;
    </pre> <p>is invalid and the shell waits until it finds a closing quote. Instead, there is an evil trick which gives the desired result:</p>  <pre>    $ echo 'foo'\''bar'  # foo, single quote, \, 2 x single quote, bar
    foo'bar
    </pre> <p>It uses the fact that shells interpret back-to-back strings as one. The construct above consists of three back-to-back strings:</p>  <pre>    (1) 'foo'
    (2) '
    (3) 'bar'
    </pre> <p>which all get concatenated to a single</p>  <pre>    foo'bar
    </pre> <p>If you call &quot;quote()&quot; with $metachars set to &quot;:shell&quot;, it will perform that magic behind the scenes:</p>  <pre>    print quote(&quot;foo'bar&quot;);
      # prints: 'foo'\''bar'
    </pre> </dd> 
<dt>&quot;perm_cp($src, $dst, ...)&quot;</dt> 
<dd>Read the $src file's user permissions and modify all $dst files to reflect the same permissions.</dd> 
<dt>&quot;owner_cp($src, $dst, ...)&quot;</dt> 
<dd>Read the $src file/directory's owner uid and group gid and apply it to $dst. <p>For example: copy uid/gid of the containing directory to a file therein:</p>  <pre>    use File::Basename;
    owner_cp( dirname($file), $file );
    </pre> <p>Usually requires root privileges, just like chown does.</p> </dd> 
<dt>&quot;$perms = perm_get($filename)&quot;</dt> 
<dd>Read the $filename's user permissions and owner/group. Returns an array ref to be used later when calling &quot;perm_set($filename, $perms)&quot;.</dd> 
<dt>&quot;perm_set($filename, $perms)&quot;</dt> 
<dd>Set file permissions and owner of $filename according to $perms, which was previously acquired by calling &quot;perm_get($filename)&quot;.</dd> 
<dt>&quot;sysrun($cmd)&quot;</dt> 
<dd>Run a shell command via &quot;system()&quot; and <b>die()</b> if it fails. Also works with a list of arguments, which are then interpreted as program name plus arguments, just like &quot;system()&quot; does it.</dd> 
<dt>&quot;hammer($cmd, $arg, ...)&quot;</dt> 
<dd>Run a command in the shell and simulate a user hammering the ENTER key to accept defaults on prompts.</dd> 
<dt>&quot;say($text, ...)&quot;</dt> 
<dd>Alias for &quot;print ..., &quot;\n&quot;&quot;, just like Perl6 is going to provide it.</dd> 
<dt>&quot;sudo_me()&quot;</dt> 
<dd>Check if the current script is running as root. If yes, continue. If not, restart the current script with all command line arguments is restarted under sudo:  <pre>    sudo scriptname args ...
    </pre> <p>Make sure to call this before any @ARGV-modifying functions like &quot;getopts()&quot; have kicked in.</p> </dd> 
<dt>&quot;bin_find($program)&quot;</dt> 
<dd>Search all directories in $PATH (the ENV variable) for an executable named $program and return the full path of the first hit. Returns &quot;undef&quot; if the program can't be found.</dd> 
<dt>&quot;fs_read_open($dir)&quot;</dt> 
<dd>Opens a file handle to read the output of the following process:  <pre>    cd $dir; find ./ -xdev -print0 | cpio -o0 |
    </pre> <p>This can be used to capture a file system structure.</p> </dd> 
<dt>&quot;fs_write_open($dir)&quot;</dt> 
<dd>Opens a file handle to write to a  <pre>    | (cd $dir; cpio -i0)
    </pre> <p>process to restore a file system structure. To be used in conjunction with <i>fs_read_open</i>.</p> </dd> 
<dt>&quot;pipe_copy($in, $out, [$bufsize])&quot;</dt> 
<dd>Reads from $in and writes to $out, using sysread and syswrite. The buffer size used defaults to 4096, but can be set explicitly.</dd> 
<dt>&quot;snip($data, $maxlen)&quot;</dt> 
<dd>Format the data string in $data so that it's only (roughly) $maxlen characters long and only contains printable characters. <p>If $data is longer than $maxlen, it will be formatted like</p>  <pre>    (22)[abcdef[snip=11]stuvw]
    </pre> <p>indicating the length of the original string, the beginning, the end, and the number of 'snipped' characters.</p> <p>If $data is shorter than $maxlen, it will be returned unmodified (except for unprintable characters replaced, see below).</p> <p>If $data contains unprintable character's they are replaced by &quot;.&quot; (the dot).</p> </dd> 
<dt>&quot;password_read($prompt, $opts)&quot;</dt> 
<dd>Reads in a password to be typed in by the user in noecho mode. A call to password_read(&quot;password: &quot;) results in  <pre>    password: ***** (stars aren't actually displayed)
    </pre> <p>This function will switch the terminal back into normal mode after the user hits the 'Return' key.</p> <p>If the optional $opts hash has &quot;{ tty =&gt; 1 }&quot; set, then the prompt will be redirected to the console instead of STDOUT.</p> </dd> 
<dt>&quot;nice_time($time)&quot;</dt> 
<dd>Format the time in a human-readable way, less wasteful than the 'scalar localtime' formatting.  <pre>    print nice_time(), &quot;\n&quot;;
      # 2007/04/01 10:51:24
    </pre> <p>It uses the system time by default, but it can also accept epoch seconds:</p>  <pre>    print nice_time(1170000000), &quot;\n&quot;;
      # 2007/01/28 08:00:00
    </pre> <p>It uses <b>localtime()</b> under the hood, so the outcome of the above will depend on your local time zone setting.</p> </dd> 
<dt>&quot;def_or($foo, $default)&quot;</dt> 
<dd>Perl-5.9 added the //= construct, which helps assigning values to undefined variables. Instead of writing  <pre>    if(!defined $foo) {
        $foo = $default;
    }
    </pre> <p>you can just write</p>  <pre>    $foo //= $default;
    </pre> <p>However, this is not available on older perl versions (although there's source filter solutions). Often, people use</p>  <pre>    $foo ||= $default;
    </pre> <p>instead which is wrong if $foo contains a value that evaluates as false. So Sysadm::Install, the everything-and-the-kitchen-sink under the CPAN modules, provides the function &quot;def_or()&quot; which can be used like</p>  <pre>    def_or($foo, $default);
    </pre> <p>to accomplish the same as</p>  <pre>    $foo //= $default;
    </pre> <p>How does it work, how does $foo get a different value, although it's apparently passed in by value? Modifying $_[0] within the subroutine is an old Perl trick to do exactly that.</p> </dd> 
<dt>&quot;is_utf8_data($data)&quot;</dt> 
<dd>Check if the given string has the utf8 flag turned on. Works just like Encode.pm's <b>is_utf8()</b> function, except that it silently returns a false if Encode isn't available, for example when an ancient perl without proper utf8 support is used.</dd> 
<dt>&quot;utf8_check($data)&quot;</dt> 
<dd>Check if we're using a perl with proper utf8 support, by verifying the Encode.pm module is available for loading.</dd> 
<dt>&quot;home_dir()&quot;</dt> 
<dd>Return the path to the home directory of the current user.</dd>
</dl> <h2>AUTHOR</h2>
<p>Mike Schilli, &lt;m@perlmeister.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004-2007 by Mike Schilli</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.3 or, at your option, any later version of Perl 5 you may have available.</p>
