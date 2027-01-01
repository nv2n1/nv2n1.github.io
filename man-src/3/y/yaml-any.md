---
title: "YAML::Any(3)"
name: "yaml-any"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-any/"
description: "YAML::Any – Pick a YAML implementation and use it."
---

<p>YAML::Any – Pick a YAML implementation and use it.</p> <h2>STATUS</h2>
<p>WARNING: This module will soon be deprecated. The plan is that YAML.pm itself will act like an <i>Any</i> module.</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::Any;
    $YAML::Indent = 3;
    my $yaml = Dump(@objects);</code></pre><h2>DESCRIPTION</h2>
<p>There are several YAML implementations that support the Dump/Load API. This module selects the best one available and uses it.</p> <h2>ORDER</h2>
<p>Currently, YAML::Any will choose the first one of these YAML implementations that is installed on your system:</p>
<ul> <li>YAML::XS</li> <li>YAML::Syck</li> <li>YAML::Old</li> <li>YAML</li> <li>YAML::Tiny</li>
</ul> <h2>OPTIONS</h2>
<p>If you specify an option like:</p>

<pre>    $YAML::Indent = 4;
</pre>
<p>And YAML::Any is using YAML::XS, it will use the proper variable: $YAML::XS::Indent.</p> <h2>SUBROUTINES</h2>
<p>Like all the YAML modules that YAML::Any uses, the following subroutines are exported by default:</p>
<ul> <li>Dump</li> <li>Load</li>
</ul>
<p>and the following subroutines are exportable by request:</p>
<ul> <li>DumpFile</li> <li>LoadFile</li>
</ul> <h2>METHODS</h2>
<p>YAML::Any provides the following class methods.</p>
<dl> 
<dt>&quot;YAML::Any-&gt;order&quot;</dt> 
<dd>This method returns a list of the current possible implementations that YAML::Any will search for.</dd> 
<dt>&quot;YAML::Any-&gt;implementation&quot;</dt> 
<dd>This method returns the implementation the YAML::Any will use. This result is obtained by finding the first member of YAML::Any-&gt;order that is either already loaded in %INC or that can be loaded using &quot;require&quot;. If no implementation is found, an error will be thrown.</dd>
</dl> <h2>EXAMPLES</h2> <h3>DumpFile and LoadFile</h3>
<p>Here is an example for &quot;DumpFile&quot;:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use YAML::Any qw(DumpFile);
    my $ds =
    {
        array =&gt; [5,6,100],
        string =&gt; &quot;Hello&quot;,
    };
    DumpFile(&quot;hello.yml&quot;, $ds);
</pre>
<p>When run, this creates a file called &quot;hello.yml&quot; in the current working directory, with the following contents.</p>

<pre>    ---
    array:
    - 5
    - 6
    - 100
    string: Hello
</pre>
<p>In turn, the following &quot;LoadFile&quot; example, loads the contents from there and accesses them:</p>

<pre>    #!/usr/bin/perl
    use strict;
    use warnings;
    use YAML::Any qw(LoadFile);
    my ($ds) = LoadFile(&quot;hello.yml&quot;);
    print &quot;String == '&quot;, $ds-&gt;{string}, &quot;'\n&quot;;
</pre>
<p>Assuming &quot;hello.yml&quot; exists, and is as created by the &quot;DumpFile&quot; example, it prints:</p>

<pre>    $ perl load.pl
    String == 'Hello'
    $
</pre> <h2>AUTHOR</h2>
<p>Ingy döt Net &lt;ingy@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2014. Ingy döt Net</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
