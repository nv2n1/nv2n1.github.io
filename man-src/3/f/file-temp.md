---
title: "File::Temp(3)"
name: "file-temp"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-temp/"
description: "File::Temp – return name and handle of a temporary file safely"
---

<p>File::Temp – return name and handle of a temporary file safely</p> <h2>VERSION</h2>
<p>version 0.2311</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::Temp qw/ tempfile tempdir /;
  $fh = tempfile();
  ($fh, $filename) = tempfile();
  ($fh, $filename) = tempfile( $template, DIR =&gt; $dir);
  ($fh, $filename) = tempfile( $template, SUFFIX =&gt; '.dat');
  ($fh, $filename) = tempfile( $template, TMPDIR =&gt; 1 );
  binmode( $fh, ":utf8" );
  $dir = tempdir( CLEANUP =&gt; 1 );
  ($fh, $filename) = tempfile( DIR =&gt; $dir );</code></pre><p>Object interface:</p><pre><code>  require File::Temp;
  use File::Temp ();
  use File::Temp qw/ :seekable /;
  $fh = File::Temp-&gt;new();
  $fname = $fh-&gt;filename;
  $fh = File::Temp-&gt;new(TEMPLATE =&gt; $template);
  $fname = $fh-&gt;filename;
  $tmp = File::Temp-&gt;new( UNLINK =&gt; 0, SUFFIX =&gt; '.dat' );
  print $tmp "Some data\n";
  print "Filename is $tmp\n";
  $tmp-&gt;seek( 0, SEEK_END );
  $dir = File::Temp-&gt;newdir(); # CLEANUP =&gt; 1 by default</code></pre><p>The following interfaces are provided for compatibility with existing APIs. They should not be used in new code.</p><p>MkTemp family:</p><pre><code>  use File::Temp qw/ :mktemp  /;
  ($fh, $file) = mkstemp( "tmpfileXXXXX" );
  ($fh, $file) = mkstemps( "tmpfileXXXXXX", $suffix);
  $tmpdir = mkdtemp( $template );
  $unopened_file = mktemp( $template );</code></pre><p>POSIX functions:</p><pre><code>  use File::Temp qw/ :POSIX /;
  $file = tmpnam();
  $fh = tmpfile();
  ($fh, $file) = tmpnam();</code></pre><p>Compatibility functions:</p><pre><code>  $unopened_file = File::Temp::tempnam( $dir, $pfx );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;File::Temp&quot; can be used to create and open temporary files in a safe way. There is both a function interface and an object-oriented interface. The File::Temp constructor or the <b>tempfile()</b> function can be used to return the name and the open filehandle of a temporary file. The <b>tempdir()</b> function can be used to create a temporary directory.</p>
<p>The security aspect of temporary file creation is emphasized such that a filehandle and filename are returned together. This helps guarantee that a race condition can not occur where the temporary file is created by another process between checking for the existence of the file and its opening. Additional security levels are provided to check, for example, that the sticky bit is set on world writable directories. See &quot;safe_level&quot; for more information.</p>
<p>For compatibility with popular C library functions, Perl implementations of the <b>mkstemp()</b> family of functions are provided. These are, <b>mkstemp()</b>, <b>mkstemps()</b>, <b>mkdtemp()</b> and <b>mktemp()</b>.</p>
<p>Additionally, implementations of the standard POSIX <b>tmpnam()</b> and <b>tmpfile()</b> functions are provided if required.</p>
<p>Implementations of <b>mktemp()</b>, <b>tmpnam()</b>, and <b>tempnam()</b> are provided, but should be used with caution since they return only a filename that was valid when function was called, so cannot guarantee that the file will not exist by the time the caller opens the filename.</p>
<p>Filehandles returned by these functions support the seekable methods.</p> <h2>OBJECT-ORIENTED INTERFACE</h2>
<p>This is the primary interface for interacting with &quot;File::Temp&quot;. Using the OO interface a temporary file can be created when the object is constructed and the file can be removed when the object is no longer required.</p>
<p>Note that there is no method to obtain the filehandle from the &quot;File::Temp&quot; object. The object itself acts as a filehandle. The object isa &quot;IO::Handle&quot; and isa &quot;IO::Seekable&quot; so all those methods are available.</p>
<p>Also, the object is configured such that it stringifies to the name of the temporary file and so can be compared to a filename directly. It numifies to the &quot;refaddr&quot; the same as other handles and so can be compared to other handles with &quot;==&quot;.</p>

