---
title: "File::MimeInfo::Rox(3)"
name: "file-mimeinfo-rox"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-mimeinfo-rox/"
description: "File::MimeInfo::Rox – Open files by mimetype \"Rox style\""
---

<p>File::MimeInfo::Rox – Open files by mimetype &quot;Rox style&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::MimeInfo::Magic;
  use File::MimeInfo::Rox qw/:magic/;
  # open some file with the appropriate program
  mime_system($somefile);
  # more verbose version
  my $mt = mimetype($somefile)
    || die "Could not find mimetype for $somefile\n";
  mime_system($somefile, $mt)
    || die "No program to open $somefile available\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module tries to mimic the behaviour of the rox file browser &lt;http://rox.sf.net&gt; when &quot;opening&quot; data files. It determines the mime type and searches in rox's &quot;Choices&quot; directories for a program to handle that mimetype.</p>
<p>See the rox documentation for an extensive discussion of this mechanism.</p> <h2>EXPORT</h2>
<p>The methods &quot;mime_exec&quot; and &quot;mime_system&quot; are exported, if you use the export tag &quot;:magic&quot; you get the same methods but File::MimeInfo::Magic will be used for mimetype lookup.</p> <h2>ENVIRONMENT</h2>
<p>The environment variable &quot;CHOICESPATH&quot; is used when searching for rox's config dirs. It defaults to &quot;$ENV{HOME}/Choices:/usr/local/share/Choices:/usr/share/Choices&quot;</p> <h2>METHODS</h2>
<dl> 
<dt>mime_system($file)</dt> 
 
<dt>&quot;mime_system($file, $mimetype, @_)&quot;</dt> 
<dd>Try to open $file with the appropriate program for files of it's mimetype. You can use $mimetype to force the mimetype. Also if you already know the mimetype it saves a lot of time to just tell it. <p>If either the mimetype couldn't be determined or no appropriate program could be found &quot;undef&quot; is returned. If the actual system fails an exception is raised.</p> <p>All remaining arguments are passed on to the handler.</p> </dd> 
<dt>mime_exec($file)</dt> 
 
<dt>&quot;mime_exec($file, $mimetype, @_)&quot;</dt> 
<dd>Like mime_system() but uses exec instead of system, so it <b>never returns</b> if successful.</dd> 
<dt>suggest_script_name($mimetype)</dt> 
<dd>Returns the list &quot;($dir, $file)&quot; for the suggested place to write new script files (or symlinks) for mimetype $mimetype. The suggested dir doesn't need to exist.</dd>
</dl> <h2>AUTHOR</h2>
<p>Jaap Karssenberg &lt;pardus@cpan.org&gt; Maintained by Michiel Beijen &lt;mb@x14.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003, 2012 Jaap G Karssenberg. All rights reserved. Copyright (c) 2013-2026 Michiel W. Beijen. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::MimeInfo, File::MimeInfo::Magic, &lt;http://rox.sourceforce.net&gt;</p>
