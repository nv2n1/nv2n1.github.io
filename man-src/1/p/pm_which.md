---

title: "pm_which(1)"
name: "pm_which"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pm_which/"
description: "pm_which – find installed modules"
---

<p>pm_which – find installed modules</p> <h2>SYNOPSIS</h2>
<pre><code>    pm_which [ options ] module(s)
    Returns the path to the given module(s)</code></pre><h3>OPTIONS</h3><pre><code>    -q, --quiet     Just print paths
    -p, --paths     Just convert the module name into a relative path
    -a, --all       Print all paths, not just the first one found
    -n, --namespace Print all modules in the given namespace
    -m              Only print module names, not paths
    -V              Show module version
    -I libpath      Add a path to search (like perl -I)
    -d, --dump      Dump paths that would be searched (@INC by default)
    -h, --help      Print this message
    -v, --version   Print version information
    -               Read modules from stdin, one per line</code></pre><h2>DESCRIPTION</h2>
<p>This tool reports the locations of installed perl modules.</p>
<p>By default it lists the location of each specified module that would be loaded by require.</p> <h2>OPTION DETAILS</h2> <h3>quiet</h3>
<p>Under quiet mode, module names are suppressed and missing modules are not reported.</p>
<p>Normal output:</p>

<pre>    $ pm_which Module::One Module::Two Missing::Module
    Module::One     - /path/to/Module/One.pm
    Module::Two     - /path/to/Module/Two.pm
    Missing::Module - not found
</pre>
<p>Under --quiet:</p>

<pre>    $ pm_which -q Module::One Module::Two Missing::Module
    /path/to/Module/One.pm
    /path/to/Module/Two.pm
</pre> <h3>paths</h3>
<p>In &quot;paths&quot; mode, each module is simply converted into a relative file path. This is possible even when the module is not installed.</p>

<pre>    $ pm_which -p Missing::Module
    Missing/Module.pm
</pre> <h3>all</h3>
<p>When the &quot;all&quot; switch is specified, all installed modules will be reported, not just the first one. This is useful for determining when there is a module installed in multiple locations.</p>

<pre>    $ pm_which -a MyModule
    /path/to/MyModule.pm
    /home/me/perl/MyModule.pm
</pre> <h3>namespace</h3>
<p>Arguments are taken as namespaces to search under.</p>

<pre>    $ pm_which -n MyModule
    MyModule            - /path/to/MyModule.pm
    MyModule::Foo       - /path/to/MyModule/Foo.pm
    MyModule::Foo::Bar  - /path/to/MyModule/Foo/Bar.pm
</pre> <h3>-m</h3>
<p>Disables printing of module paths. This is only really useful in conjunction with --namespace.</p>

<pre>    $ pm_which -nm MyModule
    MyModule
    MyModule::Foo
    MyModule::Foo::Bar
</pre> <h3>-V</h3>
<p>Prints the version of each module, according to ExtUtils::MakeMaker.</p>

<pre>    $ pm_which -V MyModule
    MyModule - /path/to/MyModule.pm [ 1.00 ]
    $ pm_which -Vnm MyModule
    MyModule [ 1.00 ]
    MyModule::Foo [ 0.01 ]
    MyModule::Foo::Bar [ undef ]
</pre> <h3>dump</h3>
<p>Dumps the paths that would be searched and exits. This is @INC modified by any -I switches.</p>

<pre>    $ pm_which --dump
    /usr/lib/perl5/site_perl/5.8.6
    /usr/lib/perl5/vendor_perl/5.8.6
    ...
    $ pm_which -I lib --dump -I blib/lib
    lib
    blib/lib
    /usr/lib/perl5/site_perl/5.8.6
    ...
</pre> <h3>version</h3>
<p>Prints the version number of the script, plus the version and path of Module::Util that was loaded.</p> <h2>EXIT CODES</h2>
<ul> <li>0 - Everything was OK</li> <li>1 - Initialisation failed (bad switches?)</li> <li>2 - Some modules were not installed</li>
</ul> <h2>SEE ALSO</h2>
<p>This utility comes with Module::Util.</p> <h2>AUTHOR</h2>
<p>Matt Lawrence &lt;mattlaw@cpan.org&gt;</p>
