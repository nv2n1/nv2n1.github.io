---
title: "Badger(3)"
name: "badger"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger/"
description: "Badger – Perl Application Programming Toolkit"
---

<p>Badger – Perl Application Programming Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>    use Badger
        lib        =&gt; '../lib',     # like 'use lib' but relative to $Bin
        Filesystem =&gt; 'File Dir',   # import from Badger::Filesystem
    use Badger
        Filesystem =&gt; 'Dir File',
        Utils      =&gt; 'numlike textlike',
        Constants  =&gt; 'ARRAY HASH',
        Codecs     =&gt; [codec =&gt; 'base64'];</code></pre><p>This is equivalent to:</p><pre><code>    use Badger;
    use Badger::Filesystem 'Dir File';
    use Badger::Utils      'numlike textlike',
    use Badger::Constants  'ARRAY HASH',
    use Badger::Codecs      codec =&gt; 'base64';</code></pre><h2>DESCRIPTION</h2>
<p>The Badger toolkit is a collection of Perl modules designed to simplify the process of building object-oriented Perl applications. It provides a set of <i>foundation classes</i> upon which you can quickly build robust and reliable systems that are simple, sexy and scalable. See &quot;Badger::Intro&quot; for further information.</p>
<p>The &quot;Badger&quot; module is a front-end to other &quot;Badger&quot; modules. You can use it to import any of the exportable items from any other &quot;Badger&quot; module. Simply specify the module name, minus the &quot;Badger::&quot; prefix as a load option.</p>
<p>For example:</p>

<pre>    use Badger
        Filesystem =&gt; 'Dir File',
        Utils      =&gt; 'numlike textlike',
        Constants  =&gt; 'ARRAY HASH',
        Codecs     =&gt; [codec =&gt; 'base64'];
</pre>
<p>This is equivalent to:</p>

<pre>    use Badger;
    use Badger::Filesystem 'Dir File';
    use Badger::Utils      'numlike textlike',
    use Badger::Constants  'ARRAY HASH',
    use Badger::Codecs      codec =&gt; 'base64';
</pre>
<p>Note that multiple arguments for a module should be defined as a list reference.</p>

<pre>    use Badger
        ...etc...
        Codecs =&gt; [codec =&gt; 'base64'];
</pre>
<p>This is equivalent to:</p>

<pre>    use Badger::Codecs [codec =&gt; 'base64'];
</pre>
<p>Which is also equivalent to:</p>

<pre>    use Badger::Codecs codec =&gt; 'base64';
</pre> <h2>EXPORT HOOKS</h2>
<p>The &quot;Badger&quot; module can import items from any other &quot;Badger::*&quot; module, as shown in the examples above. The following export hook is also provided.</p> <h3>lib</h3>
<p>This performs the same task as &quot;use lib&quot; in adding a directory to your @INC module include path. However, there are two differences. First, you can specify a directory relative to the directory in which the script exists.</p>

<pre>    use Badger lib =&gt; '../perl/lib';
</pre>
<p>For example, consider a directory layout like this:</p>

<pre>    my_project/
        bin/
            example_script.pl
        perl/
            lib/
                My/
                    Module.pm
            t/
                my_module.t
</pre>
<p>The <i>my_project/example_script.pl</i> can be written like so:</p>

<pre>    #!/usr/bin/perl
    use Badger lib =&gt; '../perl/lib';
    use My::Module;
    # your code here...
</pre>
<p>This adds <i>my_project/perl/lib</i> to the include path so that the &quot;My::Module&quot; module can be correctly located. It is equivalent to the following code using the FindBin module.</p>

<pre>    #!/usr/bin/perl
    use FindBin '$Bin';
    use lib &quot;$Bin/../perl/lib&quot;;
    use My::Module;
</pre> <h2>METHODS</h2> <h3><b>hub()</b></h3>
<p>Returns a Badger::Hub object.</p> <h3><b>codec()</b></h3>
<p>Delegates to the Badger::Hub <b>codec()</b> method to return a Badger::Codec object.</p>

<pre>    my $base64  = Badger-&gt;codec('base64');
    my $encoded = $base64-&gt;encode($uncoded);
    my $decoded = $base64-&gt;decode($encoded);
</pre> <h3><b>config()</b></h3>
<p>Delegates to the Badger::Hub <b>codec()</b> method to return a Badger::Config object. This is still experimental.</p> <h2>TODO</h2>
<p>Other methods like <b>codec()</b> to access different &quot;Badger&quot; modules. These should be generated dynamically on demand.</p> <h2>BUGS</h2>
<p>Please report bugs or (preferably) send pull requests to merge bug fixes via the github repository: &lt;https://github.com/abw/Badger&gt;.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;.</p>
<p>With contributions from Brad Bowman and Michael Grubb, and code, inspiration and insight borrowed from many other module authors.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2012 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&lt;http://badgerpower.com/&gt;</p>
<p>&lt;https://github.com/abw/Badger&gt;</p>
