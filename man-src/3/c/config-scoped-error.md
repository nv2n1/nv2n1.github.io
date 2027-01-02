---
title: "Config::Scoped::Error(3)"
name: "config-scoped-error"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-scoped-error/"
description: "Config:Scoped::Error – an exception class hierarchy based on Error.pm for Config::Scoped"
---

<p>Config:Scoped::Error – an exception class hierarchy based on Error.pm for Config::Scoped</p> <h2>SYNOPSIS</h2>
<pre><code>    use Config::Scoped::Error;
    Config::Scoped::Error::Parse-&gt;throw(
        -text =&gt; $parser_error,
        -file =&gt; $config_file,
        -line =&gt; $thisline,
    );
    Config::Scoped::Error::IO-&gt;throw(
        -text =&gt; "can't open file: $!",
        -file =&gt; $config_file,
        -line =&gt; $thisline,
    );
    Config::Scoped::Error::Validate::Macro-&gt;throw(
        -text =&gt; "macro redefinition: $macro_name",
        -file =&gt; $config_file,
        -line =&gt; $thisline,
    );</code></pre><h2>DESCRIPTION</h2>
<p>Config::Scoped::Error is a class hierarchy based on Error.pm. The following Exception class hierarchy is defined:</p>

<pre>    Config::Scoped::Error
    
        Config::Scoped::Error::Parse
        Config::Scoped::Error::Validate
            Config::Scoped::Error::Validate::Macro
            Config::Scoped::Error::Validate::Parameter
            Config::Scoped::Error::Validate::Declaration
            Config::Scoped::Error::Validate::Permissions
        Config::Scoped::Error::IO
</pre> <h2>SEE ALSO</h2>
<p>Config::Scoped, Error</p> <h2>AUTHOR</h2>
<p>Karl Gaissmaier &lt;karl.gaissmaier at uni-ulm.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2004-2008 by Karl Gaissmaier</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
