---
title: "Config::Model::Dpkg::Copyright(3)"
name: "config-model-dpkg-copyright"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-dpkg-copyright/"
description: "Config::Model::Dpkg::Copyright – Fill the File sections of debian/copyright file"
---

<p>Config::Model::Dpkg::Copyright – Fill the File sections of debian/copyright file</p> <h2>SYNOPSIS</h2>
<pre><code> # this modules is used by cme when invoked with this command
 $ cme update dpkg-copyright</code></pre><h2>DESCRIPTION</h2>
<p>This commands helps with the tedious task of maintening &quot;debian/copyright&quot; file. When you package a new release of a software, you can run &quot;cme update dpkg-copyright&quot; to update the content of the copyright file.</p>
<p>This command scans current package directory to extract copyright and license information and store them in the Files sections of debian/copyright file.</p>
<p>In debian package directory:</p>
<p>* run 'cme update dpkg-copyright' or 'cme update dpkg' * check the result with your favorite VCS diff tool. (you do use <br/> a VCS for your package files, do you ?)</p>
<p>Note: this command is experimental.</p> <h2>Debian copyright data</h2>
<p>The &quot;Files: debian/*&quot; section from &quot;debian/copyright&quot; is often the only place containing copyright information for the files created by Debian maintainer. So all &quot;Files&quot; entries beginning with &quot;debian/&quot; are preserved during update. However, entries not matching an existing file or directory are removed.</p> <h2>Tweak results</h2>
<p>Results can be tweaked either by:</p>
<ul> <li>Changing the list of files to scan or ignore. (By default, licensecheck will decide which file to scan or not.)</li> <li>Specifying information for individual files</li> <li>Tweaking the copyright entries created by grouping and coaslescing information.</li>
</ul>
<p>The first 2 ways are described in &quot;Selecting or ignoring files to scan&quot; in Dpkg::Copyright::Scanner and &quot;Filling the blanks&quot; in Dpkg::Copyright::Scanner.</p>
<p>The last way is described below:</p> <h3>Tweak copyright entries</h3>
<p>Since the extraction of copyright information from source file is based on comments, the result is sometimes lackluster. Your may specify instruction to alter or set specific copyright entries in &quot;debian/fix.scanned.copyright&quot; file (or &quot;debian/&lt;source-package&gt;.fix.scanned.copyright&quot;).</p>
<p>cme stores the copyright information in a tree. Entries in &quot;fix.scanned.copyright&quot; provide instructions for traversing the cme tree and modifying entries. You can have a view of &quot;debian/copyright&quot; file translated in this syntax by running &quot;cme dump --format cml dpkg-copyright&quot;. Each line of this file will be handled by Config::Model::Loader to modify copyright information; the full syntax is documented in &quot;load string syntax&quot; in Config::Model::Loader section.</p> <h3>Example</h3>
<p>If the extracted copyright contains:</p>

<pre> Files: *
 Copyright: 2014-2015, Adam Kennedy &lt;adamk@cpan.org&gt; &quot;foobar
 License: Artistic or GPL-1+
</pre>
<p>You may add this line in &quot;debian/fix.scanned.copyright&quot; file:</p>

<pre> ! Files:&quot;*&quot; Copyright=~s/\s*&quot;.*//
</pre>
<p>This way, the copyright information will be updated from the file content but the extra &quot;&quot;foobar&quot; will always be removed during updates.</p>
<p>Comments are accepted in Perl and C++ style from the beginning of the line. Lines breaks are ignored.</p>
<p>Here's another more complex example:</p>

<pre> // added a global license, MIT license text is filled by Config::Model
 ! copyright License:MIT
 # don't forget '!' to go back to tree root
 ! copyright Files:&quot;pan/general/map-vector.h&quot; Copyright=&quot;2001,Andrei Alexandrescu&quot;
   License short_name=MIT
 # delete license text since short_name points to global  MIT license
   full_license~
 # use a loop there vvvvvv to clean up that vvvvvvvvvvvvvvvvvvvvvvv in all copyrights
 ! copyright   Files:~/.*/     Copyright=~s/all\s*rights\s*reserved//i
 # defeat spammer by replacing all '@' in emails of 3rdparty files
 # the operation :~/^3party/ loops over all Files entries that match ^3rdparty
 # and modify the copyright entry with a Perl substitution
 ! Files:~/^3rdparty/ Copyright=~s/@/(at)/
</pre>
<p>Sometimes, you might want to find an entry that spans multiple lines. You can do this by double quoting the whole value:</p>

<pre> ! Files:&quot;uulib/crc32.h
 uulib/uustring.h&quot; Copyright=&quot;2019 John Doe&quot;
</pre> <h2>Under the hood</h2>
<p>This section explains how cme merges the information from the existing &quot;debian/copyright&quot; file (the &quot;old&quot; information) with the information extracted by <i>licensecheck</i> (the &quot;new&quot; information):</p>
<dl> 
<dt>•</dt> 
<dd>The old and new information are compared in the form of file lists:</dd>
</dl> <ul> <li>New file entries are kept as is in the new list.</li> <li>When a file entry is found in both old and new lists, the new © and license short names are checked. If they are unknown, the information from the old list is copied in the new list.</li> <li>Old files entries not found in the new list are deleted.</li>
</ul> 
<ul> <li>File entries are coalesced in the new list to reduce redundancies (this mechanism is explained in this blog &lt;https://ddumont.wordpress.com/2015/04/05/improving-creation-of-debian-copyright-file&gt;)</li> <li>License entries are created, either attached to Files specification or as global licenses. License text is added for known license (actually known by Software::License)</li> <li>Directories (path ending with &quot;/*&quot;) from old list then checked:</li>
</ul> <ul> <li>Directory is found in the new list: the old information is clobbered by new information.</li> <li>Directory not found in new list but exists: the old information is copied in the new list.</li> <li>Directory is not found: the old information is discarded</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>Files entries are sorted and the new &quot;debian/copyright&quot; is generated.</dd>
</dl> <h2>update</h2>
<p>Updates data using the output &quot;scan_files&quot;&quot; in Dpkg::Copyright::Scanner.</p>
<p>Parameters in %args:</p>
<dl> 
<dt>quiet</dt> 
<dd>set to 1 to suppress progress messages. Should be used only in tests.</dd>
</dl>
<p>Otherwise, %args is passed to &quot;scan_files&quot;</p> <h2>AUTHOR</h2>
<p>Dominique Dumont &lt;dod@debian.org&gt;</p>
