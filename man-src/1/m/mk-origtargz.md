---
title: "mk-origtargz(1)"
name: "mk-origtargz"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mk-origtargz/"
description: "mk-origtargz – rename upstream tarball, optionally changing the compression and removing unwanted files"
---

<p>mk-origtargz – rename upstream tarball, optionally changing the compression and removing unwanted files</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>mk-origtargz</b> [<i>options</i>] <i>foo-1.0.tar.gz</i></dt> 
 
<dt><b>mk-origtargz</b> <b>--help</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>mk-origtargz</b> renames the given file to match what is expected by <b>dpkg-buildpackage</b>, based on the source package name and version in <i>debian/changelog</i>. It can convert <b>zip</b> to <b>tar</b>, optionally change the compression scheme and remove files according to <b>Files-Excluded</b> and <b>Files-Excluded-</b><i>component</i> in <i>debian/copyright</i>. The resulting file is placed in <i>debian/../..</i>. (In <i>debian/copyright</i>, the <b>Files-Excluded</b> and <b>Files-Excluded-</b><i>component</i> stanzas are a part of the first paragraph and there is a blank line before the following paragraphs which contain <b>Files</b> and other stanzas. The <b>Files-Included</b> stanza may be used to ignore parts of subdirectories specified by the <b>Files-Excluded</b> stanza. See <b>uscan</b>(1) &quot;COPYRIGHT FILE EXAMPLE&quot;.)</p>
<p>The archive type for <b>zip</b> is detected by &quot;<b>file --dereference --brief</b> <b>--mime-type</b>&quot; command. So any <b>zip</b> type archives such as <b>jar</b> and <b>xpi</b> are treated in the same way.</p>
<p>If the package name is given via the <b>--package</b> option, no information is read from <i>debian/</i>, and the result file is placed in the current directory.</p>
<p><b>mk-origtargz</b> is commonly called via <b>uscan</b>, which first obtains the upstream tarball.</p> <h2>OPTIONS</h2> <h3>Metadata options</h3>
<p>The following options extend or replace information taken from <i>debian/</i>.</p>
<dl> 
<dt><b>--package</b> <i>package</i></dt> 
<dd>Use <i>package</i> as the name of the Debian source package, and do not require or use a <i>debian/</i> directory. This option can only be used together with <b>--version</b>. <p>The default is to use the package name of the first entry in <i>debian/changelog</i>.</p> </dd> 
<dt><b>-v</b>, <b>--version</b> <i>version</i></dt> 
<dd>Use <i>version</i> as the version of the package. This needs to be the upstream version portion of a full Debian version, i.e. no Debian revision, no epoch. <p>The default is to use the upstream portion of the version of the first entry in <i>debian/changelog</i>.</p> </dd> 
<dt><b>--exclude-file</b> <i>glob</i></dt> 
<dd>Remove files matching the given <i>glob</i> from the tarball, as if it was listed in <b>Files-Excluded</b>.</dd> 
<dt><b>--include-file</b> <i>glob</i></dt> 
<dd>Include previously excluded files matching the given <i>glob</i> in the tarball, as if it was listed in <b>Files-Included</b>.</dd> 
<dt><b>--copyright-file</b> <i>filename</i></dt> 
<dd>Remove files matching the patterns found in <i>filename</i>, which should have the format of a Debian <i>copyright</i> file (<b>Format: https://www.debian.org/doc/packaging-manuals/copyright-format/1.0/</b> to be precise). Errors parsing that file are silently ignored, exactly as is the case with <i>debian/copyright</i>. <p>Unmatched patterns will emit a warning so the user can verify whether it is correct. If there are multiple patterns which match a file, only the last one will count as being matched.</p> <p>The <b>--exclude-file</b>, <b>--include-file</b> and <b>--copyright-file</b> options amend the list of patterns found in <i>debian/copyright</i>. If you do not want to read that file, you will have to use <b>--package</b>.</p> </dd> 
<dt><b>--signature</b> <i>signature-mode</i></dt> 
<dd>Set <i>signature-mode</i>:</dd>
</dl> <dl> 
<dt>0 for no signature</dt> 
 
<dt>1 for normal detached signature</dt> 
 
<dt>2 for signature on decompressed</dt> 
 
<dt>3 for self signature</dt> 

</dl> 
<dl> 
<dt><b>--signature-file</b> <i>signature-file</i></dt> 
<dd>Use <i>signature-file</i> as the signature file corresponding to the Debian source package to create a <b>dpkg-source</b> (post-stretch) compatible signature file. (optional)</dd>
</dl> <h3>Action options</h3>
<p>These options specify what exactly <b>mk-origtargz</b> should do. The options <b>--copy</b>, <b>--rename</b> and <b>--symlink</b> are mutually exclusive.</p>
<dl> 
<dt><b>--symlink</b></dt> 
<dd>Make the resulting file a symlink to the given original file. (This is the default behaviour.) <p>If the file has to be modified (because it is a <b>zip</b>, <b>xpi</b> or <b>zst</b> file, because of <b>--repack</b> or <b>Files-Excluded</b>), this option behaves like <b>--copy</b>.</p> </dd> 
<dt><b>--copy</b></dt> 
<dd>Make the resulting file a copy of the original file (unless it has to be modified, of course).</dd> 
<dt><b>--rename</b></dt> 
<dd>Rename the original file. <p>If the file has to be modified (because it is a <b>zip</b>, <b>xpi</b>, <b>zst</b> file, because of <b>--repack</b> or <b>Files-Excluded</b>), this implies that the original file is deleted afterwards.</p> </dd> 
<dt><b>--repack</b></dt> 
<dd>If the given file is not compressed using the desired format (see <b>--compression</b>), recompress it.</dd> 
<dt><b>-S</b>, <b>--repack-suffix</b> <i>suffix</i></dt> 
<dd>If the file has to be modified, because of <b>Files-Excluded</b>, append <i>suffix</i> to the upstream version.</dd> 
<dt><b>--force-repack</b></dt> 
<dd>Recompress even if file is compressed using the desired format and no files were deleted.</dd> 
<dt><b>-c</b>, <b>--component</b> <i>componentname</i></dt> 
<dd>Use &lt;componentname&gt; as the component name for the secondary upstream tarball. Set <i>componentname</i> as the component name. This is used only for the secondary upstream tarball of the Debian source package. Then <i>packagename_version.orig-componentname.tar.gz</i> is created.</dd> 
<dt><b>--compression</b> [ <b>gzip</b> | <b>bzip2</b> | <b>lzma</b> | <b>xz</b> | <b>default</b> ]</dt> 
<dd>The default method is <b>xz</b>. When mk-origtargz is launched in a debian source repository which format is &quot;1.0&quot; or undefined, the method switches to <b>gzip</b>.</dd> 
<dt><b>-C</b>, <b>--directory</b> <i>directory</i></dt> 
<dd>Put the resulting file in the given directory.</dd> 
<dt><b>--unzipopt</b> <i>options</i></dt> 
<dd>Add the extra options to use with the <b>unzip</b> command such as <b>-a</b>, <b>-aa</b>, and <b>-b</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>uscan</b>(1), <b>uupdate</b>(1)</p> <h2>AUTHOR</h2>
<p><b>mk-origtargz</b> and this manpage have been written by Joachim Breitner &lt;<i>nomeata@debian.org</i>&gt;.</p>
