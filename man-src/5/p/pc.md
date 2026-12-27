---
title: "pc(5)"
name: "pc"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pc/"
description: "file.pc – pkg-config file format"
---

<p><code>file.pc</code> – pkg-config file format</p> <h2>DESCRIPTION</h2>
<p>pkg-config files provide a useful mechanism for storing various information about libraries and packages on a given system. Information stored by <code>.pc</code> files include compiler and linker flags necessary to use a given library, as well as any other relevant metadata.</p>
<p>These <code>.pc</code> files are processed by a utility called <code>pkg-config</code>, of which <code>pkgconf</code> is an implementation.</p> <h3>FILE SYNTAX</h3>
<p>The <code>.pc</code> file follows a format inspired by RFC822. Comments are prefixed by a pound sign, hash sign or octothorpe (#), and variable assignment is similar to POSIX shell. Properties are defined using RFC822-style stanzas.</p> <h3>VARIABLES</h3>
<p>Variable definitions start with an alphanumeric string, followed by an equal sign, and then the value the variable should contain.</p>
<p>Variable references are always written as &quot;${variable}&quot;. It is possible to escape literal &quot;${&quot; as &quot;$${&quot;.</p> <h3>PROPERTIES</h3>
<p>Properties are set using RFC822-style stanzas which consist of a keyword, followed by a colon (:) and then the value the property should be set to. Variable substitution is always performed regardless of property type.</p>
<p>There are three types of property:</p>
<dl> 
<dt>Literal</dt> 
<dd>The property will be set to the text of the value.</dd> 
<dt>Dependency List</dt> 
<dd>The property will be set to a list of dependencies parsed from the text. Dependency lists are defined by this ABNF syntax: <pre>package-list = *WSP *( package-spec *( package-sep ) )
package-sep  = WSP / &quot;,&quot;
package-spec = package-key [ ver-op package-version ]
ver-op       = &quot;&lt;&quot; / &quot;&lt;=&quot; / &quot;=&quot; / &quot;!=&quot; / &quot;&gt;=&quot; / &quot;&gt;&quot;</pre> </dd> 
<dt>Fragment List</dt> 
<dd>The property will be set to a list of fragments parsed from the text. The input text must be in a format that is suitable for passing to a POSIX shell without any shell expansions after variable substitution has been done.</dd>
</dl> <h3>PROPERTY KEYWORDS</h3>
<dl> 
<dt>Name</dt> 
<dd>The displayed name of the package. (mandatory; literal)</dd> 
<dt>Version</dt> 
<dd>The version of the package. (mandatory; literal)</dd> 
<dt>Description</dt> 
<dd>A description of the package. (mandatory; literal)</dd> 
<dt>URL</dt> 
<dd>A URL to a webpage for the package. This is used to recommend where newer versions of the package can be acquired. (mandatory; literal)</dd> 
<dt>Cflags</dt> 
<dd>Required compiler flags. These flags are always used, regardless of whether static compilation is requested. (optional; fragment list)</dd> 
<dt>Cflags.private</dt> 
<dd>Required compiler flags for static compilation. (optional; fragment list; pkgconf extension)</dd> 
<dt>Copyright</dt> 
<dd>A copyright attestation statement. (optional; literal; pkgconf extension)</dd> 
<dt>Libs</dt> 
<dd>Required linking flags for this package. Libraries this package depends on for linking against it, which are not described as dependencies should be specified here. (optional; fragment list)</dd> 
<dt>Libs.private</dt> 
<dd>Required linking flags for this package that are only required when linking statically. Libraries this package depends on for linking against it statically, which are not described as dependencies should be specified here. (optional; fragment list)</dd> 
<dt>License</dt> 
<dd>The asserted SPDX license tag that should be applied to the given package. (optional; literal; pkgconf extension)</dd> 
<dt>Maintainer</dt> 
<dd>The preferred contact for the maintainer. This should be in the format of a name followed by an e-mail address or website. (optional; literal; pkgconf extension)</dd> 
<dt>Requires</dt> 
<dd>Required dependencies that must be met for the package to be usable. All dependencies must be satisfied or the pkg-config implementation must not use the package. (optional; dependency list)</dd> 
<dt>Requires.private</dt> 
<dd>Required dependencies that must be met for the package to be usable for header inclusion and static linking. All dependencies must be satisfied or the pkg-config implementation must not use the package for header inclusion and static linking. (optional; dependency list)</dd> 
<dt>Conflicts</dt> 
<dd>Dependencies that must not be met for the package to be usable. If any package in the proposed dependency solution match any dependency in the Conflicts list, the package being considered is not usable. (optional; dependency list)</dd> 
<dt>Provides</dt> 
<dd>Dependencies that may be provided by an alternate package. If a package cannot be found, the entire package collection is scanned for providers which can match the requested dependency. (optional; dependency list; pkgconf extension)</dd>
</dl> <h3>EXTENSIONS</h3>
<p>Features that have been marked as a pkgconf extension are only guaranteed to work with the pkgconf implementation of pkg-config. Other implementations may or may not support the extensions.</p>
<p>Accordingly, it is suggested that <code>.pc</code> files which absolutely depend on these extensions declare a requirement on the pkgconf virtual.</p> <h2>EXAMPLES</h2>
<p>An example .pc file:</p> <pre># This is a comment
prefix=/home/kaniini/pkg   # this defines a variable
exec_prefix=${prefix}      # defining another variable with a substitution
libdir=${exec_prefix}/lib
includedir=${prefix}/include

Name: libfoo                                  # human-readable name
Description: an example library called libfoo # human-readable description
Copyright: Copyright (c) 2022 pkgconf project authors
License: Apache-2.0
Maintainer: the pkgconf project &lt;http://www.pkgconf.org&gt;
Version: 1.0
URL: http://www.pkgconf.org
Requires: libbar &gt; 2.0.0
Conflicts: libbaz &lt;= 3.0.0
Libs: -L${libdir} -lfoo
Libs.private: -lm
Cflags: -I${includedir}/libfoo</pre> <h2>SEE ALSO</h2>
<p>pkgconf(1), pkg.m4(7)</p>
