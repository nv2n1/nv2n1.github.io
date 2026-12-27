---
title: "ODBM_File(3)"
name: "odbm_file"
section: "3"
letter: "o"
url: "/docs/linux/man/3-odbm_file/"
description: "ODBM_File – Tied access to odbm files"
---

<p>ODBM_File – Tied access to odbm files</p> <h2>SYNOPSIS</h2>
<pre><code> use Fcntl;   # For O_RDWR, O_CREAT, etc.
 use ODBM_File;
 tie(%h, 'ODBM_File', 'filename.dbmx', O_RDWR|O_CREAT, 0640)
   or die "Couldn't tie ODBM file 'filename.dbmx': $!; aborting";
 # Now read and change the hash
 $h{newkey} = newvalue;
 print $h{oldkey};
 ...
 untie %h;</code></pre><h2>DESCRIPTION</h2>
<p>&quot;ODBM_File&quot; establishes a connection between a Perl hash variable and a file in ODBM_File format;. You can manipulate the data in the file just as if it were in a Perl hash, but when your program exits, the data will remain in the file, to be used the next time your program runs.</p>
<p>Use &quot;ODBM_File&quot; with the Perl built-in &quot;tie&quot; function to establish the connection between the variable and the file. The arguments to &quot;tie&quot; should be:</p>
<dl> 
<dt>1.</dt> 
<dd>The hash variable you want to tie.</dd> 
<dt>2.</dt> 
<dd>The string &quot;ODBM_File&quot;. (Ths tells Perl to use the &quot;ODBM_File&quot; package to perform the functions of the hash.)</dd> 
<dt>3.</dt> 
<dd>The name of the file you want to tie to the hash.</dd> 
<dt>4.</dt> 
<dd>Flags. Use one of:</dd>
</dl> <dl> 
<dt>&quot;O_RDONLY&quot;</dt> 
<dd>Read-only access to the data in the file.</dd> 
<dt>&quot;O_WRONLY&quot;</dt> 
<dd>Write-only access to the data in the file.</dd> 
<dt>&quot;O_RDWR&quot;</dt> 
<dd>Both read and write access.</dd>
</dl> <p>If you want to create the file if it does not exist, add &quot;O_CREAT&quot; to any of these, as in the example. If you omit &quot;O_CREAT&quot; and the file does not already exist, the &quot;tie&quot; call will fail.</p> <dl> 
<dt>5.</dt> 
<dd>The default permissions to use if a new file is created. The actual permissions will be modified by the user's umask, so you should probably use 0666 here. (See &quot;umask&quot; in perlfunc.)</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>On failure, the &quot;tie&quot; call returns an undefined value and probably sets $! to contain the reason the file could not be tied.</p> <h3>&quot;odbm store returned -1, errno 22, key &quot;...&quot; at ...&quot;</h3>
<p>This warning is emitted when you try to store a key or a value that is too long. It means that the change was not recorded in the database. See BUGS AND WARNINGS below.</p> <h2>SECURITY AND PORTABILITY</h2>
<p><b>Do not accept ODBM files from untrusted sources.</b></p>
<p>On modern Linux systems these are typically GDBM files, which are not portable across platforms.</p>
<p>The GDBM documentation doesn't imply that files from untrusted sources can be safely used with &quot;libgdbm&quot;.</p>
<p>Systems that don't use GDBM compatibility for old dbm support will be using a platform specific library, possibly inherited from BSD systems, where it may or may not be safe to use an untrusted file.</p>
<p>A maliciously crafted file might cause perl to crash or even expose a security vulnerability.</p> <h2>BUGS AND WARNINGS</h2>
<p>There are a number of limits on the size of the data that you can store in the ODBM file. The most important is that the length of a key, plus the length of its associated value, may not exceed 1008 bytes.</p>
<p>See &quot;tie&quot; in perlfunc, perldbmfilter, Fcntl</p>