<pre>    $fh eq $filename       # as a string
    $fh != \*STDOUT        # as a number
</pre>
<p>Available since 0.14.</p>
<dl> 
<dt><b>new</b></dt> 
<dd>Create a temporary file object.  <pre>  my $tmp = File::Temp-&gt;new();
    </pre> <p>by default the object is constructed as if &quot;tempfile&quot; was called without options, but with the additional behaviour that the temporary file is removed by the object destructor if UNLINK is set to true (the default).</p> <p>Supported arguments are the same as for &quot;tempfile&quot;: UNLINK (defaulting to true), DIR, EXLOCK, PERMS and SUFFIX. Additionally, the filename template is specified using the TEMPLATE option. The OPEN option is not supported (the file is always opened).</p>  <pre> $tmp = File::Temp-&gt;new( TEMPLATE =&gt; 'tempXXXXX',
                        DIR =&gt; 'mydir',
                        SUFFIX =&gt; '.dat');
    </pre> <p>Arguments are case insensitive.</p> <p>Can call <b>croak()</b> if an error occurs.</p> <p>Available since 0.14.</p> <p>TEMPLATE available since 0.23</p> </dd> 
<dt><b>newdir</b></dt> 
<dd>Create a temporary directory using an object oriented interface.  <pre>  $dir = File::Temp-&gt;newdir();
    </pre> <p>By default the directory is deleted when the object goes out of scope.</p> <p>Supports the same options as the &quot;tempdir&quot; function. Note that directories created with this method default to CLEANUP =&gt; 1.</p>  <pre>  $dir = File::Temp-&gt;newdir( $template, %options );
    </pre> <p>A template may be specified either with a leading template or with a TEMPLATE argument.</p> <p>Available since 0.19.</p> <p>TEMPLATE available since 0.23.</p> </dd> 
<dt><b>filename</b></dt> 
<dd>Return the name of the temporary file associated with this object (if the object was created using the &quot;new&quot; constructor).  <pre>  $filename = $tmp-&gt;filename;
    </pre> <p>This method is called automatically when the object is used as a string.</p> <p>Current API available since 0.14</p> </dd> 
<dt><b>dirname</b></dt> 
<dd>Return the name of the temporary directory associated with this object (if the object was created using the &quot;newdir&quot; constructor).  <pre>  $dirname = $tmpdir-&gt;dirname;
    </pre> <p>This method is called automatically when the object is used in string context.</p> </dd> 
<dt><b>unlink_on_destroy</b></dt> 
<dd>Control whether the file is unlinked when the object goes out of scope. The file is removed if this value is true and $KEEP_ALL is not.  <pre> $fh-&gt;unlink_on_destroy( 1 );
    </pre> <p>Default is for the file to be removed.</p> <p>Current API available since 0.15</p> </dd> 
