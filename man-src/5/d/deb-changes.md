---
title: "deb-changes(5)"
name: "deb-changes"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-changes/"
description: "deb-changes – Debian upload changes control file format"
---

<p>deb-changes – Debian upload changes control file format</p> <h2>SYNOPSIS</h2>
<pre><code>filename.changes</code></pre><h2>DESCRIPTION</h2>
<p>Each Debian upload is composed of a .changes control file, which contains a number of fields in <b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5) format.</p>
<p>Each field begins with a tag, such as <b>Source</b> or <b>Binary</b> (case insensitive), followed by a colon, and the body of the field (case sensitive unless stated otherwise). Fields are delimited only by field tags. In other words, field text may be multiple lines in length, but the installation tools will generally join lines when processing the body of the field (except in case of the multiline fields <b>Description</b>, <b>Changes</b>, <b>Files</b>, <b>Checksums-Sha1</b> and <b>Checksums-Sha256</b>, see below).</p>
<p>The control data might be enclosed in an OpenPGP ASCII Armored signature, as specified in RFC9580.</p> <h2>FIELDS</h2>
<dl> 
<dt><b>Format:</b> <i>format-version</i> (required)</dt> 
<dd>The value of this field declares the format version of the file. The syntax of the field value is a version number with a major and minor component. Backward incompatible changes to the format will bump the major version, and backward compatible changes (such as field additions) will bump the minor version. The current format version is <b>1.8</b>.</dd> 
<dt><b>Date:</b> <i>release-date</i> (required)</dt> 
<dd>The date the package was built or last edited. It must be in the same format as the date in a <b><a href="/docs/linux/man/5-deb-changelog/">deb-changelog</a></b>(5) entry. <p>The value of this field is usually extracted from the <i>debian/changelog</i> file.</p> </dd> 
<dt><b>Source:</b> <i>source-name</i> [<b>(</b><i>source-version</i><b>)</b>] (required)</dt> 
<dd>The name of the source package. If the source version differs from the binary version, then the <i>source-name</i> will be followed by a <i>source-version</i> in parenthesis. This can happen when the upload is a binary-only non-maintainer upload.</dd> 
<dt><b>Binary:</b> <i>binary-package-list</i> (required in context)</dt> 
<dd>This folded field is a space-separated list of binary packages to upload. If the upload is source-only, then the field is omitted (since dpkg 1.19.3).</dd> 
<dt><b>Architecture:</b> <i>arch-list</i></dt> 
<dd>Lists the architectures of the files currently being uploaded. <p>Common architectures are <b>amd64</b>, <b>armel</b>, <b>i386</b>, etc. Note that the special <b>all</b> value is meant for packages that are architecture independent (such as shell and Perl scripts or documentation). If the source for the package is also being uploaded, the special entry <b>source</b> is also present.</p> <p><b>Note:</b> Architecture wildcards are not allowed in this context.</p> </dd> 
<dt><b>Version:</b> <i>version-string</i> (required)</dt> 
<dd>Typically, this is the original package's version number in whatever form the program's author uses. It may also include a Debian revision number (for non-native packages). The exact format and sorting algorithm are described in <b><a href="/docs/linux/man/7-deb-version/">deb-version</a></b>(7). <p><b>Note</b>: On some vendors, dpkg has been made to permit native sources with non-native versions, making this incoherent and adding to the confusion of the concept, where in addition this tends to be a trap for accidental mistakes.</p> </dd> 
<dt><b>Distribution:</b> <i>distribution</i>s (required)</dt> 
<dd>Lists one or more space-separated distributions where this version should be installed when it is uploaded to the archive.</dd> 
<dt><b>Urgency:</b> <i>urgency</i> (recommended)</dt> 
<dd>The urgency of the upload. The currently known values, in increasing order of urgency, are: <b>low</b>, <b>medium</b>, <b>high</b>, <b>critical</b> and <b>emergency</b>.</dd> 
<dt><b>Maintainer:</b> <i>fullname-email</i> (required)</dt> 
<dd>Should be in the format “Joe Bloggs &lt;jbloggs@example.org&gt;”, and is typically the person who created the package, as opposed to the author of the software that was packaged.</dd> 
<dt><b>Changed-By:</b> <i>fullname-email</i></dt> 
<dd>Should be in the format “Joe Bloggs &lt;jbloggs@example.org&gt;”, and is typically the person who prepared the package changes for this release.</dd> 
<dt><b>Description:</b> (recommended)</dt> 
 
