---
title: "Tie::Handle(3)"
name: "tie-handle"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tie-handle/"
description: "Tie::Handle – base class definitions for tied handles"
---

<p>Tie::Handle – base class definitions for tied handles</p> <h2>SYNOPSIS</h2>
<pre><code>    package NewHandle;
    require Tie::Handle;
    @ISA = qw(Tie::Handle);
    sub READ { ... }            # Provide a needed method
    sub TIEHANDLE { ... }       # Overrides inherited method
    package main;
    tie *FH, 'NewHandle';</code></pre><h2>DESCRIPTION</h2>
<p>This module provides some skeletal methods for handle-tying classes. See perltie for a list of the functions required in tying a handle to a package. The basic <b>Tie::Handle</b> package provides a &quot;new&quot; method, as well as methods &quot;TIEHANDLE&quot;, &quot;PRINT&quot;, &quot;PRINTF&quot; and &quot;GETC&quot;.</p>
<p>For developers wishing to write their own tied-handle classes, the methods are summarized below. The perltie section not only documents these, but has sample code as well:</p>
<dl> 
<dt>TIEHANDLE classname, LIST</dt> 
<dd>The method invoked by the command &quot;tie *glob, classname&quot;. Associates a new glob instance with the specified class. &quot;LIST&quot; would represent additional arguments (along the lines of AnyDBM_File and compatriots) needed to complete the association.</dd> 
<dt>WRITE this, scalar, length, offset</dt> 
<dd>Write <i>length</i> bytes of data from <i>scalar</i> starting at <i>offset</i>.</dd> 
<dt>PRINT this, LIST</dt> 
<dd>Print the values in <i>LIST</i></dd> 
<dt>PRINTF this, format, LIST</dt> 
<dd>Print the values in <i>LIST</i> using <i>format</i></dd> 
<dt>READ this, scalar, length, offset</dt> 
<dd>Read <i>length</i> bytes of data into <i>scalar</i> starting at <i>offset</i>.</dd> 
<dt>READLINE this</dt> 
<dd>Read a single line</dd> 
<dt>GETC this</dt> 
<dd>Get a single character</dd> 
<dt>CLOSE this</dt> 
<dd>Close the handle</dd> 
<dt>OPEN this, filename</dt> 
<dd>(Re-)open the handle</dd> 
<dt>BINMODE this</dt> 
<dd>Specify content is binary</dd> 
<dt>EOF this</dt> 
<dd>Test for end of file.</dd> 
<dt>TELL this</dt> 
<dd>Return position in the file.</dd> 
<dt>SEEK this, offset, whence</dt> 
<dd>Position the file. <p>Test for end of file.</p> </dd> 
<dt>DESTROY this</dt> 
<dd>Free the storage associated with the tied handle referenced by <i>this</i>. This is rarely needed, as Perl manages its memory quite well. But the option exists, should a class wish to perform specific actions upon the destruction of an instance.</dd>
</dl> <h2>MORE INFORMATION</h2>
<p>The perltie section contains an example of tying handles.</p> <h2>COMPATIBILITY</h2>
<p>This version of Tie::Handle is neither related to nor compatible with the Tie::Handle (3.0) module available on CPAN. It was due to an accident that two modules with the same name appeared. The namespace clash has been cleared in favor of this module that comes with the perl core in September 2000 and accordingly the version number has been bumped up to 4.0.</p>