<dt><b>DESTROY</b></dt> 
<dd>When the object goes out of scope, the destructor is called. This destructor will attempt to unlink the file (using unlink1) if the constructor was called with UNLINK set to 1 (the default state if UNLINK is not specified). <p>No error is given if the unlink fails.</p> <p>If the object has been passed to a child process during a fork, the file will be deleted when the object goes out of scope in the parent.</p> <p>For a temporary directory object the directory will be removed unless the CLEANUP argument was used in the constructor (and set to false) or &quot;unlink_on_destroy&quot; was modified after creation. Note that if a temp directory is your current directory, it cannot be removed - a warning will be given in this case. chdir() out of the directory before letting the object go out of scope.</p> <p>If the global variable $KEEP_ALL is true, the file or directory will not be removed.</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>This section describes the recommended interface for generating temporary files and directories.</p>
<dl> 
<dt><b>tempfile</b></dt> 
<dd>This is the basic function to generate temporary files. The behaviour of the file can be changed using various options:  <pre>  $fh = tempfile();
  ($fh, $filename) = tempfile();
    </pre> <p>Create a temporary file in the directory specified for temporary files, as specified by the <b>tmpdir()</b> function in File::Spec.</p>  <pre>  ($fh, $filename) = tempfile($template);
    </pre> <p>Create a temporary file in the current directory using the supplied template. Trailing `X' characters are replaced with random letters to generate the filename. At least four `X' characters must be present at the end of the template.</p>  <pre>  ($fh, $filename) = tempfile($template, SUFFIX =&gt; $suffix)
    </pre> <p>Same as previously, except that a suffix is added to the template after the `X' translation. Useful for ensuring that a temporary filename has a particular extension when needed by other applications. But see the WARNING at the end.</p>  <pre>  ($fh, $filename) = tempfile($template, DIR =&gt; $dir);
    </pre> <p>Translates the template as before except that a directory name is specified.</p>  <pre>  ($fh, $filename) = tempfile($template, TMPDIR =&gt; 1);
    </pre> <p>Equivalent to specifying a DIR of &quot;File::Spec-&gt;tmpdir&quot;, writing the file into the same temporary directory as would be used if no template was specified at all.</p>  <pre>  ($fh, $filename) = tempfile($template, UNLINK =&gt; 1);
    </pre> <p>Return the filename and filehandle as before except that the file is automatically removed when the program exits (dependent on $KEEP_ALL). Default is for the file to be removed if a file handle is requested and to be kept if the filename is requested. In a scalar context (where no filename is returned) the file is always deleted either (depending on the operating system) on exit or when it is closed (unless $KEEP_ALL is true when the temp file is created).</p> <p>Use the object-oriented interface if fine-grained control of when a file is removed is required.</p> <p>If the template is not specified, a template is always automatically generated. This temporary file is placed in <b>tmpdir()</b> (File::Spec) unless a directory is specified explicitly with the DIR option.</p>  <pre>  $fh = tempfile( DIR =&gt; $dir );
    </pre> <p>If called in scalar context, only the filehandle is returned and the file will automatically be deleted when closed on operating systems that support this (see the description of <b>tmpfile()</b> elsewhere in this document). This is the preferred mode of operation, as if you only have a filehandle, you can never create a race condition by fumbling with the filename. On systems that can not unlink an open file or can not mark a file as temporary when it is opened (for example, Windows NT uses the &quot;O_TEMPORARY&quot; flag) the file is marked for deletion when the program ends (equivalent to setting UNLINK to 1). The &quot;UNLINK&quot; flag is ignored if present.</p>  <pre>  (undef, $filename) = tempfile($template, OPEN =&gt; 0);
    </pre> <p>This will return the filename based on the template but will not open this file. Cannot be used in conjunction with UNLINK set to true. Default is to always open the file to protect from possible race conditions. A warning is issued if warnings are turned on. Consider using the <b>tmpnam()</b> and <b>mktemp()</b> functions described elsewhere in this document if opening the file is not required.</p> <p>To open the temporary filehandle with O_EXLOCK (open with exclusive file lock) use &quot;EXLOCK=&gt;1&quot;. This is supported only by some operating systems (most notably BSD derived systems). By default EXLOCK will be false. Former &quot;File::Temp&quot; versions set EXLOCK to true, so to be sure to get an unlocked filehandle also with older versions, explicitly set &quot;EXLOCK=&gt;0&quot;.</p>  <pre>  ($fh, $filename) = tempfile($template, EXLOCK =&gt; 1);
    </pre> <p>By default, the temp file is created with 0600 file permissions. Use &quot;PERMS&quot; to change this:</p>  <pre>  ($fh, $filename) = tempfile($template, PERMS =&gt; 0666);
    </pre> <p>Options can be combined as required.</p> <p>Will <b>croak()</b> if there is an error.</p> <p>Available since 0.05.</p> <p>UNLINK flag available since 0.10.</p> <p>TMPDIR flag available since 0.19.</p> <p>EXLOCK flag available since 0.19.</p> <p>PERMS flag available since 0.2310.</p> </dd> 
<dt><b>tempdir</b></dt> 
<dd>This is the recommended interface for creation of temporary directories. By default the directory will not be removed on exit (that is, it won't be temporary; this behaviour can not be changed because of issues with backwards compatibility). To enable removal either use the CLEANUP option which will trigger removal on program exit, or consider using the &quot;newdir&quot; method in the object interface which will allow the directory to be cleaned up when the object goes out of scope. <p>The behaviour of the function depends on the arguments:</p>  <pre>  $tempdir = tempdir();
    </pre> <p>Create a directory in <b>tmpdir()</b> (see File::Spec).</p>  <pre>  $tempdir = tempdir( $template );
    </pre> <p>Create a directory from the supplied template. This template is similar to that described for <b>tempfile()</b>. `X' characters at the end of the template are replaced with random letters to construct the directory name. At least four `X' characters must be in the template.</p>  <pre>  $tempdir = tempdir ( DIR =&gt; $dir );
    </pre> <p>Specifies the directory to use for the temporary directory. The temporary directory name is derived from an internal template.</p>  <pre>  $tempdir = tempdir ( $template, DIR =&gt; $dir );
    </pre> <p>Prepend the supplied directory name to the template. The template should not include parent directory specifications itself. Any parent directory specifications are removed from the template before prepending the supplied directory.</p>  <pre>  $tempdir = tempdir ( $template, TMPDIR =&gt; 1 );
    </pre> <p>Using the supplied template, create the temporary directory in a standard location for temporary files. Equivalent to doing</p>  <pre>  $tempdir = tempdir ( $template, DIR =&gt; File::Spec-&gt;tmpdir);
    </pre> <p>but shorter. Parent directory specifications are stripped from the template itself. The &quot;TMPDIR&quot; option is ignored if &quot;DIR&quot; is set explicitly. Additionally, &quot;TMPDIR&quot; is implied if neither a template nor a directory are supplied.</p>  <pre>  $tempdir = tempdir( $template, CLEANUP =&gt; 1);
    </pre> <p>Create a temporary directory using the supplied template, but attempt to remove it (and all files inside it) when the program exits. Note that an attempt will be made to remove all files from the directory even if they were not created by this module (otherwise why ask to clean it up?). The directory removal is made with the <b>rmtree()</b> function from the File::Path module. Of course, if the template is not specified, the temporary directory will be created in <b>tmpdir()</b> and will also be removed at program exit.</p> <p>Will <b>croak()</b> if there is an error.</p> <p>Current API available since 0.05.</p> </dd>
