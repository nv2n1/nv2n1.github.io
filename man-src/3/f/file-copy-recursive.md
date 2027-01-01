---
title: "File::Copy::Recursive(3)"
name: "file-copy-recursive"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-copy-recursive/"
description: "File::Copy::Recursive – Perl extension for recursively copying files and directories"
---

<p>File::Copy::Recursive – Perl extension for recursively copying files and directories</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Copy::Recursive qw(fcopy rcopy dircopy fmove rmove dirmove);
  fcopy($orig,$new[,$buf]) or die $!;
  rcopy($orig,$new[,$buf]) or die $!;
  dircopy($orig,$new[,$buf]) or die $!;
  fmove($orig,$new[,$buf]) or die $!;
  rmove($orig,$new[,$buf]) or die $!;
  dirmove($orig,$new[,$buf]) or die $!;
  
  rcopy_glob("orig/stuff-*", $trg [, $buf]) or die $!;
  rmove_glob("orig/stuff-*", $trg [,$buf]) or die $!;</code></pre><h2>DESCRIPTION</h2>
<p>This module copies and moves directories recursively (or single files, well... singley) to an optional depth and attempts to preserve each file or directory's mode.</p> <h2>EXPORT</h2>
<p>None by default. But you can export all the functions as in the example above and the path* functions if you wish.</p> <h3><b>fcopy()</b></h3>
<p>This function uses File::Copy's <b>copy()</b> function to copy a file but not a directory. Any directories are recursively created if need be. One difference to <b>File::Copy::copy()</b> is that fcopy attempts to preserve the mode (see Preserving Mode below) The optional $buf in the synopsis is the same as <b>File::Copy::copy()</b>'s 3rd argument. This function returns the same as <b>File::Copy::copy()</b> in scalar context and 1,0,0 in list context to accomodate <b>rcopy()</b>'s list context on regular files. (See below for more info)</p> <h3><b>dircopy()</b></h3>
<p>This function recursively traverses the $orig directory's structure and recursively copies it to the $new directory. $new is created if necessary (multiple non existent directories is ok (i.e. foo/bar/baz). The script logically and portably creates all of them if necessary). It attempts to preserve the mode (see Preserving Mode below) and by default it copies all the way down into the directory (see Managing Depth, below). If a directory is not specified it croaks just like fcopy croaks if its not a file that is specified.</p>
<p>This function returns true or false: for true in scalar context it returns the number of files and directories copied, whereas in list context it returns the number of files and directories, number of directories only, depth level traversed.</p>

<pre>  my $num_of_files_and_dirs = dircopy($orig,$new);
  my($num_of_files_and_dirs,$num_of_dirs,$depth_traversed) = dircopy($orig,$new);
</pre>
<p>Normally it stops and returns if a copy fails. To continue on regardless, set $File::Copy::Recursive::SkipFlop to true.</p>

<pre>    local $File::Copy::Recursive::SkipFlop = 1;
</pre>
<p>That way it will copy everythging it can in a directory and won't stop because of permissions, etc...</p> <h3><b>rcopy()</b></h3>
<p>This function will allow you to specify a file *or* a directory. It calls <b>fcopy()</b> if you passed file and <b>dircopy()</b> if you passed a directory. If you call <b>rcopy()</b> (or <b>fcopy()</b> for that matter) on a file in list context, the values will be 1,0,0 since no directories and no depth are used. This is important because if it's a directory in list context and there is only the initial directory the return value is 1,1,1.</p> <h3><b>rcopy_glob()</b></h3>
<p>This function lets you specify a pattern suitable for perl's <b>File::Glob::bsd_glob()</b> as the first argument. Subsequently each path returned by perl's <b>File::Glob::bsd_glob()</b> gets <b>rcopy()</b>ied.</p>
<p>It returns and array whose items are array refs that contain the return value of each <b>rcopy()</b> call.</p>
<p>It forces behavior as if $File::Copy::Recursive::CPRFComp is true.</p> <h3><b>fmove()</b></h3>
<p>Copies the file then removes the original. You can manage the path the original file is in according to $RemvBase.</p> <h3><b>dirmove()</b></h3>
<p>Uses <b>dircopy()</b> to copy the directory then removes the original. You can manage the path the original directory is in according to $RemvBase.</p> <h3><b>rmove()</b></h3>
<p>Like <b>rcopy()</b> but calls <b>fmove()</b> or <b>dirmove()</b> instead.</p> <h3><b>rmove_glob()</b></h3>
<p>Like <b>rcopy_glob()</b> but calls <b>rmove()</b> instead of <b>rcopy()</b></p>
<p><i></i><i>$RemvBase</i><i></i></p>
<p>Default is false. When set to true the *<b>move()</b> functions will not only attempt to remove the original file or directory but will remove the given path it is in.</p>
<p>So if you:</p>

