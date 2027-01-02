---
title: "Debian::Javahelper::Java(3)"
name: "debian-javahelper-java"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-javahelper-java/"
description: "Debian::Javahelper::Java – Javahelper core library."
---

<p>Debian::Javahelper::Java – Javahelper core library.</p> <h2>SYNOPSIS</h2>
<pre><code> use Debian::Javahelper::Java;
 
 my @paths = scan_javadoc("/usr/share/doc/libfreemarker-doc/api/");
 print "Freemarker is linked to the following APIs: \n - ",
       join("\n - ", @paths), "\n";
 my @packnames = find_package_for_existing_files("/bin/ls",
                 "/bin/bash");
 print "/bin/ls and /bin/bash are installed via: ",
       join(", ", @packnames), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module is used by various javahelpers to share common code.</p>
<p>Please note this API is not stable and backwards compatibility is not guaranteed at the current time. Please contact the maintainers if you are interested in a stable API.</p> <h3>Methods</h3>
<dl> 
<dt>scan_javadoc($path)</dt> 
<dd>Scans the javadoc at <b>$path</b><b></b> and returns a list of javadocs it is linked to on the system. <p>Currently it ignores all javadocs linked via other locations than <i>/usr/share/doc</i> and it also makes an assumption that the linked javadoc is in /usr/share/doc/&lt;package&gt;/&lt;dir-or-symlink&gt;. Of course, all Java Policy compliant packages provide their javadoc from there.</p> <p>If /usr/share/doc/&lt;package&gt;/&lt;dir-or-symlink&gt; appears to be a symlink, then it is followed (except for default-jdk-doc).</p> </dd> 
<dt>find_package_for_existing_files(@files)</dt> 
<dd>Consults <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) to see which packages provides <b>@files</b><b></b> and returns this list. All entries in <b></b><b>@files</b><b></b> must exists (but is not required to be files) and should not be used on a directory. <p>Furthermore all entries must be given with absolute path.</p> </dd> 
<dt>parse_manifest_fd($fd, $filename)</dt> 
<dd>Parses a manifest from <b>$fd</b><b></b>, which must be a readable filehandle, and returns a Debian::Javahelper::Manifest. <p><b>$filename</b><b></b> is only used to report parsing errors and should be something that identifies the source of <b></b><b>$fd</b><b></b>.</p> </dd> 
<dt>write_manifest_fd($manifest, $fd, $filename)</dt> 
<dd>Writes <b>$manifest</b><b></b> to the writable filehandle <b></b><b>$fd</b><b></b>. <b></b><b>$manifest</b><b></b> must be a Debian::Javahelper::Manifest. <p><b>$filename</b><b></b> is only used to report errors and should be something that identifies <b></b><b>$fd</b><b></b>.</p> </dd> 
<dt>write_manifest_section_fd($section, $fd, $filename)</dt> 
<dd>Writes <b>$section</b><b></b> to the writable filehandle <b></b><b>$fd</b><b></b>. <b></b><b>$section</b><b></b> must be a Debian::Javahelper::ManifestSection. <p><b>$filename</b><b></b> is only used to report errors and should be something that identifies <b></b><b>$fd</b><b></b>.</p> <p>NB: Helper - Not exported.</p> </dd> 
<dt>slurp_file($file)</dt> 
<dd>Reads all lines in <b>$file</b><b></b> and returns them as a list. <p>NB: Helper - Not exported.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>Debian::Javahelper::Manifest</b>(3) <b>Debian::Javahelper::ManifestSection</b>(3)</p> <h2>AUTHOR</h2>
<p>Niels Thykier &lt;niels@thykier.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2010 by Niels Thykier</p>
<p>This module is free software; you may redistribute it and/or modify it under the terms of GNU GPL 2.</p>