</dl> <h2>MKTEMP FUNCTIONS</h2>
<p>The following functions are Perl implementations of the <b>mktemp()</b> family of temp file generation system calls.</p>
<dl> 
<dt><b>mkstemp</b></dt> 
<dd>Given a template, returns a filehandle to the temporary file and the name of the file.  <pre>  ($fh, $name) = mkstemp( $template );
    </pre> <p>In scalar context, just the filehandle is returned.</p> <p>The template may be any filename with some number of X's appended to it, for example <i>/tmp/temp.XXXX</i>. The trailing X's are replaced with unique alphanumeric combinations.</p> <p>Will <b>croak()</b> if there is an error.</p> <p>Current API available since 0.05.</p> </dd> 
<dt><b>mkstemps</b></dt> 
<dd>Similar to <b>mkstemp()</b>, except that an extra argument can be supplied with a suffix to be appended to the template.  <pre>  ($fh, $name) = mkstemps( $template, $suffix );
    </pre> <p>For example a template of &quot;testXXXXXX&quot; and suffix of &quot;.dat&quot; would generate a file similar to <i>testhGji_w.dat</i>.</p> <p>Returns just the filehandle alone when called in scalar context.</p> <p>Will <b>croak()</b> if there is an error.</p> <p>Current API available since 0.05.</p> </dd> 
<dt><b>mkdtemp</b></dt> 
<dd>Create a directory from a template. The template must end in X's that are replaced by the routine.  <pre>  $tmpdir_name = mkdtemp($template);
    </pre> <p>Returns the name of the temporary directory created.</p> <p>Directory must be removed by the caller.</p> <p>Will <b>croak()</b> if there is an error.</p> <p>Current API available since 0.05.</p> </dd> 
<dt><b>mktemp</b></dt> 
<dd>Returns a valid temporary filename but does not guarantee that the file will not be opened by someone else.  <pre>  $unopened_file = mktemp($template);
    </pre> <p>Template is the same as that required by <b>mkstemp()</b>.</p> <p>Will <b>croak()</b> if there is an error.</p> <p>Current API available since 0.05.</p> </dd>
