---
title: "deb-buildinfo(5)"
name: "deb-buildinfo"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-buildinfo/"
description: "deb-buildinfo – Debian build information file format"
---

<p>deb-buildinfo – Debian build information file format</p> <h2>SYNOPSIS</h2>
<pre><code>filename.buildinfo</code></pre><h2>DESCRIPTION</h2>
<p>Each Debian source package build can record the build information in a <b>.buildinfo</b> control file, which contains a number of fields in <b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5) format.</p>
<p>Each field begins with a tag, such as <b>Source</b> or <b>Binary</b> (case insensitive), followed by a colon, and the body of the field (case sensitive unless stated otherwise). Fields are delimited only by field tags. In other words, field text may be multiple lines in length, but the installation tools will generally join lines when processing the body of the field (except in case of the multiline fields <b>Binary-Only-Changes</b>, <b>Installed-Build-Depends</b>, <b>Environment</b>, <b>Checksums-Md5</b>, <b>Checksums-Sha1</b> and <b>Checksums-Sha256</b>, see below).</p>
<p>The control data might be enclosed in an OpenPGP ASCII Armored signature, as specified in RFC9580.</p>
<p>The name of the <b>.buildinfo</b> file will depend on the type of build and will be as specific as necessary but not more; the name will be:</p>
<dl> 
<dt><i>source-name</i><b>_</b><i>binary-version</i><b>_</b><i>arch</i><b>.buildinfo</b></dt> 
<dd>for a build that includes <b>any</b></dd> 
<dt><i>source-name</i><b>_</b><i>binary-version</i><b>_</b><b>all.buildinfo</b></dt> 
<dd>otherwise for a build that includes <b>all</b></dd> 
<dt><i>source-name</i><b>_</b><i>source-version</i><b>_</b><b>source.buildinfo</b></dt> 
<dd>otherwise for a build that includes <b>source</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt><b>Format:</b> <i>format-version</i> (required)</dt> 
<dd>The value of this field declares the format version of the file. The syntax of the field value is a version number with a major and minor component. Backward incompatible changes to the format will bump the major version, and backward compatible changes (such as field additions) will bump the minor version. The current format version is <b>1.0</b>.</dd> 
<dt><b>Source:</b> <i>source-name</i> [<b>(</b><i>source-version</i><b>)</b>] (required)</dt> 
<dd>The name of the source package. If the source version differs from the binary version, then the <i>source-name</i> will be followed by a <i>source-version</i> in parenthesis. This can happen when the build is for a binary-only non-maintainer upload.</dd> 
<dt><b>Binary:</b> <i>binary-package-list</i> (required in context)</dt> 
<dd>This folded field is a space-separated list of binary packages built. If the build is source-only, then the field is omitted (since dpkg 1.20.0).</dd> 
<dt><b>Architecture:</b> <i>arch-list</i> (required)</dt> 
<dd>The architecture list specifies on which type of machine this package runs. The value should be a list of architecture names separated by spaces. <p>Common architectures are <b>amd64</b>, <b>armel</b>, <b>i386</b>, etc. Note that the special <b>all</b> value is meant for packages that are architecture independent (such as shell and Perl scripts or documentation). If the source for the package is also being built, the special entry <b>source</b> is also present.</p> <p><b>Note:</b> Architecture wildcards are not allowed in this context.</p> </dd> 
<dt><b>Version:</b> <i>version-string</i> (required)</dt> 
<dd>Typically, this is the original package's version number in whatever form the program's author uses. It may also include a Debian revision number (for non-native packages). The exact format and sorting algorithm are described in <b><a href="/docs/linux/man/7-deb-version/">deb-version</a></b>(7). <p><b>Note</b>: On some vendors, dpkg has been made to permit native sources with non-native versions, making this incoherent and adding to the confusion of the concept, where in addition this tends to be a trap for accidental mistakes.</p> </dd> 
<dt><b>Binary-Only-Changes:</b></dt> 
 
<dt> <i>changelog-entry</i></dt> 
<dd>This multiline field contains the concatenated text of the changelog entry for a binary-only non-maintainer upload (binNMU) if that is the case. To make this a valid multiline field empty lines are replaced with a single full stop (‘.’) and all lines are indented by one space character. The exact content depends on the changelog format.</dd> 
<dt><b>Checksums-Md5:</b> (required, weak)</dt> 
 
<dt><b>Checksums-Sha1:</b> (required, weak)</dt> 
 
<dt><b>Checksums-Sha256:</b> (required, strong)</dt> 
 
