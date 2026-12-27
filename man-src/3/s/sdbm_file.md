---
title: "SDBM_File(3)"
name: "sdbm_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sdbm_file/"
description: "SDBM_File – Tied access to sdbm files"
---

<p>SDBM_File – Tied access to sdbm files</p> <h2>SYNOPSIS</h2>
<pre><code> use Fcntl;   # For O_RDWR, O_CREAT, etc.
 use SDBM_File;
 tie(%h, 'SDBM_File', 'filename', O_RDWR|O_CREAT, 0666)
   or die "Couldn't tie SDBM file 'filename': $!; aborting";
 # Now read and change the hash
 $h{newkey} = newvalue;
 print $h{oldkey}; 
 ...
 untie %h;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;SDBM_File&quot; establishes a connection between a Perl hash variable and a file in SDBM_File format. You can manipulate the data in the file just as if it were in a Perl hash, but when your program exits, the data will remain in the file, to be used the next time your program runs.</p> <h3>Tie</h3>
<p>Use &quot;SDBM_File&quot; with the Perl built-in &quot;tie&quot; function to establish the connection between the variable and the file.</p>

<pre>    tie %hash, 'SDBM_File', $basename, $modeflags, $perms;
    tie %hash, 'SDBM_File', $dirfile,  $modeflags, $perms, $pagfilename;
</pre>
<p>$basename is the base filename for the database. The database is two files with &quot;.dir&quot; and &quot;.pag&quot; extensions appended to $basename,</p>

<pre>    $basename.dir     (or .sdbm_dir on VMS, per DIRFEXT constant)
    $basename.pag
</pre>
<p>The two filenames can also be given separately in full as $dirfile and $pagfilename. This suits for two files without &quot;.dir&quot; and &quot;.pag&quot; extensions, perhaps for example two files from File::Temp.</p>
<p>$modeflags can be the following constants from the &quot;Fcntl&quot; module (in the style of the <b><a href="/docs/linux/man/2-open/">open</a></b>(2) system call),</p>

<pre>    O_RDONLY          read-only access
    O_WRONLY          write-only access
    O_RDWR            read and write access
</pre>
<p>If you want to create the file if it does not already exist then bitwise-OR (&quot;|&quot;) &quot;O_CREAT&quot; too. If you omit &quot;O_CREAT&quot; and the database does not already exist then the &quot;tie&quot; call will fail.</p>

<pre>    O_CREAT           create database if doesn't already exist
</pre>
<p>$perms is the file permissions bits to use if new database files are created. This parameter is mandatory even when not creating a new database. The permissions will be reduced by the user's umask so the usual value here would be 0666, or if some very private data then 0600. (See &quot;umask&quot; in perlfunc.)</p> <h2>EXPORTS</h2>
<p>SDBM_File optionally exports the following constants:</p>
<ul> <li>&quot;PAGFEXT&quot; - the extension used for the page file, usually &quot;.pag&quot;.</li> <li>&quot;DIRFEXT&quot; - the extension used for the directory file, &quot;.dir&quot; everywhere but VMS, where it is &quot;.sdbm_dir&quot;.</li> <li>&quot;PAIRMAX&quot; - the maximum size of a stored hash entry, including the length of both the key and value.</li>
</ul>
<p>These constants can also be used with fully qualified names, eg. &quot;SDBM_File::PAGFEXT&quot;.</p> <h2>DIAGNOSTICS</h2>
<p>On failure, the &quot;tie&quot; call returns an undefined value and probably sets $! to contain the reason the file could not be tied.</p> <h3>&quot;sdbm store returned -1, errno 22, key &quot;...&quot; at ...&quot;</h3>
<p>This warning is emitted when you try to store a key or a value that is too long. It means that the change was not recorded in the database. See BUGS AND WARNINGS below.</p> <h2>SECURITY WARNING</h2>
<p><b>Do not accept SDBM files from untrusted sources!</b></p>
<p>The sdbm file format was designed for speed and convenience, not for portability or security. A maliciously crafted file might cause perl to crash or even expose a security vulnerability.</p> <h2>BUGS AND WARNINGS</h2>
<p>There are a number of limits on the size of the data that you can store in the SDBM file. The most important is that the length of a key, plus the length of its associated value, may not exceed 1008 bytes.</p>
<p>See &quot;tie&quot; in perlfunc, perldbmfilter, Fcntl</p>
