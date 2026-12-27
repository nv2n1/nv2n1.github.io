---
title: "File::Path(3)"
name: "file-path"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-path/"
description: "File::Path – Create or remove directory trees"
---

<p>File::Path – Create or remove directory trees</p> <h2>VERSION</h2>
<p>2.18 - released November 4 2020.</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::Path qw(make_path remove_tree);
    @created = make_path('foo/bar/baz', '/zug/zwang');
    @created = make_path('foo/bar/baz', '/zug/zwang', {
        verbose =&gt; 1,
        mode =&gt; 0711,
    });
    make_path('foo/bar/baz', '/zug/zwang', {
        chmod =&gt; 0777,
    });
    $removed_count = remove_tree('foo/bar/baz', '/zug/zwang', {
        verbose =&gt; 1,
        error  =&gt; \my $err_list,
        safe =&gt; 1,
    });
    # legacy (interface promoted before v2.00)
    @created = mkpath('/foo/bar/baz');
    @created = mkpath('/foo/bar/baz', 1, 0711);
    @created = mkpath(['/foo/bar/baz', 'blurfl/quux'], 1, 0711);
    $removed_count = rmtree('foo/bar/baz', 1, 1);
    $removed_count = rmtree(['foo/bar/baz', 'blurfl/quux'], 1, 1);
    # legacy (interface promoted before v2.06)
    @created = mkpath('foo/bar/baz', '/zug/zwang', { verbose =&gt; 1, mode =&gt; 0711 });
    $removed_count = rmtree('foo/bar/baz', '/zug/zwang', { verbose =&gt; 1, mode =&gt; 0711 });</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a convenient way to create directories of arbitrary depth and to delete an entire directory subtree from the filesystem.</p>
<p>The following functions are provided:</p>
<dl> 
<dt>make_path( $dir1, $dir2, .... )</dt> 
 
<dt>make_path( $dir1, $dir2, ...., \%opts )</dt> 
<dd>The &quot;make_path&quot; function creates the given directories if they don't exist before, much like the Unix command &quot;mkdir -p&quot;. <p>The function accepts a list of directories to be created. Its behaviour may be tuned by an optional hashref appearing as the last parameter on the call.</p> <p>The function returns the list of directories actually created during the call; in scalar context the number of directories created.</p> <p>The following keys are recognised in the option hash:</p> </dd>
</dl> <dl> 
<dt>mode =&gt; $num</dt> 
<dd>The numeric permissions mode to apply to each created directory (defaults to 0777), to be modified by the current &quot;umask&quot;. If the directory already exists (and thus does not need to be created), the permissions will not be modified. <p>&quot;mask&quot; is recognised as an alias for this parameter.</p> </dd> 
<dt>chmod =&gt; $num</dt> 
<dd>Takes a numeric mode to apply to each created directory (not modified by the current &quot;umask&quot;). If the directory already exists (and thus does not need to be created), the permissions will not be modified.</dd> 
<dt>verbose =&gt; $bool</dt> 
<dd>If present, will cause &quot;make_path&quot; to print the name of each directory as it is created. By default nothing is printed.</dd> 
<dt>error =&gt; \$err</dt> 
<dd>If present, it should be a reference to a scalar. This scalar will be made to reference an array, which will be used to store any errors that are encountered. See the &quot;ERROR HANDLING&quot; section for more information. <p>If this parameter is not used, certain error conditions may raise a fatal error that will cause the program to halt, unless trapped in an &quot;eval&quot; block.</p> </dd> 
<dt>owner =&gt; $owner</dt> 
 
<dt>user =&gt; $owner</dt> 
 
<dt>uid =&gt; $owner</dt> 
<dd>If present, will cause any created directory to be owned by $owner. If the value is numeric, it will be interpreted as a uid; otherwise a username is assumed. An error will be issued if the username cannot be mapped to a uid, the uid does not exist or the process lacks the privileges to change ownership. <p>Ownership of directories that already exist will not be changed.</p> <p>&quot;user&quot; and &quot;uid&quot; are aliases of &quot;owner&quot;.</p> </dd> 
<dt>group =&gt; $group</dt> 
<dd>If present, will cause any created directory to be owned by the group $group. If the value is numeric, it will be interpreted as a gid; otherwise a group name is assumed. An error will be issued if the group name cannot be mapped to a gid, the gid does not exist or the process lacks the privileges to change group ownership. <p>Group ownership of directories that already exist will not be changed.</p>  <pre>    make_path '/var/tmp/webcache', {owner=&gt;'nobody', group=&gt;'nogroup'};
    </pre> </dd>
