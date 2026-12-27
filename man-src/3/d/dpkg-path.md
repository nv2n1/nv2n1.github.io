---
title: "Dpkg::Path(3)"
name: "dpkg-path"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dpkg-path/"
description: "Dpkg::Path – some common path handling functions"
---

<p>Dpkg::Path – some common path handling functions</p> <h2>DESCRIPTION</h2>
<p>It provides some functions to handle various path.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>get_pkg_root_dir($file)</dt> 
<dd>This function will scan upwards the hierarchy of directory to find out the directory which contains the &quot;DEBIAN&quot; sub-directory and it will return its path. This directory is the root directory of a package being built. <p>If no DEBIAN subdirectory is found, it will return undef.</p> </dd> 
<dt>relative_to_pkg_root($file)</dt> 
<dd>Returns the filename relative to get_pkg_root_dir($file).</dd> 
<dt>guess_pkg_root_dir($file)</dt> 
<dd>This function tries to guess the root directory of the package build tree. It will first use <b>get_pkg_root_dir()</b>, but it will fallback to a more imprecise check: namely it will use the parent directory that is a sub-directory of the debian directory. <p>It can still return undef if a file outside of the debian sub-directory is provided.</p> </dd> 
<dt>check_files_are_the_same($file1, $file2, $resolve_symlink)</dt> 
<dd>This function verifies that both files are the same by checking that the device numbers and the inode numbers returned by <b>stat()</b>/<b>lstat()</b> are the same. If $resolve_symlink is true then <b>stat()</b> is used, otherwise <b>lstat()</b> is used.</dd> 
<dt>canonpath($file)</dt> 
<dd>This function returns a cleaned path. It simplifies double //, and remove /./ and /../ intelligently. For /../ it simplifies the path only if the previous element is not a symlink. Thus it should only be used on real filenames.</dd> 
<dt>$newpath = resolve_symlink($symlink)</dt> 
<dd>Return the filename of the file pointed by the symlink. The new name is canonicalized by <b>canonpath()</b>.</dd> 
<dt>check_directory_traversal($basedir, $dir)</dt> 
<dd>This function verifies that the directory $dir does not contain any symlink that goes beyond $basedir (which should be either equal or a parent of $dir).</dd> 
<dt>$cmdpath = find_command($command)</dt> 
<dd>Return the path of the command if defined and available on an absolute or relative path or on the $PATH, undef otherwise.</dd> 
<dt>$control_file = get_control_path($pkg, $filetype)</dt> 
<dd>Return the path of the control file of type $filetype for the given package.</dd> 
<dt>@control_files = get_control_path($pkg)</dt> 
<dd>Return the path of all available control files for the given package.</dd> 
<dt>$file = find_build_file($basename)</dt> 
<dd>Selects the right variant of the given file: the arch-specific variant (&quot;$basename.$arch&quot;) has priority over the OS-specific variant (&quot;$basename.$os&quot;) which has priority over the default variant (&quot;$basename&quot;). If none of the files exists, then it returns undef.</dd> 
<dt>@files = find_build_file($basename)</dt> 
<dd>Return the available variants of the given file. Returns an empty list if none of the files exists.</dd>
</dl> <h2>CHANGES</h2> <h3>Version 1.05 (dpkg 1.20.4)</h3>
<p>New function: <b>check_directory_traversal()</b>.</p> <h3>Version 1.04 (dpkg 1.17.11)</h3>
<p>Update semantics: <b>find_command()</b> now handles an empty or undef argument.</p> <h3>Version 1.03 (dpkg 1.16.1)</h3>
<p>New function: <b>find_build_file()</b></p> <h3>Version 1.02 (dpkg 1.16.0)</h3>
<p>New function: <b>get_control_path()</b></p> <h3>Version 1.01 (dpkg 1.15.8)</h3>
<p>New function: <b>find_command()</b></p> <h3>Version 1.00 (dpkg 1.15.6)</h3>
<p>Mark the module as public.</p>
