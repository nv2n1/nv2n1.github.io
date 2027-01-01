---
title: "Perl4::CoreLibs(3)"
name: "perl4-corelibs"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl4-corelibs/"
description: "Perl4::CoreLibs – libraries historically supplied with Perl 4"
---

<p>Perl4::CoreLibs – libraries historically supplied with Perl 4</p> <h2>DESCRIPTION</h2>
<p>This is a collection of &quot;.pl&quot; files that were bundled with the Perl core until core version 5.15.1. Relying on their presence in the core distribution is deprecated; they should be acquired from this CPAN distribution instead. From core version 5.13.3 until their removal, the core versions of these libraries emit a deprecation warning when loaded. The CPAN version does not emit such a warning.</p>
<p>The entire Perl 4 approach to libraries was largely superseded in Perl 5.000 by the system of module namespaces and &quot;.pm&quot; files. Most of the libraries in this collection predate Perl 5.000, but a handful were first introduced in that version. Functionally, most have been directly superseded by modules in the Perl 5 style. These libraries should not be used by new code. This collection exists to support old Perl programs that predate satisfactory replacements.</p>
<p>Most of these libraries have not been substantially maintained in the course of Perl 5 development. They are now very antiquated in style, making no use of the language facilities introduced since Perl 4. They should therefore not be used as programming examples.</p> <h2>LIBRARIES</h2>
<p>The libraries in this collection are:</p>
<dl> 
<dt>abbrev.pl</dt> 
<dd>Build a dictionary of unambiguous abbreviations for a group of words. Prefer Text::Abbrev.</dd> 
<dt>assert.pl</dt> 
<dd>Assertion checking with stack trace upon assertion failure.</dd> 
<dt>bigfloat.pl</dt> 
<dd>Arbitrary precision decimal floating point arithmetic. Prefer Math::BigFloat.</dd> 
<dt>bigint.pl</dt> 
<dd>Arbitrary precision integer arithmetic. Prefer Math::BigInt.</dd> 
<dt>bigrat.pl</dt> 
<dd>Arbitrary precision rational arithmetic. Prefer Math::BigRat.</dd> 
<dt>cacheout.pl</dt> 
<dd>Manage output to a large number of files to avoid running out of file descriptors.</dd> 
<dt>chat2.pl</dt> 
<dd>Framework for partial automation of communication with a remote process over IP. Prefer IO::Socket::INET.</dd> 
<dt>complete.pl</dt> 
<dd>Interactive line input with word completion. Prefer Term::Complete.</dd> 
<dt>ctime.pl</dt> 
<dd>One form of textual representation of time. Prefer &quot;scalar(localtime())&quot; or &quot;ctime&quot; in POSIX.</dd> 
<dt>dotsh.pl</dt> 
<dd>Inhale shell variables set by a shell script.</dd> 
<dt>exceptions.pl</dt> 
<dd>String-based exception handling built on &quot;eval&quot; and &quot;die&quot;. Prefer Try::Tiny, TryCatch, or the core &quot;try&quot;/&quot;catch&quot; facility on Perl 5.33.7 or later.</dd> 
<dt>fastcwd.pl</dt> 
<dd>Determine current directory. Prefer Cwd.</dd> 
<dt>find.pl</dt> 
<dd>Historical interface for a way of searching for files. Prefer File::Find.</dd> 
<dt>finddepth.pl</dt> 
<dd>Historical interface for a way of searching for files. Prefer File::Find.</dd> 
<dt>flush.pl</dt> 
<dd>Flush an I/O handle's output buffer. Prefer &quot;flush&quot; in IO::Handle.</dd> 
<dt>ftp.pl</dt> 
<dd>File Transfer Protocol (FTP) over IP. Prefer Net::FTP.</dd> 
<dt>getcwd.pl</dt> 
<dd>Determine current directory. Prefer Cwd.</dd> 
<dt>getopt.pl</dt> 
<dd>Unix-like option processing with all option taking arguments. Prefer Getopt::Std.</dd> 
<dt>getopts.pl</dt> 
<dd>Full Unix-like option processing. Prefer Getopt::Std.</dd> 
<dt>hostname.pl</dt> 
<dd>Determine host's hostname. Prefer Sys::Hostname.</dd> 
<dt>importenv.pl</dt> 
<dd>Import environment variables as Perl package variables.</dd> 
<dt>look.pl</dt> 
<dd>Data-based seek within regular file.</dd> 
<dt>newgetopt.pl</dt> 
<dd>GNU-like option processing. Prefer Getopt::Long.</dd> 
<dt>open2.pl</dt> 
<dd>Open a subprocess for both reading and writing. Prefer IPC::Open2.</dd> 
<dt>open3.pl</dt> 
<dd>Open a subprocess for reading, writing, and error handling. Prefer IPC::Open3.</dd> 
<dt>pwd.pl</dt> 
<dd>Track changes of current directory in $ENV{PWD}.</dd> 
<dt>shellwords.pl</dt> 
<dd>Interpret shell quoting. Prefer Text::ParseWords.</dd> 
<dt>stat.pl</dt> 
<dd>Access fields of a stat structure by name. Prefer File::stat.</dd> 
<dt>syslog.pl</dt> 
<dd>Write to Unix system log. Prefer Sys::Syslog.</dd> 
<dt>tainted.pl</dt> 
<dd>Determine whether data is tainted. Prefer Taint::Util.</dd> 
<dt>termcap.pl</dt> 
<dd>Generate escape sequences to control arbitrary terminal. Prefer Term::Cap.</dd> 
<dt>timelocal.pl</dt> 
<dd>Generate time number from broken-down time. Prefer Time::Local.</dd> 
<dt>validate.pl</dt> 
<dd>Check permissions on a group of files.</dd>
</dl> <h2>AUTHOR</h2>
<p>Known contributing authors for the libraries in this package are Brandon S. Allbery, John Bazik, Tom Christiansen &lt;tchrist@convex.com&gt;, Charles Collins, Joe Doupnik &lt;JRD@CC.USU.EDU&gt;, Marion Hakanson &lt;hakanson@cse.ogi.edu&gt;, Waldemar Kebsch &lt;kebsch.pad@nixpbe.UUCP&gt;, Lee McLoughlin &lt;lmjm@doc.ic.ac.uk&gt;, &lt;A.Macpherson@bnr.co.uk&gt;, Randal L. Schwartz &lt;merlyn@stonehenge.com&gt;, Aaron Sherman &lt;asherman@fmrco.com&gt;, Wayne Thompson, Larry Wall &lt;lwall@jpl-devvax.jpl.nasa.gov&gt;, and Ilya Zakharevich. (Most of these email addresses are probably out of date.)</p>
<p>Known contributing authors for the tests in this package are Tom Christiansen &lt;tchrist@convex.com&gt;, Alexandr Ciornii (alexchorny at gmail.com), Marc Horowitz &lt;marc@mit.edu&gt;, Dave Rolsky &lt;autarch@urth.org&gt;, and David Sundstrom &lt;sunds@asictest.sc.ti.com&gt;.</p>
<p>Andrew Main (Zefram) &lt;zefram@fysh.org&gt; built the Perl4::CoreLibs package.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1987-2009 Larry Wall et al</p>
<p>Copyright (C) 2010, 2011, 2017, 2023 Andrew Main (Zefram) &lt;zefram@fysh.org&gt;</p> <h2>LICENSE</h2>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
