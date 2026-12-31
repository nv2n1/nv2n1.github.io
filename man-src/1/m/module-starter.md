---

title: "module-starter(1)"
name: "module-starter"
section: "1"
letter: "m"
url: "/docs/linux/man/1-module-starter/"
description: "module-starter – creates a skeleton module distribution"
---

<p>module-starter – creates a skeleton module distribution</p> <h2>VERSION</h2>
<p>version 1.80</p> <h2>SYNOPSIS</h2>
<p>module-starter [options]</p><p>Options:</p><pre><code>    --module=module  Module name (required, repeatable)
    --distro=name    Distribution name (optional)
    --dir=dirname    Directory name to create new module in (optional)
    --builder=module Build with 'ExtUtils::MakeMaker' or 'Module::Build'
    --eumm           Same as --builder=ExtUtils::MakeMaker
    --mb             Same as --builder=Module::Build
    --mi             Same as --builder=Module::Install (discouraged)
    --author=name    Author's name (taken from getpwuid if not provided)
                     and Email address ( taken from $ENV{EMAIL} if Author's name is not provided )
                     Format: Author Name &lt;author_email@domain.tld&gt;
                     This option can be supplied multiple times for projects 
                     that have multiple authors.
    --github=login   Create links to the author's GitHub issue tracker
    --ignores=type   Ignore type files to include (repeatable)
    --license=type   License under which the module will be distributed
                     (default is artistic2)
    --genlicense     Generate LICENSE file according to specified license
    --minperl=ver    Minimum Perl version required (optional;
                     default is 5.008003)
    --fatalize       Generate code that causes all warnings to be fatal with:
                     use warnings FATAL =&gt; 'all'
    --verbose        Print progress messages while working
    --force          Delete pre-existing files if needed
    --help           Show this message</code></pre><p>Available Licenses:</p><pre><code>    perl, artistic, artistic2, mit, mozilla, mozilla2, bsd, freebsd, cc0,
    gpl, lgpl, gpl3, lgpl3, agpl3, apache, qpl</code></pre><p>You may also specify any Software::License subclass or CPAN Meta Spec license string.</p><p>Available Ignore Types:</p><pre><code>    cvs, git, hg, manifest, generic
    (NOTE: If manifest is included, the MANIFEST file will be skipped
    and only a MANIFEST.SKIP file will be included.)</code></pre><p>Example:</p><pre><code>    module-starter --module=Foo::Bar,Foo::Bat \
        --author="Andy Lester &lt;andy@petdance.com&gt;"
    module-starter --module=Foo::Bar,Foo::Bat \
        --author="Andy Lester &lt;andy@petdance.com&gt;" \
        --author="Sawyer X &lt;sawyerx@cpan.org&gt;"</code></pre><h2>DESCRIPTION</h2>
<p>&quot;module-starter&quot; is a command-line interface to Module::Starter, which it uses to perform all the work of creating distributions. An alternate backend for &quot;module-starter&quot; can be specified with the &quot;--class&quot; option. Plugins to the standard Module::Starter module can be specified with one or more &quot;--plugin&quot; options.</p>
<p>If no directory name is supplied, the distribution name will be used for the directory. If no distribution name is supplied, the first listed module name will be used as the distribution name.</p>
<p>Multiple --builder options may be supplied to produce the files for multiple builders.</p> <h2>CONFIGURATION</h2>
<p>module-starter will look for a configuration file before reading its command line parameters. The default location is &quot;$HOME/.module-starter/config&quot; but if the MODULE_STARTER_DIR environment variable is set, module-starter will look for &quot;config&quot; in that directory.</p>
<p>The configuration file is just a list of names and values, separated by colons. Values that take lists are just space separated. Note that the &quot;--ignores&quot; command line parameter corresponds to the &quot;ignores_type&quot; configuration file entry. A sample configuration file might read:</p>

<pre> author: Ricardo SIGNES &lt;rjbs@cpan.org&gt;
 ignores_type: git
 plugins: Module::Starter::Simple Module::Starter::Plugin::XYZ
 xyz_option: red green blue
</pre>
<p>This format may become more elaborate in the future, but a file of this type should remain valid.</p>