</dl> <h2>POSIX FUNCTIONS</h2>
<p>This section describes the re-implementation of the <b>tmpnam()</b> and <b>tmpfile()</b> functions described in POSIX using the <b>mkstemp()</b> from this module.</p>
<p>Unlike the POSIX implementations, the directory used for the temporary file is not specified in a system include file (&quot;P_tmpdir&quot;) but simply depends on the choice of <b>tmpdir()</b> returned by File::Spec. On some implementations this location can be set using the &quot;TMPDIR&quot; environment variable, which may not be secure. If this is a problem, simply use <b>mkstemp()</b> and specify a template.</p>
<dl> 
<dt><b>tmpnam</b></dt> 
<dd>When called in scalar context, returns the full name (including path) of a temporary file (uses <b>mktemp()</b>). The only check is that the file does not already exist, but there is no guarantee that that condition will continue to apply.  <pre>  $file = tmpnam();
    </pre> <p>When called in list context, a filehandle to the open file and a filename are returned. This is achieved by calling <b>mkstemp()</b> after constructing a suitable template.</p>  <pre>  ($fh, $file) = tmpnam();
    </pre> <p>If possible, this form should be used to prevent possible race conditions.</p> <p>See &quot;tmpdir&quot; in File::Spec for information on the choice of temporary directory for a particular operating system.</p> <p>Will <b>croak()</b> if there is an error.</p> <p>Current API available since 0.05.</p> </dd> 
<dt><b>tmpfile</b></dt> 
<dd>Returns the filehandle of a temporary file.  <pre>  $fh = tmpfile();
    </pre> <p>The file is removed when the filehandle is closed or when the program exits. No access to the filename is provided.</p> <p>If the temporary file can not be created undef is returned. Currently this command will probably not work when the temporary directory is on an NFS file system.</p> <p>Will <b>croak()</b> if there is an error.</p> <p>Available since 0.05.</p> <p>Returning undef if unable to create file added in 0.12.</p> </dd>
</dl> <h2>ADDITIONAL FUNCTIONS</h2>
<p>These functions are provided for backwards compatibility with common tempfile generation C library functions.</p>
<p>They are not exported and must be addressed using the full package name.</p>
<dl> 
<dt><b>tempnam</b></dt> 
<dd>Return the name of a temporary file in the specified directory using a prefix. The file is guaranteed not to exist at the time the function was called, but such guarantees are good for one clock tick only. Always use the proper form of &quot;sysopen&quot; with &quot;O_CREAT | O_EXCL&quot; if you must open such a filename.  <pre>  $filename = File::Temp::tempnam( $dir, $prefix );
    </pre> <p>Equivalent to running <b>mktemp()</b> with $dir/$prefixXXXXXXXX (using unix file convention as an example)</p> <p>Because this function uses <b>mktemp()</b>, it can suffer from race conditions.</p> <p>Will <b>croak()</b> if there is an error.</p> <p>Current API available since 0.05.</p> </dd>
</dl> <h2>UTILITY FUNCTIONS</h2>
<p>Useful functions for dealing with the filehandle and filename.</p>
<dl> 
<dt><b>unlink0</b></dt> 
<dd>Given an open filehandle and the associated filename, make a safe unlink. This is achieved by first checking that the filename and filehandle initially point to the same file and that the number of links to the file is 1 (all fields returned by <b>stat()</b> are compared). Then the filename is unlinked and the filehandle checked once again to verify that the number of links on that file is now 0. This is the closest you can come to making sure that the filename unlinked was the same as the file whose descriptor you hold.  <pre>  unlink0($fh, $path)
     or die &quot;Error unlinking file $path safely&quot;;
    </pre> <p>Returns false on error but <b>croaks()</b> if there is a security anomaly. The filehandle is not closed since on some occasions this is not required.</p> <p>On some platforms, for example Windows NT, it is not possible to unlink an open file (the file must be closed first). On those platforms, the actual unlinking is deferred until the program ends and good status is returned. A check is still performed to make sure that the filehandle and filename are pointing to the same thing (but not at the time the end block is executed since the deferred removal may not have access to the filehandle).</p> <p>Additionally, on Windows NT not all the fields returned by <b>stat()</b> can be compared. For example, the &quot;dev&quot; and &quot;rdev&quot; fields seem to be different. Also, it seems that the size of the file returned by <b>stat()</b> does not always agree, with stat(FH) being more accurate than stat(filename), presumably because of caching issues even when using autoflush (this is usually overcome by waiting a while after writing to the tempfile before attempting to &quot;unlink0&quot; it).</p> <p>Finally, on NFS file systems the link count of the file handle does not always go to zero immediately after unlinking. Currently, this command is expected to fail on NFS disks.</p> <p>This function is disabled if the global variable $KEEP_ALL is true and an unlink on open file is supported. If the unlink is to be deferred to the END block, the file is still registered for removal.</p> <p>This function should not be called if you are using the object oriented interface since the it will interfere with the object destructor deleting the file.</p> <p>Available Since 0.05.</p> <p>If can not unlink open file, defer removal until later available since 0.06.</p> </dd> 
