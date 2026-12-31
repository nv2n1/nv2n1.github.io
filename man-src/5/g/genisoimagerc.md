---
title: "genisoimagerc(5)"
name: "genisoimagerc"
section: "5"
letter: "g"
url: "/docs/linux/man/5-genisoimagerc/"
description: "genisoimagerc – startup configuration file for genisoimage"
---

<p>genisoimagerc – startup configuration file for genisoimage</p> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1) searches for a configuration file in several places; it uses the first one it is able to open. First, if the <b>GENISOIMAGERC</b> environment variable is set, its value is used as the filename; likewise for the <b>MKISOFSRC</b> environment variable. Next, <b>genisoimage</b> looks for files named <i>.genisoimagerc</i> or <i>.mkisofsrc</i>, first in the current working directory, then in the user's home directory. Next, it looks for <i>/etc/genisoimagerc</i>. Finally, it looks for a <i>.genisoimagerc</i> in the same directory as <b>genisoimage</b> itself is stored.</p>
<p>The <i>.genisoimagerc</i> file contains lines of the form</p>
<dl> 
 
<dd><b>TAG=</b><i>value</i></dd>
</dl>
<p>where <b>TAG</b> is one of the settings defined below. The case of the tag is not significant. All settings have command-line equivalents; if the command-line parameter is specified, it takes priority over the configuration file.</p>
<p>Blank lines and lines beginning with `#' are ignored.</p> <h2>CONFIGURATION SETTINGS</h2>
<dl> 
<dt>ABST</dt> 
<dd>The abstract information, typically the name of a file on the disc containing an abstract. There is space for 37 characters. Equivalent to the <b>-abstract</b> command-line option.</dd> 
<dt>APPI</dt> 
<dd>The application identifier should describe the application that will be on the disc. There is space for 128 characters. Equivalent to the <b>-A</b> command-line option.</dd> 
<dt>BIBL</dt> 
<dd>The bibliographic information, often the name of a file on the disc containing a bibliography. There is space for 37 characters. Equivalent to the <b>-biblio</b> command-line option.</dd> 
<dt>COPY</dt> 
<dd>The copyright information, typically the name of a file on the disc containing the copyright notice. There is space for 37 characters. Equivalent to the <b>-copyright</b> command-line option.</dd> 
<dt>HFS_TYPE</dt> 
<dd>The default <b>TYPE</b> for Macintosh files. Must be exactly 4 characters. Equivalent to the <b>-hfs-type</b> command-line option. The default value is <i>TEXT</i>.</dd> 
<dt>HFS_CREATOR</dt> 
<dd>The default <b>CREATOR</b> for Macintosh files. Must be exactly 4 characters. Equivalent to the <b>-hfs-creator</b> command-line option. The default value is <i>Unix</i>.</dd> 
<dt>PREP</dt> 
<dd>This should describe the preparer of the CD-ROM, usually with a mailing address and phone number. There is space for 128 characters. Equivalent to the <b>-p</b> command-line option.</dd> 
<dt>PUBL</dt> 
<dd>This should describe the publisher of the CD-ROM, usually with a mailing address and phone number. There is space for 128 characters. Equivalent to the <b>-publisher</b> command-line option.</dd> 
<dt>SYSI</dt> 
<dd>The System Identifier. There is space for 32 characters. Equivalent to the <b>-sysid</b> command-line option.</dd> 
<dt>VOLI</dt> 
<dd>The Volume Identifier. There is space for 32 characters. Equivalent to the <b>-V</b> command-line option.</dd> 
<dt>VOLS</dt> 
<dd>The Volume Set Name. There is space for 128 characters. Equivalent to the <b>-volset</b> command-line option.</dd>
</dl>
<p><b>genisoimage</b> can also be configured at compile time with defaults for many of these fields. See the file <i>defaults.h</i>.</p> <h2>EXAMPLES</h2>
<p>The following file</p>
<dl> 
 
<dd> <pre>COPY=src/COPYING
SYSI=Multics 75</pre> </dd>
</dl>
<p>is equivalent to the <b>genisoimage</b> command-line parameters</p>
<dl> 
 
<dd><i>-copyright src/COPYING -sysid &quot;Multics 75&quot;</i></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1).</p> <h2>AUTHORS</h2>
<p>See the <b><a href="/docs/linux/man/1-genisoimage/">genisoimage</a></b>(1) manual page for credits for the <b>genisoimage</b> program and documentation.</p>
