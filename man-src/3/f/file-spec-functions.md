---
title: "File::Spec::Functions(3)"
name: "file-spec-functions"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-spec-functions/"
description: "File::Spec::Functions – portably perform operations on file names"
---

<p>File::Spec::Functions – portably perform operations on file names</p> <h2>SYNOPSIS</h2>
<pre><code>        use File::Spec::Functions;
        my $x = catfile('a', 'b');</code></pre><h2>DESCRIPTION</h2>
<p>This module exports convenience functions for all of the class methods provided by File::Spec.</p>
<p>For a reference of available functions, please consult File::Spec::Unix, which contains the entire set, and which is inherited by the modules for other platforms. For further information, please see File::Spec::Mac, File::Spec::OS2, File::Spec::Win32, or File::Spec::VMS.</p> <h3>Exports</h3>
<p>The following functions are exported by default.</p>

<pre>        canonpath
        catdir
        catfile
        curdir
        rootdir
        updir
        no_upwards
        file_name_is_absolute
        path
</pre>
<p>The following functions are exported only by request.</p>

<pre>        devnull
        tmpdir
        splitpath
        splitdir
        catpath
        abs2rel
        rel2abs
        case_tolerant
</pre>
<p>All the functions may be imported using the &quot;:ALL&quot; tag.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 by the Perl 5 Porters. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>File::Spec, File::Spec::Unix, File::Spec::Mac, File::Spec::OS2, File::Spec::Win32, File::Spec::VMS, ExtUtils::MakeMaker</p>
