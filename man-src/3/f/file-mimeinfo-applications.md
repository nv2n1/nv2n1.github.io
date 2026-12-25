---
title: "File::MimeInfo::Applications(3)"
name: "file-mimeinfo-applications"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-mimeinfo-applications/"
description: "File::MimeInfo::Applications – Find programs to open a file by mimetype"
---

<p>File::MimeInfo::Applications – Find programs to open a file by mimetype</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::MimeInfo::Magic;
  use File::MimeInfo::Applications;
  my $file = '/foo/bar';
  my $mimetype = mimetype($file)
    || die "Could not find mimetype for $file\n";
  my ($default, @other) = mime_applications($mimetype);
  if (defined $default) {
    $default-&gt;system($file)
  }
  else {
    # prompt user with choice from @others
    # ...
  }</code></pre><h2>DESCRIPTION</h2>
<p>This module tries to find applications that can open files with a certain mimetype. This is done in the way suggested by the freedesktop Desktop Entry specification. This module is intended to be compatible with file managers and other applications that implement this specification.</p>
<p>This module depends on File::DesktopEntry being installed.</p>
<p>To use this module effectively you need to have the desktop-file-utils package from freedesktop and run update-desktop-database after installing new .desktop files. See &lt;http://www.freedesktop.org/wiki/Software/desktop-file-utils&gt;.</p>
<p>At the moment of writing this module is compatible with the way Nautilus (Gnome) and with Thunar (XFCE) handle applications for mimetypes. I understand KDE is still working on implementing the freedesktop mime specifications but will follow. At the very least all perl applications using this module are using the same defaults.</p> <h2>EXPORT</h2>
<p>All methods are exported by default.</p> <h2>METHODS</h2>
<dl> 
<dt>mime_applications(MIMETYPE)</dt> 
<dd>Returns an array of File::DesktopEntry objects. The first is the default application for this mimetype, the rest are applications that say they can handle this mimetype. <p>If the first result is undefined there is no default application and it is good practice to ask the user which application he wants to use.</p> </dd> 
<dt>mime_applications_all(MIMETYPE)</dt> 
<dd>Like mime_applications() but also takes into account applications that can open mimetypes from which MIMETYPE inherits. Parent mimetypes tell something about the data format, all code inherits from text/plain for example.</dd> 
<dt>&quot;mime_applications_set_default(MIMETYPE, APPLICATION)&quot;</dt> 
<dd>Save a default application for this mimetype. This action will affect other applications using the same mechanism to find a default application. <p>APPLICATION can either be a File::DesktopEntry object or the basename of a .desktop file.</p> </dd> 
<dt>&quot;mime_applications_set_custom(MIMETYPE, COMMAND)&quot;</dt> 
<dd>Save a custom shell command as default application. Generates a DesktopEntry file on the fly and calls &quot;mime_applications_set_custom&quot;. Returns the DesktopEntry object. <p>No checks are done at all on COMMAND. It should however contain at least one word.</p> </dd>
</dl> <h2>NOTES</h2>
<p>This module looks for associations files in the order specified in version 1.0 of the MIME applications specification. It will also attempt a last-resort fallback to the legacy file <i>$XDG_DATA_HOME</i><i>/applications/defaults.list</i>. In all cases, it will only write to the recommended per-user defaults file located at <i></i><i>$XDG_CONFIG_HOME</i><i>/mimeapps.list</i>.</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg &lt;pardus@cpan.org&gt; Maintained by Michiel Beijen &lt;mb@x14.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2005, 2012 Jaap G Karssenberg. All rights reserved. Copyright (c) 2013-2026 Michiel W. Beijen. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::DesktopEntry, File::MimeInfo, File::MimeInfo::Magic, File::BaseDir</p>
<p>&lt;http://freedesktop.org/wiki/Software/desktop-file-utils/&gt; &lt;http://freedesktop.org/wiki/Specifications/mime-apps-spec/&gt;</p>
