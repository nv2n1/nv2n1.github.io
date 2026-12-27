---
title: "pkgconf-personality(5)"
name: "pkgconf-personality"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pkgconf-personality/"
description: "file.personality – pkgconf cross-compile personality file format"
---

<p><code>file.personality</code> – pkgconf cross-compile personality file format</p> <h2>DESCRIPTION</h2>
<p>pkgconf cross-compile personality files provide a useful mechanism for storing various information about system toolchains. Information stored by <code>.personality</code> files include information about paths used by a cross-compile toolchain, such as the sysroot directory and default include and library paths. pkgconf uses this information to determine what information is necessary to use libraries.</p> <h3>FILE SYNTAX</h3>
<p>The <code>.personality</code> file follows a format inspired by RFC822. Comments are prefixed by a pound sign, hash sign or octothorpe (#), and variable assignment is similar to POSIX shell. Properties are defined using RFC822-style stanzas.</p> <h3>PROPERTIES</h3>
<p>Properties are set using RFC822-style stanzas which consist of a keyword, followed by a colon (:) and then the value the property should be set to. Variable substitution is always performed regardless of property type.</p>
<p>There are three types of property:</p>
<dl> 
<dt>Literal</dt> 
<dd>The property will be set to the text of the value.</dd> 
<dt>Fragment List</dt> 
<dd>The property will be set to a list of fragments parsed from the text. The input text must be in a format that is suitable for passing to a POSIX shell without any shell expansions after variable substitution has been done. Elements are delimited with a colon.</dd> 
<dt>Boolean</dt> 
<dd>The property will be set to true if the value is one of: true, yes or 1. Otherwise it will be set to false.</dd>
</dl> <h3>PROPERTY KEYWORDS</h3>
<dl> 
<dt>Triplet</dt> 
<dd>The triplet used by the cross-compile toolchain. (mandatory; literal)</dd> 
<dt>SysrootDir</dt> 
<dd>The directory used by the system root of the cross-compile toolchain. (mandatory; literal)</dd> 
<dt>DefaultSearchPaths</dt> 
<dd>A list of directories to look for pc(5) files in. (mandatory; fragment list)</dd> 
<dt>SystemIncludePaths</dt> 
<dd>A list of directories that are included by default in the search path for include files. (mandatory; fragment list)</dd> 
<dt>SystemLibraryPaths</dt> 
<dd>A list of directories that are included by default in the search path for libraries. (mandatory; fragment list)</dd> 
<dt>WantDefaultPure</dt> 
<dd>If true, pkgconf will default to preferring a pure dependency graph. (optional; boolean; default is false)</dd> 
<dt>WantDefaultStatic</dt> 
<dd>If true, pkgconf will default to operating in static linking mode. (optional; boolean; default is false)</dd>
</dl> <h2>EXAMPLES</h2>
<p>An example .personality file:</p> <pre># This is a comment
Triplet: x86_64-pc-linux-gnu
SysrootDir: /home/kaniini/sysroot/x86_64-pc-linux-gnu
DefaultSearchPaths: /home/kaniini/sysroot/x86_64-pc-linux-gnu/lib/pkgconfig:/home/kaniini/sysroot/x86_64-pc-linux-gnu/share/pkgconfig
SystemIncludePaths: /home/kaniini/sysroot/x86_64-pc-linux-gnu/include
SystemLibraryPaths: /home/kaniini/sysroot/x86_64-pc-linux-gnu/lib</pre> <h2>SEE ALSO</h2>
<p>pkgconf(1), pc(5), pkg.m4(7)</p>