<dt><b>cmpstat</b></dt> 
<dd>Compare &quot;stat&quot; of filehandle with &quot;stat&quot; of provided filename. This can be used to check that the filename and filehandle initially point to the same file and that the number of links to the file is 1 (all fields returned by <b>stat()</b> are compared).  <pre>  cmpstat($fh, $path)
     or die &quot;Error comparing handle with file&quot;;
    </pre> <p>Returns false if the stat information differs or if the link count is greater than 1. Calls croak if there is a security anomaly.</p> <p>On certain platforms, for example Windows, not all the fields returned by <b>stat()</b> can be compared. For example, the &quot;dev&quot; and &quot;rdev&quot; fields seem to be different in Windows. Also, it seems that the size of the file returned by <b>stat()</b> does not always agree, with stat(FH) being more accurate than stat(filename), presumably because of caching issues even when using autoflush (this is usually overcome by waiting a while after writing to the tempfile before attempting to &quot;unlink0&quot; it).</p> <p>Not exported by default.</p> <p>Current API available since 0.14.</p> </dd> 
<dt><b>unlink1</b></dt> 
<dd>Similar to &quot;unlink0&quot; except after file comparison using cmpstat, the filehandle is closed prior to attempting to unlink the file. This allows the file to be removed without using an END block, but does mean that the post-unlink comparison of the filehandle state provided by &quot;unlink0&quot; is not available.  <pre>  unlink1($fh, $path)
     or die &quot;Error closing and unlinking file&quot;;
    </pre> <p>Usually called from the object destructor when using the OO interface.</p> <p>Not exported by default.</p> <p>This function is disabled if the global variable $KEEP_ALL is true.</p> <p>Can call <b>croak()</b> if there is a security anomaly during the <b>stat()</b> comparison.</p> <p>Current API available since 0.14.</p> </dd> 
<dt><b>cleanup</b></dt> 
<dd>Calling this function will cause any temp files or temp directories that are registered for removal to be removed. This happens automatically when the process exits but can be triggered manually if the caller is sure that none of the temp files are required. This method can be registered as an Apache callback. <p>Note that if a temp directory is your current directory, it cannot be removed. chdir() out of the directory first before calling cleanup(). (For the cleanup at program exit when the CLEANUP flag is set, this happens automatically.)</p> <p>On OSes where temp files are automatically removed when the temp file is closed, calling this function will have no effect other than to remove temporary directories (which may include temporary files).</p>  <pre>  File::Temp::cleanup();
    </pre> <p>Not exported by default.</p> <p>Current API available since 0.15.</p> </dd>
