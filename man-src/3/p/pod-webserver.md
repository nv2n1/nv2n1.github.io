---
title: "Pod::Webserver(3)"
name: "pod-webserver"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-webserver/"
description: "Pod::Webserver – Minimal web server for local Perl documentation"
---

<p>Pod::Webserver -- Minimal web server for local Perl documentation</p> <h2>SYNOPSIS</h2>
<pre><code>  % podwebserver
  ...
  You can now open your browser to http://localhost:8020/</code></pre><h2>DESCRIPTION</h2>
<p>This module can be run as an application that works as a minimal web server to serve local Perl documentation. It's like perldoc except it works through your browser.</p>
<p>&quot;podwebserver -h&quot; displays help:</p>

<pre>        Pod::Webserver version 3.11
         Running under perl version 5.020002 for linux
        Usage:
          podwebserver                   = Start podwebserver on localhost:8020. Search @INC
          podwebserver -p 1234           = Start podwebserver on localhost:1234
          podwebserver -p 1234 -H blorp  = Start podwebserver on blorp:1234
          podwebserver -t 3600           = Auto-exit in 1 hour. Default =&gt; 86000 (24 hours)
                                               0 =&gt; No timeout, but does not work for me
          podwebserver -d /path/to/lib   = Ignore @INC, and only search within /path/to/lib
          podwebserver -e /path/to/skip  = Exclude /path/to/skip files
          podwebserver -q                = Quick startup (but no Table of Contents)
          podwebserver -v                = Run with verbose output to STDOUT
          podwebserver -h                = See this message
          podwebserver -V                = Show version information
        Run 'perldoc Pod::Webserver' for more information.
</pre> <h2>SECURITY (AND @INC)</h2>
<p>Pod::Webserver is not what you'd call a gaping security hole -- after all, all it does and could possibly do is serve HTML versions of anything you could get by typing &quot;perldoc SomeModuleName&quot;. Pod::Webserver won't serve files at arbitrary paths or anything.</p>
<p>But do consider whether you're revealing anything by basically showing off what versions of modules you've got installed; and also consider whether you could be revealing any proprietary or in-house module documentation.</p>
<p>And also consider that this exposes the documentation of modules (i.e., any Perl files that at all look like modules) in your @INC dirs -- and your @INC probably contains &quot;.&quot;! If your current working directory could contain modules <i>whose Pod</i> you don't want anyone to see, then you could do two things: The cheap and easy way is to just chdir to an uninteresting directory:</p>

<pre>  mkdir ~/.empty; cd ~/.empty; podwebserver
</pre>
<p>The more careful approach is to run podwebserver under perl in -T (taint) mode (as explained in perlsec), and to explicitly specify what extra directories you want in @INC, like so:</p>

<pre>  perl -T -Isomepath -Imaybesomeotherpath -S podwebserver
</pre>
<p>You can also use the -I trick (that's a capital &quot;igh&quot;, not a lowercase &quot;ell&quot;) to add dirs to @INC even if you're not using -T. For example:</p>

<pre>  perl -I/that/thar/Module-Stuff-0.12/lib -S podwebserver
</pre>
<p>An alternate approach is to use your shell's environment-setting commands to alter PERL5LIB or PERLLIB before starting podwebserver.</p>
<p>These -T and -I switches are explained in perlrun. But I'll note in passing that you'll likely need to do this to get your PERLLIB environment variable to be in @INC...</p>

<pre>  perl -T -I$PERLLIB -S podwebserver
</pre>
<p>(Or replacing that with PERL5LIB, if that's what you use.)</p> <h3>ON INDEXING '.' IN @INC</h3>
<p>Pod::Webserver uses the module Pod::Simple::Search to build the index page you see at http://yourservername:8020/ (or whatever port you choose instead of 8020). That module's indexer has one notable DWIM feature: it reads over @INC, except that it skips the &quot;.&quot; in @INC. But you can work around this by expressing the current directory in some other way than as just the single literal period -- either as some more roundabout way, like so:</p>

<pre>  perl -I./. -S podwebserver
</pre>
<p>Or by just expressing the current directory absolutely:</p>

<pre>  perl -I`pwd` -S podwebserver
</pre>
<p>Note that even when &quot;.&quot; isn't indexed, the Pod in files under it are still accessible -- just as if you'd typed &quot;perldoc whatever&quot; and got the Pod in <i>./whatever.pl</i></p> <h2>SEE ALSO</h2>
<p>This module is implemented using many CPAN modules, including: Pod::Simple::HTMLBatch Pod::Simple::HTML Pod::Simple::Search Pod::Simple</p>
<p>See also Pod::Perldoc and &lt;http://search.cpan.org/&gt;</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2004-2006 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>Repository</h2>
<p>&lt;https://github.com/ronsavage/Pod-Webserver&gt;</p> <h2>AUTHOR</h2>
<p>Original author: Sean M. Burke &quot;sburke@cpan.org&quot;.</p>
<p>Maintained by: Allison Randal &quot;allison@perl.org&quot; and Ron Savage &quot;ron@savage.net.au&quot;.</p>
