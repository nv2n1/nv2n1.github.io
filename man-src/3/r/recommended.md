---
title: "recommended(3)"
name: "recommended"
section: "3"
letter: "r"
url: "/docs/linux/man/3-recommended/"
description: "recommended – Load recommended modules on demand when available"
---

<p>recommended – Load recommended modules on demand when available</p> <h2>VERSION</h2>
<p>version 0.003</p> <h2>SYNOPSIS</h2>
<pre><code>    use recommended 'Foo::Bar', {
        'Bar::Baz' =&gt; '1.23',
        'Wibble'   =&gt; '0.14',
    };
    if ( recommended-&gt;has( 'Foo::Bar' ) ) {
        # do something with Foo::Bar
    }
    # default version required
    if ( recommended-&gt;has( 'Wibble' ) ) {
        # do something with Wibble if &gt;= version 0.14
    }
    # custom version required
    if ( recommended-&gt;has( 'Wibble', '0.10' ) ) {
        # do something with Wibble if &gt;= version 0.10
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module gathers a list of recommended modules and versions and provides means to check if they are available. It is a thin veneer around Module::Runtime.</p>
<p>There are two major benefits over using Module::Runtime directly:</p>
<ul> <li>Self-documents recommended modules together with versions at the top of your code, while still loading them on demand elsewhere.</li> <li>Dies if a recommended module exists but fails to compile, but doesn't die if the module is missing or the version is insufficient. This is not something that Module::Runtime offers in a single subroutine.</li>
</ul> <h2>USAGE</h2> <h3>import</h3>
<pre>    use recommended 'Foo::Bar', {
        'Bar::Baz' =&gt; '1.23',
        'Wibble'   =&gt; '0.14',
    };
</pre>
<p>Scalar import arguments are treated as module names with a minimum required version of zero. Hash references are treated as module/minimum-version pairs. If you repeat, the later minimum version overwrites the earlier one.</p>
<p>The list of modules and versions are kept separate for each calling package.</p> <h3>has</h3>
<pre>    recommended-&gt;has( $module );
    recommended-&gt;has( $module, $alt_minimum_version );
</pre>
<p>The &quot;has&quot; method takes a module name and optional alternative minimum version requirement and returns true if the following conditions are met:</p>
<ul> <li>the module was recommended in the current package (via &quot;use recommended&quot;)</li> <li>the module can be loaded</li> <li>the module meets the default or alternate minimum version</li>
</ul>
<p>Otherwise, it returns false. If the module exists but fails to compile, an error is thrown. This avoids some edge-cases where things are left in an incomplete state or subsequent normal loads of the module by other packages get a misleading error.</p>
<p>The module is loaded without invoking the module's &quot;import&quot; method, as running import on an optional module at runtime is just weird.</p> <h2>SEE ALSO</h2>
<ul> <li>Module::Runtime</li> <li>Test::Requires</li>
</ul> <h2>SUPPORT</h2> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/dagolden/recommended/issues&gt;. You will be notified automatically of any progress on your issue.</p> <h3>Source Code</h3>
<p>This is open source software. The code repository is available for public review and contribution under the terms of the license.</p>
<p>&lt;https://github.com/dagolden/recommended&gt;</p>

<pre>  git clone https://github.com/dagolden/recommended.git
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2014 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
