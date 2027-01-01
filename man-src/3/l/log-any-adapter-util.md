---
title: "Log::Any::Adapter::Util(3)"
name: "log-any-adapter-util"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-any-adapter-util/"
description: "Log::Any::Adapter::Util – Common utility functions for Log::Any"
---

<p>Log::Any::Adapter::Util – Common utility functions for Log::Any</p> <h2>VERSION</h2>
<p>version 1.720</p> <h2>DESCRIPTION</h2>
<p>This module has utility functions to help develop Log::Any::Adapter subclasses or Log::Any::Proxy formatters/filters. It also has some functions used in internal testing.</p> <h2>SUBROUTINES</h2> <h3>logging_methods</h3>
<p>Returns a list of all logging method. E.g. &quot;trace&quot;, &quot;info&quot;, etc.</p> <h3>detection_methods</h3>
<p>Returns a list of detection methods. E.g. &quot;is_trace&quot;, &quot;is_info&quot;, etc.</p> <h3>logging_and_detection_methods</h3>
<p>Returns a list of logging and detection methods (but not aliases).</p> <h3>log_level_aliases</h3>
<p>Returns key/value pairs mapping aliases to &quot;official&quot; names. E.g. &quot;err&quot; maps to &quot;error&quot;.</p> <h3>logging_aliases</h3>
<p>Returns a list of logging alias names. These are the keys from &quot;log_level_aliases&quot;.</p> <h3>detection_aliases</h3>
<p>Returns a list of detection aliases. E.g. &quot;is_err&quot;, &quot;is_fatal&quot;, etc.</p> <h3>numeric_level</h3>
<p>Given a level name (or alias), returns the numeric value described above under log level constants. E.g. &quot;err&quot; would return 3.</p> <h3>dump_one_line</h3>
<p>Given a reference, returns a one-line Data::Dumper dump with keys sorted.</p> <h3>make_method</h3>
<p>Given a method name, a code reference and a package name, installs the code reference as a method in the package.</p> <h3>require_dynamic (DEPRECATED)</h3>
<p>Given a class name, attempts to load it via require unless the class already has a constructor available. Throws an error on failure. Used internally and may become private in the future.</p> <h3>read_file (DEPRECATED)</h3>
<p>Slurp a file. Does *not* apply any layers. Used for testing and may become private in the future.</p> <h3>cmp_deeply (DEPRECATED)</h3>
<p>Compares dump_one_line results for two references. Also takes a test label as a third argument. Used for testing and may become private in the future.</p> <h2>USAGE</h2>
<p>Nothing is exported by default.</p> <h3>Log level constants</h3>
<p>If the &quot;:levels&quot; tag is included in the import list, the following numeric constants will be imported:</p>

<pre>    EMERGENCY =&gt; 0
    ALERT     =&gt; 1
    CRITICAL  =&gt; 2
    ERROR     =&gt; 3
    WARNING   =&gt; 4
    NOTICE    =&gt; 5
    INFO      =&gt; 6
    DEBUG     =&gt; 7
    TRACE     =&gt; 8
</pre> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>Doug Bell &lt;preaction@cpan.org&gt;</li> <li>Daniel Pittman &lt;daniel@rimspace.net&gt;</li> <li>Stephen Thirlwall &lt;sdt@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Jonathan Swartz, David Golden, and Doug Bell.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