</dl> <h2>PACKAGE VARIABLES</h2>
<p>These functions control the global state of the package.</p>
<dl> 
<dt><b>safe_level</b></dt> 
<dd>Controls the lengths to which the module will go to check the safety of the temporary file or directory before proceeding. Options are:</dd>
</dl> <dl> 
<dt>STANDARD</dt> 
<dd>Do the basic security measures to ensure the directory exists and is writable, that temporary files are opened only if they do not already exist, and that possible race conditions are avoided. Finally the unlink0 function is used to remove files safely.</dd> 
<dt>MEDIUM</dt> 
<dd>In addition to the STANDARD security, the output directory is checked to make sure that it is owned either by root or the user running the program. If the directory is writable by group or by other, it is then checked to make sure that the sticky bit is set. <p>Will not work on platforms that do not support the &quot;-k&quot; test for sticky bit.</p> </dd> 
<dt>HIGH</dt> 
<dd>In addition to the MEDIUM security checks, also check for the possibility of ``<b>chown()</b> giveaway'' using the POSIX <b>sysconf()</b> function. If this is a possibility, each directory in the path is checked in turn for safeness, recursively walking back to the root directory. <p>For platforms that do not support the POSIX &quot;_PC_CHOWN_RESTRICTED&quot; symbol (for example, Windows NT) it is assumed that ``<b>chown()</b> giveaway'' is possible and the recursive test is performed.</p> </dd>
</dl> <p>The level can be changed as follows:</p>

<pre>  File::Temp-&gt;safe_level( File::Temp::HIGH );
</pre>
<p>The level constants are not exported by the module.</p>
<p>Currently, you must be running at least perl v5.6.0 in order to run with MEDIUM or HIGH security. This is simply because the safety tests use functions from Fcntl that are not available in older versions of perl. The problem is that the version number for Fcntl is the same in perl 5.6.0 and in 5.005_03 even though they are different versions.</p>
<p>On systems that do not support the HIGH or MEDIUM safety levels (for example Win NT or OS/2) any attempt to change the level will be ignored. The decision to ignore rather than raise an exception allows portable programs to be written with high security in mind for the systems that can support this without those programs failing on systems where the extra tests are irrelevant.</p>
<p>If you really need to see whether the change has been accepted simply examine the return value of &quot;safe_level&quot;.</p>

<pre>  $newlevel = File::Temp-&gt;safe_level( File::Temp::HIGH );
  die &quot;Could not change to high security&quot;
      if $newlevel != File::Temp::HIGH;
</pre>
<p>Available since 0.05.</p> <dl> 
<dt>TopSystemUID</dt> 
<dd>This is the highest UID on the current system that refers to a root UID. This is used to make sure that the temporary directory is owned by a system UID (&quot;root&quot;, &quot;bin&quot;, &quot;sys&quot; etc) rather than simply by root. <p>This is required since on many unix systems &quot;/tmp&quot; is not owned by root.</p> <p>Default is to assume that any UID less than or equal to 10 is a root UID.</p>  <pre>  File::Temp-&gt;top_system_uid(10);
  my $topid = File::Temp-&gt;top_system_uid;
    </pre> <p>This value can be adjusted to reduce security checking if required. The value is only relevant when &quot;safe_level&quot; is set to MEDIUM or higher.</p> <p>Available since 0.05.</p> </dd> 
<dt><b>$KEEP_ALL</b><b></b></dt> 
<dd>Controls whether temporary files and directories should be retained regardless of any instructions in the program to remove them automatically. This is useful for debugging but should not be used in production code.  <pre>  $File::Temp::KEEP_ALL = 1;
    </pre> <p>Default is for files to be removed as requested by the caller.</p> <p>In some cases, files will only be retained if this variable is true when the file is created. This means that you can not create a temporary file, set this variable and expect the temp file to still be around when the program exits.</p> </dd> 
<dt><b>$DEBUG</b><b></b></dt> 
<dd>Controls whether debugging messages should be enabled.  <pre>  $File::Temp::DEBUG = 1;
    </pre> <p>Default is for debugging mode to be disabled.</p> <p>Available since 0.15.</p> </dd>
</dl> <h2>WARNING</h2>
<p>For maximum security, endeavour always to avoid ever looking at, touching, or even imputing the existence of the filename. You do not know that that filename is connected to the same file as the handle you have, and attempts to check this can only trigger more race conditions. It's far more secure to use the filehandle alone and dispense with the filename altogether.</p>
<p>If you need to pass the handle to something that expects a filename then on a unix system you can use &quot;&quot;/dev/fd/&quot; . fileno($fh)&quot; for arbitrary programs. Perl code that uses the 2-argument version of &quot;open&quot; can be passed &quot;&quot;+&lt;=&amp;&quot; . fileno($fh)&quot;. Otherwise you will need to pass the filename. You will have to clear the close-on-exec bit on that file descriptor before passing it to another process.</p>