<pre>   rmove('foo/bar/baz', '/etc/');
   # &quot;baz&quot; is removed from foo/bar after it is successfully copied to /etc/
   
   local $File::Copy::Recursive::Remvbase = 1;
   rmove('foo/bar/baz','/etc/');
   # if baz is successfully copied to /etc/ :
   # first &quot;baz&quot; is removed from foo/bar
   # then &quot;foo/bar is removed via pathrm()
</pre>
<p>$ForcePth</p>
<p>Default is false. When set to true it calls <b>pathempty()</b> before any directories are removed to empty the directory so it can be <b>rmdir()</b>'ed when $RemvBase is in effect.</p> <h3>Creating and Removing Paths</h3>
<p><i></i><i>$NoFtlPth</i><i></i></p>
<p>Default is false. If set to true <b>rmdir()</b>, <b>mkdir()</b>, and <b>pathempty()</b> calls in <b>pathrm()</b> and <b>pathmk()</b> do not <b>return()</b> on failure.</p>
<p>If its set to true they just silently go about their business regardless. This isn't a good idea but it's there if you want it.</p>
<p><i></i><i>$DirPerms</i><i></i></p>
<p>Mode to pass to any <b>mkdir()</b> calls. Defaults to 0777 as per <b>umask()</b>'s POD. Explicitly having this allows older perls to be able to use FCR and might add a bit of flexibility for you.</p>
<p>Any value you set it to should be suitable for <b>oct()</b>.</p>
<p><i>Path functions</i></p>
<p>These functions exist solely because they were necessary for the move and copy functions to have the features they do and not because they are of themselves the purpose of this module. That being said, here is how they work so you can understand how the copy and move functions work and use them by themselves if you wish.</p>
<p><b>pathrm()</b></p>
<p>Removes a given path recursively. It removes the *entire* path so be careful!!!</p>
<p>Returns 2 if the given path is not a directory.</p>

<pre>  File::Copy::Recursive::pathrm('foo/bar/baz') or die $!;
  # foo no longer exists
</pre>
<p>Same as:</p>

<pre>  rmdir 'foo/bar/baz' or die $!;
  rmdir 'foo/bar' or die $!;
  rmdir 'foo' or die $!;
</pre>
<p>An optional second argument makes it call <b>pathempty()</b> before any <b>rmdir()</b>'s when set to true.</p>

<pre>  File::Copy::Recursive::pathrm('foo/bar/baz', 1) or die $!;
  # foo no longer exists
</pre>
<p>Same as:PFSCheck</p>

<pre>  File::Copy::Recursive::pathempty('foo/bar/baz') or die $!;
  rmdir 'foo/bar/baz' or die $!;
  File::Copy::Recursive::pathempty('foo/bar/') or die $!;
  rmdir 'foo/bar' or die $!;
  File::Copy::Recursive::pathempty('foo/') or die $!;
  rmdir 'foo' or die $!;
</pre>
<p>An optional third argument acts like $File::Copy::Recursive::NoFtlPth, again probably not a good idea.</p>
<p><b>pathempty()</b></p>
<p>Recursively removes the given directory's contents so it is empty. Returns 2 if the given argument is not a directory, 1 on successfully emptying the directory.</p>

<pre>   File::Copy::Recursive::pathempty($pth) or die $!;
   # $pth is now an empty directory
</pre>
<p><b>pathmk()</b></p>
<p>Creates a given path recursively. Creates foo/bar/baz even if foo does not exist.</p>

