---
title: "MooseX::YAML(3)"
name: "moosex-yaml"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-yaml/"
description: "MooseX::YAML – DWIM loading of Moose objects from YAML"
---

<p>MooseX::YAML – DWIM loading of Moose objects from YAML</p> <h2>SYNOPSIS</h2>
<pre><code>        # given some class:
        package My::Module;
        use Moose;
        has package =&gt; (
                is =&gt; "ro",
                init_arg =&gt; "name",
        );
        has version =&gt; (
                is  =&gt; "rw",
                init_arg =&gt; undef,
        );
        sub BUILD { shift-&gt;version(3) }
        # load an object like so:       
        use MooseX::YAML qw(Load -xs);
        my $obj = Load(&lt;&lt;'YAML');
        --- !My::Module # this syntax requires YAML::XS
        name: "MooseX::YAML"
        YAML
        $obj-&gt;package; # "MooseX::YAML"
        $obj-&gt;version; # 3, BUILD was called</code></pre><h2>DESCRIPTION</h2>
<p>This module provides DWIM loading of Moose based objects from YAML documents.</p>
<p>Any hashes blessed into a Moose class will be replaced with a properly constructed instance (respecting init args, &quot;BUILDALL&quot;, and the meta instance type).</p>
<p>This is similar to YAML::Active in that certain nodes in the loaded YAML documented are treated specially.</p> <h2>EXPORTS</h2>
<p>All exports are setup by Sub::Exporter using currying.</p>
<p>&quot;-xs&quot;, &quot;-syck&quot; or &quot;-pp&quot; can be specified to specify YAML::XS, YAML::Syck or YAML on a per import basis.</p>
<p>If no driver is explicitly chosen YAML::XS will be tried first, falling back to YAML.</p>
<dl> 
<dt>Load</dt> 
 
<dt>LoadFile</dt> 

</dl> <h2>VERSION CONTROL</h2>
<p>This module is maintained using Darcs. You can get the latest version from &lt;http://nothingmuch.woobling.org/code&gt;, and use &quot;darcs send&quot; to commit changes.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT</h2>
<pre>        Copyright (c) 2008 Yuval Kogman. All rights reserved
        This program is free software; you can redistribute
        it and/or modify it under the same terms as Perl itself.
</pre>