<dt> <i>binary-package-name</i> <b>-</b> <i>binary-package-summary</i></dt> 
<dd>This multiline field contains a list of binary package names followed by a space, a dash (‘<b>-</b>’) and their possibly truncated short descriptions. If the upload is source-only, then the field is omitted (since dpkg 1.19.3).</dd> 
<dt><b>Closes:</b> <i>bug-number-list</i></dt> 
<dd>A space-separated list of bug report numbers for bug reports that have been resolved with this upload. The distribution archive software might use this field to automatically close the referred bug numbers in the distribution bug tracking system.</dd> 
<dt><b>Binary-Only: yes</b></dt> 
<dd>This field denotes that the upload is a binary-only non-maintainer build. It originates from the <b>binary-only=yes</b> key/value from the changelog metadata entry.</dd> 
<dt><b>Built-For-Profiles:</b> <i>profile-list</i></dt> 
<dd>This field specifies a whitespace separated list of build profiles that this upload was built with.</dd> 
<dt><b>Changes:</b> (required)</dt> 
 
<dt> <i>changelog-entries</i></dt> 
<dd>This multiline field contains the concatenated text of all changelog entries that are part of the upload. To make this a valid multiline field empty lines are replaced with a single full stop (‘.’) and all lines are indented by one space character. The exact content depends on the changelog format.</dd> 
<dt><b>Files:</b> (required)</dt> 
 
<dt> <i>md5sum</i> <i>size</i> <i>section</i> <i>priority</i> <i>filename</i></dt> 
<dd>This multiline field contains a list of files with an md5sum, size, section and priority for each one. <p>The first line of the field value (the part on the same line as the field name followed by a colon) is always empty. The content of the field is expressed as continuation lines, one line per file. Each line consists of space-separated entries describing the file: the md5sum, the file size, the file section, the file priority, and the file name.</p> <p>If the section is omitted in the source package template control file, it defaults to <b>unknown</b> (since dpkg 1.22.13).</p> <p>If the priority is omitted in the source package template control file, it defaults to <b>optional</b> (since dpkg 1.22.13).</p> <p>This field lists all files that make up the upload. The list of files in this field must match the list of files in the other related <b>Checksums</b> fields.</p> <p><b>Note</b>: The MD5 checksum is considered weak, and should never be assumed to be sufficient for secure verification, but this field cannot be omitted as it provides metadata not available anywhere else.</p> </dd> 
<dt><b>Checksums-Sha1:</b> (required, weak)</dt> 
 
<dt><b>Checksums-Sha256:</b> (required, strong)</dt> 
 
<dt> <i>checksum</i> <i>size</i> <i>filename</i></dt> 
<dd>These multiline fields contain a list of files with a checksum and size for each one. These fields have the same syntax and differ only in the checksum algorithm used: SHA-1 for <b>Checksums-Sha1</b> and SHA-256 for <b>Checksums-Sha256</b>. <p>The first line of the field value (the part on the same line as the field name followed by a colon) is always empty. The content of the field is expressed as continuation lines, one line per file. Each line consists of space-separated entries describing the file: the checksum, the file size, and the file name.</p> <p>These fields list all files that make up the upload. The list of files in these fields must match the list of files in the <b>Files</b> field and the other related <b>Checksums</b> fields.</p> <p><b>Note</b>: The SHA-1 checksum is considered weak, and should never be assumed to be sufficient for secure verification.</p> </dd>
</dl> <h2>BUGS</h2>
<p>The <b>Files</b> field is inconsistent with the other <b>Checksums</b> fields. The <b>Changed-By</b> and <b>Maintainer</b> fields have confusing names. The <b>Distribution</b> field contains information about what is commonly referred to as a suite.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5), <b><a href="/docs/linux/man/5-deb-src-control/">deb-src-control</a></b>(5), <b><a href="/docs/linux/man/7-deb-version/">deb-version</a></b>(7).</p>