<pre>   File::Copy::Recursive::pathmk('foo/bar/baz') or die $!;
</pre>
<p>An optional second argument if true acts just like $File::Copy::Recursive::NoFtlPth, which means you'd never get your <b>die()</b> if something went wrong. Again, probably a *bad* idea.</p>
<p><b>pathrmdir()</b></p>
<p>Same as <b>rmdir()</b> but it calls <b>pathempty()</b> first to recursively empty it first since rmdir can not remove a directory with contents. Just removes the top directory the path given instead of the entire path like <b>pathrm()</b>. Returns 2 if the given argument does not exist (i.e. it's already gone). Returns false if it exists but is not a directory.</p> <h3>Preserving Mode</h3>
<p>By default a quiet attempt is made to change the new file or directory to the mode of the old one. To turn this behavior off set <br/> $File::Copy::Recursive::KeepMode to false;</p> <h3>Managing Depth</h3>
<p>You can set the maximum depth a directory structure is recursed by setting: <br/> $File::Copy::Recursive::MaxDepth to a whole number greater than 0.</p> <h3>SymLinks</h3>
<p>If your system supports symlinks then symlinks will be copied as symlinks instead of as the target file. Perl's <b>symlink()</b> is used instead of File::Copy's <b>copy()</b>. You can customize this behavior by setting $File::Copy::Recursive::CopyLink to a true or false value. It is already set to true or false depending on your system's support of symlinks so you can check it with an if statement to see how it will behave:</p>

<pre>    if($File::Copy::Recursive::CopyLink) {
        print &quot;Symlinks will be preserved\n&quot;;
    } else {
        print &quot;Symlinks will not be preserved because your system does not support it\n&quot;;
    }
</pre>
<p>If symlinks are being copied you can set $File::Copy::Recursive::BdTrgWrn to true to make it carp when it copies a link whose target does not exist. It's false by default.</p>

<pre>    local $File::Copy::Recursive::BdTrgWrn  = 1;
</pre> <h3>Removing existing target file or directory before copying.</h3>
<p>This can be done by setting $File::Copy::Recursive::RMTrgFil or $File::Copy::Recursive::RMTrgDir for file or directory behavior respectively.</p>
<p>0 = off (This is the default)</p>
<p>1 = <b>carp()</b> $! if removal fails</p>
<p>2 = return if removal fails</p>

<pre>    local $File::Copy::Recursive::RMTrgFil = 1;
    fcopy($orig, $target) or die $!;
    # if it fails it does warn() and keeps going
    local $File::Copy::Recursive::RMTrgDir = 2;
    dircopy($orig, $target) or die $!;
    # if it fails it does your &quot;or die&quot;
</pre>
<p>This should be unnecessary most of the time but it's there if you need it :)</p> <h3>Turning off <b>stat()</b> check</h3>
<p>By default the files or directories are checked to see if they are the same (i.e. linked, or two paths (absolute/relative or different relative paths) to the same file) by comparing the file's <b>stat()</b> info. It's a very efficient check that croaks if they are and shouldn't be turned off but if you must for some weird reason just set $File::Copy::Recursive::PFSCheck to a false value. (&quot;PFS&quot; stands for &quot;Physical File System&quot;)</p> <h3>Emulating cp -rf dir1/ dir2/</h3>
<p>By default dircopy($dir1,$dir2) will put $dir1's contents right into $dir2 whether $dir2 exists or not.</p>
<p>You can make <b>dircopy()</b> emulate cp -rf by setting $File::Copy::Recursive::CPRFComp to true.</p>
<p>NOTE: This only emulates -f in the sense that it does not prompt. It does not remove the target file or directory if it exists. If you need to do that then use the variables $RMTrgFil and $RMTrgDir described in &quot;Removing existing target file or directory before copying&quot; above.</p>
<p>That means that if $dir2 exists it puts the contents into $dir2/$dir1 instead of $dir2 just like cp -rf. If $dir2 does not exist then the contents go into $dir2 like normal (also like cp -rf).</p>
<p>So assuming 'foo/file':</p>

<pre>    dircopy('foo', 'bar') or die $!;
    # if bar does not exist the result is bar/file
    # if bar does exist the result is bar/file
    $File::Copy::Recursive::CPRFComp = 1;
    dircopy('foo', 'bar') or die $!;
    # if bar does not exist the result is bar/file
    # if bar does exist the result is bar/foo/file
</pre>
<p>You can also specify a star for cp -rf glob type behavior:</p>

<pre>    dircopy('foo/*', 'bar') or die $!;
    # if bar does not exist the result is bar/file
    # if bar does exist the result is bar/file
    $File::Copy::Recursive::CPRFComp = 1;
    dircopy('foo/*', 'bar') or die $!;
    # if bar does not exist the result is bar/file
    # if bar does exist the result is bar/file
</pre>
<p>NOTE: The '*' is only like cp -rf foo/* and *DOES NOT EXPAND PARTIAL DIRECTORY NAMES LIKE YOUR SHELL DOES* (i.e. not like cp -rf fo* to copy foo/*).</p> <h3>Allowing Copy Loops</h3>
<p>If you want to allow:</p>

<pre>  cp -rf . foo/
</pre>
<p>type behavior set $File::Copy::Recursive::CopyLoop to true.</p>
<p>This is false by default so that a check is done to see if the source directory will contain the target directory and croaks to avoid this problem.</p>
<p>If you ever find a situation where $CopyLoop = 1 is desirable let me know. (i.e. it's a bad bad idea but is there if you want it)</p>
<p>(Note: On Windows this was necessary since it uses <b>stat()</b> to determine sameness and <b>stat()</b> is essentially useless for this on Windows. The test is now simply skipped on Windows but I'd rather have an actual reliable check if anyone in Microsoft land would care to share)</p> <h2>SEE ALSO</h2>
<p>File::Copy File::Spec</p> <h2>TO DO</h2>
<p>I am currently working on and reviewing some other modules to use in the new interface so we can lose the horrid globals as well as some other undesirable traits and also more easily make available some long standing requests.</p>
<p>Tests will be easier to do with the new interface and hence the testing focus will shift to the new interface and aim to be comprehensive.</p>
<p>The old interface will work, it just won't be brought in until it is used, so it will add no overhead for users of the new interface.</p>
<p>I'll add this after the latest version has been out for a while with no new features or issues found :)</p> <h2>AUTHOR</h2>
<p>Daniel Muey, &lt;http://drmuey.com/cpan_contact.pl&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2004 by Daniel Muey</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