<pre>    use Fcntl qw/F_SETFD F_GETFD/;
    fcntl($tmpfh, F_SETFD, 0)
        or die &quot;Can't clear close-on-exec flag on temp fh: $!\n&quot;;
</pre> <h3>Temporary files and NFS</h3>
<p>Some problems are associated with using temporary files that reside on NFS file systems and it is recommended that a local filesystem is used whenever possible. Some of the security tests will most probably fail when the temp file is not local. Additionally, be aware that the performance of I/O operations over NFS will not be as good as for a local disk.</p> <h3>Forking</h3>
<p>In some cases files created by File::Temp are removed from within an END block. Since END blocks are triggered when a child process exits (unless POSIX::_exit() is used by the child) File::Temp takes care to only remove those temp files created by a particular process ID. This means that a child will not attempt to remove temp files created by the parent process.</p>
<p>If you are forking many processes in parallel that are all creating temporary files, you may need to reset the random number seed using srand(EXPR) in each child else all the children will attempt to walk through the same set of random file names and may well cause themselves to give up if they exceed the number of retry attempts.</p> <h3>Directory removal</h3>
<p>Note that if you have chdir'ed into the temporary directory and it is subsequently cleaned up (either in the END block or as part of object destruction), then you will get a warning from <b>File::Path::rmtree()</b>.</p> <h3>Taint mode</h3>
<p>If you need to run code under taint mode, updating to the latest File::Spec is highly recommended. On Windows, if the directory given by File::Spec::tmpdir isn't writable, File::Temp will attempt to fallback to the user's local application data directory or croak with an error.</p> <h3>BINMODE</h3>
<p>The file returned by File::Temp will have been opened in binary mode if such a mode is available. If that is not correct, use the binmode() function to change the mode of the filehandle.</p>
<p>Note that you can modify the encoding of a file opened by File::Temp also by using binmode().</p> <h2>HISTORY</h2>
<p>Originally began life in May 1999 as an XS interface to the system <b>mkstemp()</b> function. In March 2000, the OpenBSD <b>mkstemp()</b> code was translated to Perl for total control of the code's security checking, to ensure the presence of the function regardless of operating system and to help with portability. The module was shipped as a standard part of perl from v5.6.1.</p>
<p>Thanks to Tom Christiansen for suggesting that this module should be written and providing ideas for code improvements and security enhancements.</p> <h2>SEE ALSO</h2>
<p>&quot;tmpnam&quot; in POSIX, &quot;tmpfile&quot; in POSIX, File::Spec, File::Path</p>
<p>See IO::File and File::MkTemp, Apache::TempFile for different implementations of temporary file handling.</p>
<p>See File::Tempdir for an alternative object-oriented wrapper for the &quot;tempdir&quot; function.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=File-Temp&gt; (or bug-File-Temp@rt.cpan.org &lt;mailto:bug-File-Temp@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/cpan-workers.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#toolchain&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#toolchain&gt;.</p> <h2>AUTHOR</h2>
<p>Tim Jenness &lt;tjenness@cpan.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Tim Jenness &lt;t.jenness@jach.hawaii.edu&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Slaven Rezic &lt;srezic@cpan.org&gt;</li> <li>mohawk2 &lt;mohawk2@users.noreply.github.com&gt;</li> <li>Roy Ivy III &lt;rivy.dev@gmail.com&gt;</li> <li>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</li> <li>Olivier Mengué &lt;dolmen@cpan.org&gt;</li> <li>Peter John Acklam &lt;pjacklam@online.no&gt;</li> <li>Tim Gim Yee &lt;tim.gim.yee@gmail.com&gt;</li> <li>Nicolas R &lt;atoomic@cpan.org&gt;</li> <li>Brian Mowrey &lt;brian@drlabs.org&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Ed Avis &lt;eda@linux01.wcl.local&gt;</li> <li>Guillem Jover &lt;guillem@hadrons.org&gt;</li> <li>James E. Keenan &lt;jkeen@verizon.net&gt;</li> <li>Kevin Ryde &lt;user42@zip.com.au&gt;</li> <li>Ben Tilly &lt;btilly@gmail.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2020 by Tim Jenness and the UK Particle Physics and Astronomy Research Council.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