</dl> 
<dl> 
<dt>mkpath( $dir )</dt> 
 
<dt>mkpath( $dir, $verbose, $mode )</dt> 
 
<dt>mkpath( [$dir1, $dir2,...], $verbose, $mode )</dt> 
 
<dt>mkpath( $dir1, $dir2,..., \%opt )</dt> 
<dd>The mkpath() function provide the legacy interface of make_path() with a different interpretation of the arguments passed. The behaviour and return value of the function is otherwise identical to make_path().</dd> 
<dt>remove_tree( $dir1, $dir2, .... )</dt> 
 
<dt>remove_tree( $dir1, $dir2, ...., \%opts )</dt> 
<dd>The &quot;remove_tree&quot; function deletes the given directories and any files and subdirectories they might contain, much like the Unix command &quot;rm -rf&quot; or the Windows commands &quot;rmdir /s&quot; and &quot;rd /s&quot;. <p>The function accepts a list of directories to be removed. (In point of fact, it will also accept filesystem entries which are not directories, such as regular files and symlinks. But, as its name suggests, its intent is to remove trees rather than individual files.)</p> <p>remove_tree()'s behaviour may be tuned by an optional hashref appearing as the last parameter on the call. If an empty string is passed to &quot;remove_tree&quot;, an error will occur.</p> <p><b>NOTE:</b> For security reasons, we strongly advise use of the hashref-as-final-argument syntax -- specifically, with a setting of the &quot;safe&quot; element to a true value.</p>  <pre>    remove_tree( $dir1, $dir2, ....,
        {
            safe =&gt; 1,
            ...         # other key-value pairs
        },
    );
    </pre> <p>The function returns the number of files successfully deleted.</p> <p>The following keys are recognised in the option hash:</p> </dd>
</dl> <dl> 
<dt>verbose =&gt; $bool</dt> 
<dd>If present, will cause &quot;remove_tree&quot; to print the name of each file as it is unlinked. By default nothing is printed.</dd> 
<dt>safe =&gt; $bool</dt> 
<dd>When set to a true value, will cause &quot;remove_tree&quot; to skip the files for which the process lacks the required privileges needed to delete files, such as delete privileges on VMS. In other words, the code will make no attempt to alter file permissions. Thus, if the process is interrupted, no filesystem object will be left in a more permissive mode.</dd> 
<dt>keep_root =&gt; $bool</dt> 
<dd>When set to a true value, will cause all files and subdirectories to be removed, except the initially specified directories. This comes in handy when cleaning out an application's scratch directory.  <pre>    remove_tree( '/tmp', {keep_root =&gt; 1} );
    </pre> </dd> 
<dt>result =&gt; \$res</dt> 
<dd>If present, it should be a reference to a scalar. This scalar will be made to reference an array, which will be used to store all files and directories unlinked during the call. If nothing is unlinked, the array will be empty.  <pre>    remove_tree( '/tmp', {result =&gt; \my $list} );
    print &quot;unlinked $_\n&quot; for @$list;
    </pre> <p>This is a useful alternative to the &quot;verbose&quot; key.</p> </dd> 
<dt>error =&gt; \$err</dt> 
<dd>If present, it should be a reference to a scalar. This scalar will be made to reference an array, which will be used to store any errors that are encountered. See the &quot;ERROR HANDLING&quot; section for more information. <p>Removing things is a much more dangerous proposition than creating things. As such, there are certain conditions that &quot;remove_tree&quot; may encounter that are so dangerous that the only sane action left is to kill the program.</p> <p>Use &quot;error&quot; to trap all that is reasonable (problems with permissions and the like), and let it die if things get out of hand. This is the safest course of action.</p> </dd>
</dl> 
<dl> 
<dt>rmtree( $dir )</dt> 
 
