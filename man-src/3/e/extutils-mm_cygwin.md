---
title: "ExtUtils::MM_Cygwin(3)"
name: "extutils-mm_cygwin"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_cygwin/"
description: "ExtUtils::MM_Cygwin – methods to override UN*X behaviour in ExtUtils::MakeMaker"
---

<p>ExtUtils::MM_Cygwin – methods to override UN*X behaviour in ExtUtils::MakeMaker</p> <h2>SYNOPSIS</h2>
<pre><code> use ExtUtils::MM_Cygwin; # Done internally by ExtUtils::MakeMaker if needed</code></pre><h2>DESCRIPTION</h2>
<p>See ExtUtils::MM_Unix for a documentation of the methods provided there.</p>
<dl> 
<dt>os_flavor</dt> 
<dd>We're Unix and Cygwin.</dd> 
<dt>cflags</dt> 
<dd>if configured for dynamic loading, triggers #define EXT in EXTERN.h</dd> 
<dt>replace_manpage_separator</dt> 
<dd>replaces strings '::' with '.' in MAN*POD man page names</dd> 
<dt>init_linker</dt> 
<dd>points to libperl.a</dd> 
<dt>maybe_command</dt> 
<dd>Determine whether a file is native to Cygwin by checking whether it resides inside the Cygwin installation (using Windows paths). If so, use ExtUtils::MM_Unix to determine if it may be a command. Otherwise use the tests from ExtUtils::MM_Win32.</dd> 
<dt>dynamic_lib</dt> 
<dd>Use the default to produce the *.dll's. But for new archdir dll's use the same rebase address if the old exists.</dd> 
<dt>install</dt> 
<dd>Rebase dll's with the global rebase database after installation.</dd>
</dl>
