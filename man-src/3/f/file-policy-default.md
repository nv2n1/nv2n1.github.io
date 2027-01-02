---
title: "File::Policy::Default(3)"
name: "file-policy-default"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-policy-default/"
description: "File::Policy::Default – Default policy for file I/O functions"
---

<p>File::Policy::Default – Default policy for file I/O functions</p> <h2>SYNOPSIS</h2>
<pre><code>        use File::Policy;
        use File::Policy qw/check_safe/;   # to import a specific subroutine
        use File::Policy qw/:all/;         # to import all subroutines
        #Checking I/O policy
        check_safe($filename, 'r');
        check_safe($filename, 'w');
        #Portable directory locations
        $logdir = get_log_dir();
        $tmpdir = get_temp_dir();</code></pre><h2>DESCRIPTION</h2>
<p>This defines the default (unrestricted) policy for file I/O with modules such as File::Slurp::WithinPolicy. You may replace this default policy with one for your organisation.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>check_safe</dt> 
<dd> <pre>        check_safe( FILENAME , MODE );
    </pre> <p>Checks a filename is safe - dies if not. MODE is r (read) or w (write). Default is no restrictions on file I/O.</p> </dd> 
<dt>get_temp_dir</dt> 
<dd> <pre>        $temporary_directory = get_temp_dir();
    </pre> <p>Returns the path to temporary directory from the TEMP environment variable or <b>File::Spec::Functions::tmpdir()</b>. Note that any return value will have been cleared of a trailing slash.</p> </dd> 
<dt>get_log_dir</dt> 
<dd> <pre>        $log_directory = get_log_dir();
    </pre> <p>Returns the path to log directory from the LOGDIR environment variable or the current directory. Note that any return value will have been cleared of a trailing slash.</p> </dd>
</dl> <h2>VERSION</h2>
<p>$Revision: 1.6 $ on $Date: 2005/05/18 15:57:28 $ by $Author: johna $</p> <h2>AUTHOR</h2>
<p>John Alden &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
