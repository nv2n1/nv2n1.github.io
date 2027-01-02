---
title: "Module::Extract::VERSION(3)"
name: "module-extract-version"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-extract-version/"
description: "Module::Extract::VERSION – Extract a module version safely"
---

<p>Module::Extract::VERSION – Extract a module version safely</p> <h2>SYNOPSIS</h2>
<pre><code>        use Module::Extract::VERSION;
        my $version   # just the version
                = Module::Extract::VERSION-&gt;parse_version_safely( $file );
        my @version_info # extra info
                = Module::Extract::VERSION-&gt;parse_version_safely( $file );</code></pre><h2>DESCRIPTION</h2>
<p>This module lets you pull out of module source code the version number for the module. It assumes that there is only one $VERSION in the file and the entire $VERSION statement is on the same line.</p> <h3>Class methods</h3>
<dl> 
<dt>$class-&gt;parse_version_safely( FILE );</dt> 
<dd>Given a module file, return the module version. This works just like &quot;mldistwatch&quot; in PAUSE. It looks for the single line that has the $VERSION statement, extracts it, evals it in a Safe compartment, and returns the result. <p>In scalar context, it returns just the version as a string. In list context, it returns the list of:</p>  <pre>        sigil
        fully-qualified variable name
        version value
        file name
        line number of $VERSION
    </pre> </dd>
</dl> <h2>SOURCE AVAILABILITY</h2>
<p>This code is in Github:</p>

<pre>        https://github.com/briandfoy/module-extract-version.git
</pre> <h2>AUTHOR</h2>
<p>brian d foy, &quot;&lt;briandfoy@pobox.com&gt;&quot;</p>
<p>I stole the some of this code from &quot;mldistwatch&quot; in the PAUSE code by Andreas König, but I've moved most of it around.</p>
<p>Andrey Starodubtsev added code to handle the v5.12 and v5.14 &quot;package&quot; syntax.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2008-2026, brian d foy &quot;&lt;briandfoy@pobox.com&gt;&quot;. All rights reserved.</p>
<p>You may redistribute this under the Artistic License 2.0.</p>
