---
title: "scan-perl-prereqs-nqlite(1)"
name: "scan-perl-prereqs-nqlite"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scan-perl-prereqs-nqlite/"
description: "scan-perl-prereqs-nqlite"
---

<p>scan-perl-prereqs-nqlite</p> <h2>SYNOPSIS</h2>
<pre><code>  scan-perl-prereqs-nqlite [DIRS|FILES]</code></pre><h2>DESCRIPTION</h2>
<p>&quot;scan-perl-prereqs-nqlite&quot; traverses several files and subdirectories in the current directory with File::Find to collect all &quot;.pl&quot;, &quot;.PL&quot;, &quot;.pm&quot;, &quot;.t&quot;, &quot;.psgi&quot; files (as well as all the files in &quot;scripts?&quot; and &quot;bin&quot; directories), and prints a single combined list of prerequisites, which should be suitable for piping to &quot;cpanm&quot; or similar tools.</p>
<p>You can also pass files and/or directories to limit files to scan. In this case, however, &quot;scan-perl-prereqs-nqlite&quot; may fail to exclude modules that should belong to the same distribution.</p> <h2>OPTIONS</h2>
<dl> 
<dt>version</dt> 
<dd>Show the version.</dd> 
<dt>help</dt> 
<dd>Show this help.</dd> 
<dt>json</dt> 
<dd>Print prerequisites as a JSON if JSON::PP is installed.</dd> 
<dt>cpanfile, save_cpanfile</dt> 
<dd>Print prerequisites as &quot;cpanfile&quot; if Module::CPANfile is installed. If &quot;safe-cpanfile&quot; is set, create or update &quot;cpanfile&quot;.</dd> 
<dt>suggests</dt> 
<dd>Print suggestions (&quot;use&quot;d modules in &quot;eval&quot;) as well.</dd> 
<dt>develop</dt> 
<dd>Print requirements/suggestions for developers (&quot;use&quot;d modules in &quot;xt&quot; and &quot;author&quot; directories) as well.</dd> 
<dt>perl_minimum_version</dt> 
<dd>May modify required perl version if new language features are used without declaring the required perl version explicitly.</dd> 
<dt>exclude_core</dt> 
<dd>Ignore prerequisites that are bundled with Perl (of 5.008001 by default). This requires Module::CoreList version 2.99 or above.</dd> 
<dt>perl_version</dt> 
<dd>Ignore prerequisites that are bundled with Perl of a specific version. This implies &quot;exclude-core&quot; as well.</dd> 
<dt>allow_test_pms</dt> 
<dd>Print requirements/suggestions in .pm files that are placed under t/ directory but are not directly used from .t files, too. If Test::Class family is used under t/, this option is implicitly set.</dd> 
<dt>base_dir</dt> 
<dd>Set the base directory from where &quot;scan-perl-prereqs-nqlite&quot; starts traversing files and directories.</dd> 
<dt>ignore</dt> 
<dd>Set a list of paths &quot;scan-perl-prereqs-nqlite&quot; should ignore. This is useful when your distribution has a set of OS-specific modules, for example.</dd> 
<dt>ignore_re</dt> 
<dd>You can also specify a regexp instead of a list of paths. If this is set, &quot;ignore&quot; options are ignored.</dd> 
<dt>optional</dt> 
<dd>Set a list of paths &quot;scan-perl-prereqs-nqlite&quot; should ignore. This is useful when your distribution has a set of OS-specific modules, for example.</dd> 
<dt>optional_re</dt> 
<dd>You can also specify a regexp instead of a list of paths. If this is set, &quot;optional&quot; options are ignored.</dd> 
<dt>private</dt> 
<dd>Set a list of modules &quot;scan-perl-prereqs-nqlite&quot; should consider private, that is, that are not uploaded to the CPAN. Contrary to the &quot;ignore&quot; option, which makes the scanner skip scanning the file, this option lets the scanner scan files, and excludes matched prerequisites afterwards.</dd> 
<dt>private_re</dt> 
<dd>You can also specify a regexp instead of a list of modules. If this is set, &quot;private&quot; options are ignored.</dd> 
<dt>scan_also</dt> 
<dd>Set a list of extra paths &quot;scan-perl-prereqs-nqlite&quot; should also scan. This is useful when your application/distribution uses an untraditional file layout.</dd> 
<dt>feature</dt> 
<dd> <pre>  scan-perl-prereqs-nqlite \
    --feature name:description:lib/My/Plugin/For/SpecificOS \
    --feature name:description:web/lib,web/bin
    </pre> <p>Specify a feature name, a description, and matching paths.</p> </dd> 
<dt>use_index</dt> 
<dd>You can specify an index name of CPAN::Common::Index module (such as &quot;Mirror&quot; or &quot;MetaDB&quot;) not to list all the modules of a required distribution.</dd> 
<dt>blib</dt> 
<dd>If this is set, &quot;scan-perl-prereqs-nqlite&quot; will traverse subdirectories under &quot;blib&quot; to collect runtime requirements. It may return better results if some of the files are located in some uncommon places and/or some of them are listed in &quot;no_index&quot;. However, files in &quot;blib&quot; may be older than the ones under &quot;lib&quot; etc, and you need to update them by running a make or a &quot;Build&quot; script before you run &quot;scan-perl-prereqs-nqlite&quot;.</dd> 
<dt>parser</dt> 
<dd>Set a list of parsers (or parser tags) &quot;scan-perl-prereqs-nqlite&quot; uses. If this option is not set, the scanner uses &quot;:installed&quot; parsers by default.</dd> 
<dt>inc</dt> 
<dd>Add a list of additional @INC path &quot;scan-perl-prereqs-nqlite&quot; looks for private parsers.</dd> 
<dt>verbose</dt> 
<dd>Print verbose messages.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kenichi Ishigaki, &lt;ishigaki@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Kenichi Ishigaki.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