<dt> <i>checksum</i> <i>size</i> <i>filename</i></dt> 
<dd>These multiline fields contain a list of files with a checksum and size for each one. These fields have the same syntax and differ only in the checksum algorithm used: MD5 for <b>Checksums-Md5</b>, SHA-1 for <b>Checksums-Sha1</b> and SHA-256 for <b>Checksums-Sha256</b>. <p><b>Note</b>: The MD5 and SHA-1 checksums are considered weak, and should never be assumed to be sufficient for secure verification.</p> <p>The first line of the field value (the part on the same line as the field name followed by a colon) is always empty. The content of the field is expressed as continuation lines, one line per file. Each line consists of space-separated entries describing the file: the checksum, the file size, and the file name.</p> <p>These fields list all files that make up the build.</p> </dd> 
<dt><b>Build-Origin:</b> <i>name</i></dt> 
<dd>The name of the distribution this package is originating from.</dd> 
<dt><b>Build-Architecture:</b> <i>arch</i> (required)</dt> 
<dd>The Debian architecture for the installation the packages is being built in. Common architectures are <b>amd64</b>, <b>armel</b>, <b>i386</b>, etc.</dd> 
<dt><b>Build-Date:</b> <i>build-date</i></dt> 
<dd>The date the package was built. It must be in the same format as the date in a <b><a href="/docs/linux/man/5-deb-changelog/">deb-changelog</a></b>(5) entry.</dd> 
<dt><b>Build-Kernel-Version:</b> <i>build-kernel-version</i></dt> 
<dd>The release and version (in an unspecified format) of the kernel running on the build system. This field is only going to be present if the builder has explicitly requested it, to avoid leaking possibly sensitive information.</dd> 
<dt><b>Build-Path:</b> <i>build-path</i></dt> 
<dd>The absolute build path, which correspond to the unpacked source tree. This field is only going to be present if the vendor has allowed it via some pattern match to avoid leaking possibly sensitive information. <p>On Debian and derivatives only build paths starting with <i>/build/</i> will emit this field.</p> </dd> 
<dt><b>Build-Tainted-By:</b></dt> 
 
<dt> <i>taint-reason-list</i></dt> 
<dd>This folded field contains a space-separated list of non-exhaustive reason tags (formed by alphanumeric and dash characters) which identify why the current build has been tainted (since dpkg 1.19.5). <p>On Debian and derivatives the following reason tags can be emitted:</p> </dd>
</dl> <dl> 
<dt><b>usr-local-has-configs</b></dt> 
<dd>The system has configuration files under <i>/usr/local/etc</i>.</dd> 
<dt><b>usr-local-has-includes</b></dt> 
<dd>The system has header files under <i>/usr/local/include</i>.</dd> 
<dt><b>usr-local-has-programs</b></dt> 
<dd>The system has programs under <i>/usr/local/bin</i> or <i>/usr/local/sbin</i>.</dd> 
<dt><b>usr-local-has-libraries</b></dt> 
<dd>The system has libraries, either static or shared under <i>/usr/local/lib</i>.</dd> 
<dt><b>can-execute-cross-built-programs</b></dt> 
<dd>The system can execute cross built programs, either directly or via some emulation layer. <p>Since dpkg 1.21.10.</p> </dd>
</dl> 
<dl> 
<dt><b>Installed-Build-Depends:</b> (required)</dt> 
 
<dt> <i>package-list</i></dt> 
<dd>The list of installed and configured packages that might affect the package build process. <p>The list consists of each package name, optionally arch-qualified for foreign architectures, with an exact version restriction, separated by commas.</p> <p>The list includes all essential packages, packages listed in <b>Build-Depends</b>, <b>Build-Depends-Arch</b>, <b>Build-Depends-Indep</b> source control fields, any vendor specific builtin dependencies, and all their recursive dependencies. On Debian and derivatives the dependency builtin is <b>build-essential</b>.</p> <p>For dependencies coming from the source control fields, all dependency alternatives and all providers of virtual packages depended on will be included.</p> </dd> 
<dt><b>Environment:</b></dt> 
 
<dt> <i>variable-list</i></dt> 
<dd>The list of environment variables that are known to affect the package build process, with each environment variable followed by an equal sign (‘=’) and the variable's quoted value, using double quotes (‘&quot;’), and backslashes escaped (‘\\’).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5), <b><a href="/docs/linux/man/5-deb-changes/">deb-changes</a></b>(5), <b><a href="/docs/linux/man/7-deb-version/">deb-version</a></b>(7), <b><a href="/docs/linux/man/1-dpkg-genbuildinfo/">dpkg-genbuildinfo</a></b>(1).</p>