<dt>rmtree( $dir, $verbose, $safe )</dt> 
 
<dt>rmtree( [$dir1, $dir2,...], $verbose, $safe )</dt> 
 
<dt>rmtree( $dir1, $dir2,..., \%opt )</dt> 
<dd>The rmtree() function provide the legacy interface of remove_tree() with a different interpretation of the arguments passed. The behaviour and return value of the function is otherwise identical to remove_tree(). <p><b>NOTE:</b> For security reasons, we strongly advise use of the hashref-as-final-argument syntax, specifically with a setting of the &quot;safe&quot; element to a true value.</p>  <pre>    rmtree( $dir1, $dir2, ....,
        {
            safe =&gt; 1,
            ...         # other key-value pairs
        },
    );
    </pre> </dd>
</dl> <h3>ERROR HANDLING</h3>
<dl> 
<dt><b>NOTE:</b></dt> 
<dd>The following error handling mechanism is consistent throughout all code paths EXCEPT in cases where the ROOT node is nonexistent. In version 2.11 the maintainers attempted to rectify this inconsistency but too many downstream modules encountered problems. In such case, if you require root node evaluation or error checking prior to calling &quot;make_path&quot; or &quot;remove_tree&quot;, you should take additional precautions.</dd>
</dl>
<p>If &quot;make_path&quot; or &quot;remove_tree&quot; encounters an error, a diagnostic message will be printed to &quot;STDERR&quot; via &quot;carp&quot; (for non-fatal errors) or via &quot;croak&quot; (for fatal errors).</p>
<p>If this behaviour is not desirable, the &quot;error&quot; attribute may be used to hold a reference to a variable, which will be used to store the diagnostics. The variable is made a reference to an array of hash references. Each hash contain a single key/value pair where the key is the name of the file, and the value is the error message (including the contents of $! when appropriate). If a general error is encountered the diagnostic key will be empty.</p>
<p>An example usage looks like:</p>

<pre>  remove_tree( 'foo/bar', 'bar/rat', {error =&gt; \my $err} );
  if ($err &amp;&amp; @$err) {
      for my $diag (@$err) {
          my ($file, $message) = %$diag;
          if ($file eq '') {
              print &quot;general error: $message\n&quot;;
          }
          else {
              print &quot;problem unlinking $file: $message\n&quot;;
          }
      }
  }
  else {
      print &quot;No error encountered\n&quot;;
  }
</pre>
<p>Note that if no errors are encountered, $err will reference an empty array. This means that $err will always end up TRUE; so you need to test @$err to determine if errors occurred.</p> <h3>NOTES</h3>
<p>&quot;File::Path&quot; blindly exports &quot;mkpath&quot; and &quot;rmtree&quot; into the current namespace. These days, this is considered bad style, but to change it now would break too much code. Nonetheless, you are invited to specify what it is you are expecting to use:</p>

<pre>  use File::Path 'rmtree';
</pre>
<p>The routines &quot;make_path&quot; and &quot;remove_tree&quot; are <b>not</b> exported by default. You must specify which ones you want to use.</p>

<pre>  use File::Path 'remove_tree';
</pre>
<p>Note that a side-effect of the above is that &quot;mkpath&quot; and &quot;rmtree&quot; are no longer exported at all. This is due to the way the &quot;Exporter&quot; module works. If you are migrating a codebase to use the new interface, you will have to list everything explicitly. But that's just good practice anyway.</p>

<pre>  use File::Path qw(remove_tree rmtree);
</pre>
<p><i>API CHANGES</i></p>
<p>The API was changed in the 2.0 branch. For a time, &quot;mkpath&quot; and &quot;rmtree&quot; tried, unsuccessfully, to deal with the two different calling mechanisms. This approach was considered a failure.</p>
<p>The new semantics are now only available with &quot;make_path&quot; and &quot;remove_tree&quot;. The old semantics are only available through &quot;mkpath&quot; and &quot;rmtree&quot;. Users are strongly encouraged to upgrade to at least 2.08 in order to avoid surprises.</p>
<p><i>SECURITY CONSIDERATIONS</i></p>
<p>There were race conditions in the 1.x implementations of File::Path's &quot;rmtree&quot; function (although sometimes patched depending on the OS distribution or platform). The 2.0 version contains code to avoid the problem mentioned in CVE-2002-0435.</p>
<p>See the following pages for more information:</p>

