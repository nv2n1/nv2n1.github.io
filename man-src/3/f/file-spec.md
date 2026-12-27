---
title: "File::Spec(3)"
name: "file-spec"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec/"
description: "File::Spec – portably perform operations on file names"
---

<p>File::Spec – portably perform operations on file names</p> <h2>SYNOPSIS</h2>
<pre><code>        use File::Spec;
        my $x = File::Spec-&gt;catfile('a', 'b', 'c');</code></pre><p>which returns 'a/b/c' under Unix. Or:</p><pre><code>        use File::Spec::Functions;
        my $x = catfile('a', 'b', 'c');</code></pre><h2>DESCRIPTION</h2>
<p>This module is designed to support operations commonly performed on file specifications (usually called &quot;file names&quot;, but not to be confused with the contents of a file, or Perl's file handles), such as concatenating several directory and file names into a single path, or determining whether a path is rooted. It is based on code directly taken from MakeMaker 5.17, code written by Andreas König, Andy Dougherty, Charles Bailey, Ilya Zakharevich, Paul Schinder, and others.</p>
<p>Since these functions are different for most operating systems, each set of OS specific routines is available in a separate module, including:</p>

<pre>        File::Spec::Unix
        File::Spec::Mac
        File::Spec::OS2
        File::Spec::Win32
        File::Spec::VMS
</pre>
<p>The module appropriate for the current OS is automatically loaded by File::Spec. Since some modules (like VMS) make use of facilities available only under that OS, it may not be possible to load all modules under all operating systems.</p>
<p>Since File::Spec is object oriented, subroutines should not be called directly, as in:</p>

<pre>        File::Spec::catfile('a','b');
</pre>
<p>but rather as class methods:</p>

<pre>        File::Spec-&gt;catfile('a','b');
</pre>
<p>For simple uses, File::Spec::Functions provides convenient functional forms of these methods.</p> <h2>METHODS</h2>
<dl> 
<dt>canonpath</dt> 
<dd>No physical check on the filesystem, but a logical cleanup of a path.  <pre>    $cpath = File::Spec-&gt;canonpath( $path ) ;
    </pre> <p>Note that this does *not* collapse <i>x/../y</i> sections into <i>y</i>. This is by design. If <i>/foo</i> on your system is a symlink to <i>/bar/baz</i>, then <i>/foo/../quux</i> is actually <i>/bar/quux</i>, not <i>/quux</i> as a naive <i>../</i>-removal would give you. If you want to do this kind of processing, you probably want &quot;Cwd&quot;'s realpath() function to actually traverse the filesystem cleaning up paths like this.</p> </dd> 
<dt>catdir</dt> 
<dd>Concatenate two or more directory names to form a complete path ending with a directory. But remove the trailing slash from the resulting string, because it doesn't look good, isn't necessary and confuses OS/2. Of course, if this is the root directory, don't cut off the trailing slash :-)  <pre>    $path = File::Spec-&gt;catdir( @directories );
    </pre> </dd> 
<dt>catfile</dt> 
<dd>Concatenate one or more directory names and a filename to form a complete path ending with a filename  <pre>    $path = File::Spec-&gt;catfile( @directories, $filename );
    </pre> </dd> 
<dt>curdir</dt> 
<dd>Returns a string representation of the current directory.  <pre>    $curdir = File::Spec-&gt;curdir();
    </pre> </dd> 
<dt>devnull</dt> 
<dd>Returns a string representation of the null device.  <pre>    $devnull = File::Spec-&gt;devnull();
    </pre> </dd> 
<dt>rootdir</dt> 
<dd>Returns a string representation of the root directory.  <pre>    $rootdir = File::Spec-&gt;rootdir();
    </pre> </dd> 
<dt>tmpdir</dt> 
<dd>Returns a string representation of the first writable directory from a list of possible temporary directories. Returns the current directory if no writable temporary directories are found. The list of directories checked depends on the platform; e.g. File::Spec::Unix checks $ENV{TMPDIR} (unless taint is on) and <i>/tmp</i>.  <pre>    $tmpdir = File::Spec-&gt;tmpdir();
    </pre> </dd> 
<dt>updir</dt> 
<dd>Returns a string representation of the parent directory.  <pre>    $updir = File::Spec-&gt;updir();
    </pre> </dd> 
<dt>no_upwards</dt> 
<dd>Given a list of files in a directory (such as from readdir()), strip out '.' and '..'. <p><b>SECURITY NOTE:</b> This does NOT filter paths containing '..', like '../../../../etc/passwd', only literal matches to '.' and '..'.</p>  <pre>    @paths = File::Spec-&gt;no_upwards( readdir $dirhandle );
    </pre> </dd> 
<dt>case_tolerant</dt> 
<dd>Returns a true or false value indicating, respectively, that alphabetic case is not or is significant when comparing file specifications. Cygwin and Win32 accept an optional drive argument.  <pre>    $is_case_tolerant = File::Spec-&gt;case_tolerant();
    </pre> </dd> 
<dt>file_name_is_absolute</dt> 
<dd>Takes as its argument a path, and returns true if it is an absolute path.  <pre>    $is_absolute = File::Spec-&gt;file_name_is_absolute( $path );
    </pre> <p>This does not consult the local filesystem on Unix, Win32, OS/2, or Mac OS (Classic). It does consult the working environment for VMS (see &quot;file_name_is_absolute&quot; in File::Spec::VMS).</p> </dd> 
<dt>path</dt> 
<dd>Takes no argument. Returns the environment variable &quot;PATH&quot; (or the local platform's equivalent) as a list.  <pre>    @PATH = File::Spec-&gt;path();
    </pre> </dd> 
<dt>join</dt> 
<dd>join is the same as catfile.</dd> 
<dt>splitpath</dt> 
<dd>Splits a path in to volume, directory, and filename portions. On systems with no concept of volume, returns '' for volume.  <pre>    ($volume,$directories,$file) =
                       File::Spec-&gt;splitpath( $path );
    ($volume,$directories,$file) =
                       File::Spec-&gt;splitpath( $path, $no_file );
    </pre> <p>For systems with no syntax differentiating filenames from directories, assumes that the last file is a path unless $no_file is true or a trailing separator or <i>/.</i> or <i>/..</i> is present. On Unix, this means that $no_file true makes this return ( '', $path, '' ).</p> <p>The directory portion may or may not be returned with a trailing '/'.</p> <p>The results can be passed to &quot;<b>catpath()</b>&quot; to get back a path equivalent to (usually identical to) the original path.</p> </dd> 
<dt>splitdir</dt> 
<dd>The opposite of &quot;catdir&quot;.  <pre>    @dirs = File::Spec-&gt;splitdir( $directories );
    </pre> <p>$directories must be only the directory portion of the path on systems that have the concept of a volume or that have path syntax that differentiates files from directories.</p> <p>Unlike just splitting the directories on the separator, empty directory names ('') can be returned, because these are significant on some OSes.</p> </dd> 
<dt><b>catpath()</b></dt> 
<dd>Takes volume, directory and file portions and returns an entire path. Under Unix, $volume is ignored, and directory and file are concatenated. A '/' is inserted if need be. On other OSes, $volume is significant.  <pre>    $full_path = File::Spec-&gt;catpath( $volume, $directory, $file );
    </pre> </dd> 
<dt>abs2rel</dt> 
<dd>Takes a destination path and an optional base path returns a relative path from the base path to the destination path:  <pre>    $rel_path = File::Spec-&gt;abs2rel( $path ) ;
    $rel_path = File::Spec-&gt;abs2rel( $path, $base ) ;
    </pre> <p>If $base is not present or '', then <b>Cwd::cwd()</b> is used. If $base is relative, then it is converted to absolute form using &quot;<b>rel2abs()</b>&quot;. This means that it is taken to be relative to <b>Cwd::cwd()</b>.</p> <p>On systems with the concept of volume, if $path and $base appear to be on two different volumes, we will not attempt to resolve the two paths, and we will instead simply return $path. Note that previous versions of this module ignored the volume of $base, which resulted in garbage results part of the time.</p> <p>On systems that have a grammar that indicates filenames, this ignores the $base filename as well. Otherwise all path components are assumed to be directories.</p> <p>If $path is relative, it is converted to absolute form using &quot;<b>rel2abs()</b>&quot;. This means that it is taken to be relative to <b>Cwd::cwd()</b>.</p> <p>No checks against the filesystem are made. On VMS, there is interaction with the working environment, as logicals and macros are expanded.</p> <p>Based on code written by Shigio Yamaguchi.</p> </dd> 
<dt><b>rel2abs()</b></dt> 
<dd>Converts a relative path to an absolute path.  <pre>    $abs_path = File::Spec-&gt;rel2abs( $path ) ;
    $abs_path = File::Spec-&gt;rel2abs( $path, $base ) ;
    </pre> <p>If $base is not present or '', then <b>Cwd::cwd()</b> is used. If $base is relative, then it is converted to absolute form using &quot;<b>rel2abs()</b>&quot;. This means that it is taken to be relative to <b>Cwd::cwd()</b>.</p> <p>On systems with the concept of volume, if $path and $base appear to be on two different volumes, we will not attempt to resolve the two paths, and we will instead simply return $path. Note that previous versions of this module ignored the volume of $base, which resulted in garbage results part of the time.</p> <p>On systems that have a grammar that indicates filenames, this ignores the $base filename as well. Otherwise all path components are assumed to be directories.</p> <p>If $path is absolute, it is cleaned up and returned using &quot;canonpath&quot;.</p> <p>No checks against the filesystem are made. On VMS, there is interaction with the working environment, as logicals and macros are expanded.</p> <p>Based on code written by Shigio Yamaguchi.</p> </dd>
</dl>
<p>For further information, please see File::Spec::Unix, File::Spec::Mac, File::Spec::OS2, File::Spec::Win32, or File::Spec::VMS.</p> <h2>SEE ALSO</h2>
<p>File::Spec::Unix, File::Spec::Mac, File::Spec::OS2, File::Spec::Win32, File::Spec::VMS, File::Spec::Functions, ExtUtils::MakeMaker</p> <h2>AUTHOR</h2>
<p>Maintained by perl5-porters &lt;<i>perl5-porters@perl.org</i>&gt;.</p>
<p>The vast majority of the code was written by Kenneth Albanowski &quot;&lt;kjahds@kjahds.com&gt;&quot;, Andy Dougherty &quot;&lt;doughera@lafayette.edu&gt;&quot;, Andreas König &quot;&lt;A.Koenig@franz.ww.TU-Berlin.DE&gt;&quot;, Tim Bunce &quot;&lt;Tim.Bunce@ig.co.uk&gt;&quot;. VMS support by Charles Bailey &quot;&lt;bailey@newman.upenn.edu&gt;&quot;. OS/2 support by Ilya Zakharevich &quot;&lt;ilya@math.ohio-state.edu&gt;&quot;. Mac support by Paul Schinder &quot;&lt;schinder@pobox.com&gt;&quot;, and Thomas Wegner &quot;&lt;wegner_thomas@yahoo.com&gt;&quot;. <b>abs2rel()</b> and <b>rel2abs()</b> written by Shigio Yamaguchi &quot;&lt;shigio@tamacom.com&gt;&quot;, modified by Barrie Slaymaker &quot;&lt;barries@slaysys.com&gt;&quot;. <b>splitpath()</b>, <b>splitdir()</b>, <b>catpath()</b> and <b>catdir()</b> by Barrie Slaymaker.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004-2013 by the Perl 5 Porters. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
