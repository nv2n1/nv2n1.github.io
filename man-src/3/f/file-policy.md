---
title: "File::Policy(3)"
name: "file-policy"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-policy/"
description: "File::Policy – Site policy for file I/O functions"
---

<p>File::Policy – Site policy for file I/O functions</p> <h2>SYNOPSIS</h2>
<pre><code>        use File::Policy;
        use File::Policy qw/check_safe/;   # to import a specific subroutine
        use File::Policy qw/:all/;         # to import all subroutines
        #Checking I/O policy
        check_safe($filename, 'r');
        check_safe($filename, 'w');
        #Preferred directory locations
        $logdir = get_log_dir();
        $tmpdir = get_temp_dir();</code></pre><h2>DESCRIPTION</h2>
<p>This defines the policy for file I/O with modules such as File::Slurp::WithinPolicy. The purpose is to allow systems administrators to define locations and restrictions for applications' file I/O and give app developers a policy to follow. Note that the module doesn't ENFORCE the policy - application developers can choose to ignore it (and systems administrators can choose not to install their applications if they do!).</p>
<p>You may control which policy gets applied by creating a File::Policy::Config module with an IMPLEMENTATION constant. You may write your own policy as a module within the File::Policy:: namespace.</p>
<p>By default (if no File::Policy::Config is present), the File::Policy::Default policy gets applied which doesn't impose any restrictions and provides reasonable default locations for temporary and log files.</p>
<p>The motivation behind this module was a standard, flexible approach to allow a site wide file policy to be defined. This will be most useful in large environments where a few sysadmins are responsible for code written by many other people. Simply ensuring that submitted code calls <b>check_safe()</b> ensures file access is sane, reducing the amount of effort required to do a security audit.</p>
<p>If your code is not security audit'd, or you are the only developer at your site, this might be overkill. However you may consider it good practise regardless and protection against paths in your code getting corrupted accidentally or maliciously in the future.</p>
<p>There are two major benefits of using this module. One, sites that do implement a policy can more easily integrate your code in a standard way. If you have a file policy at your site, you can apply different policies (via File::Policy::Config) in different environments (production, integration test, development) and the appropriate policy is automatically applied without having to change your code or configs.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>check_safe</dt> 
<dd> <pre>        check_safe( FILENAME , MODE );
    </pre> <p>Checks FILENAME is safe - dies if not. MODE is r (read) or w (write).</p> </dd> 
<dt>get_temp_dir</dt> 
<dd> <pre>        $temporary_directory = get_temp_dir();
    </pre> <p>Returns the path to temporary directory. Note that any return value will have been cleared of a trailing slash.</p> </dd> 
<dt>get_log_dir</dt> 
<dd> <pre>        $log_directory = get_log_dir();
    </pre> <p>Returns the path to log directory. Note that any return value will have been cleared of a trailing slash.</p> </dd>
</dl> <h2>DEFINING YOUR OWN POLICY</h2>
<p>To implement your own custom policy</p>

<pre>  cp File/Policy/Default.pm File/Policy/YourPolicy.pm
</pre>
<p>and modify YourPolicy accordingly. Then, create File/Policy/Config.pm containing:</p>

<pre>  use constant IMPLEMENTATION =&gt; 'YourPolicy';
</pre>
<p>Now having used File::Policy, calling check_safe in your scripts will enforce your policy (as well as give you access to log and temp paths in locations you recommend).</p> <h2>SEE ALSO</h2>
<p>File::Policy::Default, Safe</p> <h2>VERSION</h2>
<p>$Revision: 1.5 $ on $Date: 2005/05/18 15:58:21 $ by $Author: johna $</p> <h2>AUTHOR</h2>
<p>John Alden &lt;cpan _at_ bbc _dot_ co _dot_ uk&gt;</p> <h2>COPYRIGHT</h2>
<p>(c) BBC 2005. This program is free software; you can redistribute it and/or modify it under the GNU GPL.</p>
<p>See the file COPYING in this distribution, or http://www.gnu.org/licenses/gpl.txt</p>