<pre>    http://bugs.debian.org/cgi-bin/bugreport.cgi?bug=286905
    http://www.nntp.perl.org/group/perl.perl5.porters/2005/01/msg97623.html
    http://www.debian.org/security/2005/dsa-696
</pre>
<p>Additionally, unless the &quot;safe&quot; parameter is set (or the third parameter in the traditional interface is TRUE), should a &quot;remove_tree&quot; be interrupted, files that were originally in read-only mode may now have their permissions set to a read-write (or &quot;delete OK&quot;) mode.</p>
<p>The following CVE reports were previously filed against File-Path and are believed to have been addressed:</p>
<ul> <li>&lt;http://cve.circl.lu/cve/CVE-2004-0452&gt;</li> <li>&lt;http://cve.circl.lu/cve/CVE-2005-0448&gt;</li>
</ul>
<p>In February 2017 the cPanel Security Team reported an additional vulnerability in File-Path. The chmod() logic to make directories traversable can be abused to set the mode on an attacker-chosen file to an attacker-chosen value. This is due to the time-of-check-to-time-of-use (TOCTTOU) race condition (&lt;https://en.wikipedia.org/wiki/Time_of_check_to_time_of_use&gt;) between the stat() that decides the inode is a directory and the chmod() that tries to make it user-rwx. CPAN versions 2.13 and later incorporate a patch provided by John Lightsey to address this problem. This vulnerability has been reported as CVE-2017-6512.</p> <h2>DIAGNOSTICS</h2>
<p>FATAL errors will cause the program to halt (&quot;croak&quot;), since the problem is so severe that it would be dangerous to continue. (This can always be trapped with &quot;eval&quot;, but it's not a good idea. Under the circumstances, dying is the best thing to do).</p>
<p>SEVERE errors may be trapped using the modern interface. If the they are not trapped, or if the old interface is used, such an error will cause the program will halt.</p>
<p>All other errors may be trapped using the modern interface, otherwise they will be &quot;carp&quot;ed about. Program execution will not be halted.</p>
<dl> 
<dt>mkdir [path]: [errmsg] (SEVERE)</dt> 
<dd>&quot;make_path&quot; was unable to create the path. Probably some sort of permissions error at the point of departure or insufficient resources (such as free inodes on Unix).</dd> 
<dt>No root path(s) specified</dt> 
<dd>&quot;make_path&quot; was not given any paths to create. This message is only emitted if the routine is called with the traditional interface. The modern interface will remain silent if given nothing to do.</dd> 
<dt>No such file or directory</dt> 
<dd>On Windows, if &quot;make_path&quot; gives you this warning, it may mean that you have exceeded your filesystem's maximum path length.</dd> 
<dt>cannot fetch initial working directory: [errmsg]</dt> 
<dd>&quot;remove_tree&quot; attempted to determine the initial directory by calling &quot;Cwd::getcwd&quot;, but the call failed for some reason. No attempt will be made to delete anything.</dd> 
<dt>cannot stat initial working directory: [errmsg]</dt> 
<dd>&quot;remove_tree&quot; attempted to stat the initial directory (after having successfully obtained its name via &quot;getcwd&quot;), however, the call failed for some reason. No attempt will be made to delete anything.</dd> 
<dt>cannot chdir to [dir]: [errmsg]</dt> 
<dd>&quot;remove_tree&quot; attempted to set the working directory in order to begin deleting the objects therein, but was unsuccessful. This is usually a permissions issue. The routine will continue to delete other things, but this directory will be left intact.</dd> 
<dt>directory [dir] changed before chdir, expected dev=[n] ino=[n], actual dev=[n] ino=[n], aborting. (FATAL)</dt> 
<dd>&quot;remove_tree&quot; recorded the device and inode of a directory, and then moved into it. It then performed a &quot;stat&quot; on the current directory and detected that the device and inode were no longer the same. As this is at the heart of the race condition problem, the program will die at this point.</dd> 
<dt>cannot make directory [dir] read+writeable: [errmsg]</dt> 
<dd>&quot;remove_tree&quot; attempted to change the permissions on the current directory to ensure that subsequent unlinkings would not run into problems, but was unable to do so. The permissions remain as they were, and the program will carry on, doing the best it can.</dd> 
<dt>cannot read [dir]: [errmsg]</dt> 
<dd>&quot;remove_tree&quot; tried to read the contents of the directory in order to acquire the names of the directory entries to be unlinked, but was unsuccessful. This is usually a permissions issue. The program will continue, but the files in this directory will remain after the call.</dd> 
<dt>cannot reset chmod [dir]: [errmsg]</dt> 
<dd>&quot;remove_tree&quot;, after having deleted everything in a directory, attempted to restore its permissions to the original state but failed. The directory may wind up being left behind.</dd> 
<dt>cannot remove [dir] when cwd is [dir]</dt> 
<dd>The current working directory of the program is <i>/some/path/to/here</i> and you are attempting to remove an ancestor, such as <i>/some/path</i>. The directory tree is left untouched. <p>The solution is to &quot;chdir&quot; out of the child directory to a place outside the directory tree to be removed.</p> </dd> 
<dt>cannot chdir to [parent-dir] from [child-dir]: [errmsg], aborting. (FATAL)</dt> 
<dd>&quot;remove_tree&quot;, after having deleted everything and restored the permissions of a directory, was unable to chdir back to the parent. The program halts to avoid a race condition from occurring.</dd> 
<dt>cannot stat prior working directory [dir]: [errmsg], aborting. (FATAL)</dt> 
<dd>&quot;remove_tree&quot; was unable to stat the parent directory after having returned from the child. Since there is no way of knowing if we returned to where we think we should be (by comparing device and inode) the only way out is to &quot;croak&quot;.</dd> 
<dt>previous directory [parent-dir] changed before entering [child-dir], expected dev=[n] ino=[n], actual dev=[n] ino=[n], aborting. (FATAL)</dt> 
<dd>When &quot;remove_tree&quot; returned from deleting files in a child directory, a check revealed that the parent directory it returned to wasn't the one it started out from. This is considered a sign of malicious activity.</dd> 
<dt>cannot make directory [dir] writeable: [errmsg]</dt> 
<dd>Just before removing a directory (after having successfully removed everything it contained), &quot;remove_tree&quot; attempted to set the permissions on the directory to ensure it could be removed and failed. Program execution continues, but the directory may possibly not be deleted.</dd> 
<dt>cannot remove directory [dir]: [errmsg]</dt> 
<dd>&quot;remove_tree&quot; attempted to remove a directory, but failed. This may be because some objects that were unable to be removed remain in the directory, or it could be a permissions issue. The directory will be left behind.</dd> 
<dt>cannot restore permissions of [dir] to [0nnn]: [errmsg]</dt> 
<dd>After having failed to remove a directory, &quot;remove_tree&quot; was unable to restore its permissions from a permissive state back to a possibly more restrictive setting. (Permissions given in octal).</dd> 
<dt>cannot make file [file] writeable: [errmsg]</dt> 
<dd>&quot;remove_tree&quot; attempted to force the permissions of a file to ensure it could be deleted, but failed to do so. It will, however, still attempt to unlink the file.</dd> 
<dt>cannot unlink file [file]: [errmsg]</dt> 
<dd>&quot;remove_tree&quot; failed to remove a file. Probably a permissions issue.</dd> 
<dt>cannot restore permissions of [file] to [0nnn]: [errmsg]</dt> 
<dd>After having failed to remove a file, &quot;remove_tree&quot; was also unable to restore the permissions on the file to a possibly less permissive setting. (Permissions given in octal).</dd> 
<dt>unable to map [owner] to a uid, ownership not changed&quot;);</dt> 
<dd>&quot;make_path&quot; was instructed to give the ownership of created directories to the symbolic name [owner], but &quot;getpwnam&quot; did not return the corresponding numeric uid. The directory will be created, but ownership will not be changed.</dd> 
<dt>unable to map [group] to a gid, group ownership not changed</dt> 
<dd>&quot;make_path&quot; was instructed to give the group ownership of created directories to the symbolic name [group], but &quot;getgrnam&quot; did not return the corresponding numeric gid. The directory will be created, but group ownership will not be changed.</dd>
</dl> <h2>SEE ALSO</h2>
<ul> <li>File::Remove <p>Allows files and directories to be moved to the Trashcan/Recycle Bin (where they may later be restored if necessary) if the operating system supports such functionality. This feature may one day be made available directly in &quot;File::Path&quot;.</p> </li> <li>File::Find::Rule <p>When removing directory trees, if you want to examine each file to decide whether to delete it (and possibly leaving large swathes alone), <i>File::Find::Rule</i> offers a convenient and flexible approach to examining directory trees.</p> </li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>The following describes <i>File::Path</i> limitations and how to report bugs.</p> <h3>MULTITHREADED APPLICATIONS</h3>
<p><i>File::Path</i> &quot;rmtree&quot; and &quot;remove_tree&quot; will not work with multithreaded applications due to its use of &quot;chdir&quot;. At this time, no warning or error is generated in this situation. You will certainly encounter unexpected results.</p>
<p>The implementation that surfaces this limitation will not be changed. See the <i>File::Path::Tiny</i> module for functionality similar to <i>File::Path</i> but which does not &quot;chdir&quot;.</p> <h3>NFS Mount Points</h3>
<p><i>File::Path</i> is not responsible for triggering the automounts, mirror mounts, and the contents of network mounted filesystems. If your NFS implementation requires an action to be performed on the filesystem in order for <i>File::Path</i> to perform operations, it is strongly suggested you assure filesystem availability by reading the root of the mounted filesystem.</p> <h3>REPORTING BUGS</h3>
<p>Please report all bugs on the RT queue, either via the web interface:</p>
<p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=File-Path&gt;</p>
<p>or by email:</p>

<pre>    bug-File-Path@rt.cpan.org
</pre>
<p>In either case, please <b>attach</b> patches to the bug report rather than including them inline in the web post or the body of the email.</p>
<p>You can also send pull requests to the Github repository:</p>
<p>&lt;https://github.com/rpcme/File-Path&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Paul Szabo identified the race condition originally, and Brendan O'Dea wrote an implementation for Debian that addressed the problem. That code was used as a basis for the current code. Their efforts are greatly appreciated.</p>
<p>Gisle Aas made a number of improvements to the documentation for 2.07 and his advice and assistance is also greatly appreciated.</p> <h2>AUTHORS</h2>
<p>Prior authors and maintainers: Tim Bunce, Charles Bailey, and David Landgren &lt;<i>david@landgren.net</i>&gt;.</p>
<p>Current maintainers are Richard Elberger &lt;<i>riche@cpan.org</i>&gt; and James (Jim) Keenan &lt;<i>jkeenan@cpan.org</i>&gt;.</p> <h2>CONTRIBUTORS</h2>
<p>Contributors to File::Path, in alphabetical order by first name.</p>
<dl> 
<dt>&lt;<i>bulkdd@cpan.org</i>&gt;</dt> 
 
<dt>Charlie Gonzalez &lt;<i>itcharlie@cpan.org</i>&gt;</dt> 
 
<dt>Craig A. Berry &lt;<i>craigberry@mac.com</i>&gt;</dt> 
 
<dt>James E Keenan &lt;<i>jkeenan@cpan.org</i>&gt;</dt> 
 
<dt>John Lightsey &lt;<i>john@perlsec.org</i>&gt;</dt> 
 
<dt>Nigel Horne &lt;<i>njh@bandsman.co.uk</i>&gt;</dt> 
 
<dt>Richard Elberger &lt;<i>riche@cpan.org</i>&gt;</dt> 
 
<dt>Ryan Yee &lt;<i>ryee@cpan.org</i>&gt;</dt> 
 
<dt>Skye Shaw &lt;<i>shaw@cpan.org</i>&gt;</dt> 
 
<dt>Tom Lutz &lt;<i>tommylutz@gmail.com</i>&gt;</dt> 
 
<dt>Will Sheppard &lt;<i>willsheppard@github</i>&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>This module is copyright (C) Charles Bailey, Tim Bunce, David Landgren, James Keenan and Richard Elberger 1995-2020. All rights reserved.</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
