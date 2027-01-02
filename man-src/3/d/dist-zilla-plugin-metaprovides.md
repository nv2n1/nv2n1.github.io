---
title: "Dist::Zilla::Plugin::MetaProvides(3)"
name: "dist-zilla-plugin-metaprovides"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dist-zilla-plugin-metaprovides/"
description: "Dist::Zilla::Plugin::MetaProvides – Generating and Populating 'provides' in your META.yml"
---

<p>Dist::Zilla::Plugin::MetaProvides – Generating and Populating 'provides' in your META.yml</p> <h2>VERSION</h2>
<p>version 2.002004</p> <h2>SYNOPSIS</h2>
<p>This module is not intended to be used directly, but instead, one of the following sub-modules should be used in your projects dist.ini</p><p>The most common usage should find</p><pre><code>    [MetaProvides::Package]</code></pre><p>Sufficient for indexing traditional Perl5 modules.</p><p>Advanced Usage:</p><pre><code>    ; Traditional Perl5 Modules
    [MetaProvides::Package]
    inherit_version = 1  ; Default
    inherit_missing = 1  ; Default
    meta_noindex    = 1  ; Default
    ; If using MooseX::Declare style "class" keywords.
    ; Default configuration shown
    [MetaProvides::Class]
    inherit_version = 1    ; Default
    inherit_missing = 1    ; Default
    meta_noindex    = 1    ; Default
    ; Hand Constructed Provides in an external file
    [MetaProvides::FromFile]
    inherit_version = 1     ; Default
    inherit_missing = 1     ; Default
    file = some_file.ini    ; mandatory flag
    reader_name = Config::INI::Reader ;optional flag</code></pre><p>And then in some_file.ini</p><pre><code>    [Imaginary::Package]
    file = lib/Imaginary/Package.pm ;mandatory flag
    version = 3.1415                ;optional flag, subject to rules in dist.ini</code></pre><h2>DESCRIPTION</h2>
<p>This Distribution Contains a small bundle of plugins for various ways of populating the &quot;META.yml&quot; that is built with your distribution.</p>
<p>The initial reason for this is due to stuff that uses MooseX::Declare style class definitions not being parseable by many tools upstream, so this is here to cover this problem by defining it in the metadata.</p> <h2>COMPONENT SUMMARY</h2> <h3>&quot;::Class&quot;</h3>
<p>Scans Dist::Zilla's &quot;.pm&quot; files and tries to identify classes using Class::Discover.</p>
<p>Dist::Zilla::Plugin::MetaProvides::Class</p> <h3>&quot;::Package&quot;</h3>
<p>Scans Dist::Zilla's &quot;.pm&quot; files and tries to identify more traditional packages using a combination of Module::Extract::VERSION and Module::Extract::Namespaces.</p>
<p>Dist::Zilla::Plugin::MetaProvides::Package</p> <h3>&quot;::FromFile&quot;</h3>
<p>In the event both of the above don't work for your needs, pull in hand-crafted metadata from a specified file.</p>
<p>Dist::Zilla::Plugin::MetaProvides::FromFile</p> <h2>OPTION SUMMARY</h2> <h3>&quot;inherit_version&quot;</h3>
<p>At the time this plugin runs to collect metadata from files, the mungers won't have run yet to inject custom versions into files in the various locations.</p>
<p>If you want the versions reported in the &quot;provides&quot; list to be consistent with the ones actually in the files, you will need to use this option in its enabled state.</p>
<p>IE: Generally, if you are using version munging, you <b>WILL</b> want this flag set to 1.</p>
<p><i></i><i>&quot;values&quot;</i><i></i></p>
<ul> <li>'0' <p>Do not inherit version from &quot;Dist::Zilla&quot;</p> </li> <li>'1' <b>[default]</b> <p>Inherit version from Dist::Zilla</p> </li>
</ul>
<p>&quot;inherit_version&quot; in Dist::Zilla::Role::MetaProvider::Provider</p> <h3>&quot;inherit_missing&quot;</h3>
<p>If for whatever reason you want to actually use the versions found in the modules where present, and fall back to the value from Dist::Zilla.</p>
<p>&quot;inherit_version&quot; will need to be turned off (0) for this to be effective.</p>
<p><i>values</i></p>
<ul> <li>'0' <p>Do not inherit version from &quot;Dist::Zilla&quot; when one is missing.</p> </li> <li>'1' <b>[default]</b> <p>Inherit version from Dist::Zilla when one is missing.</p> </li>
</ul>
<p>&quot;inhert_missing&quot; in Dist::Zilla::Role::MetaProvider::Provider</p> <h3>&quot;meta_noindex&quot;</h3>
<p>This dictates how to behave when a discovered class is also present in the &quot;no_index&quot; META field.</p>
<p><i>values</i></p>
<ul> <li>'0' <b>[default]</b> <p>&quot;no_index&quot; META field will be ignored</p> </li> <li>'1' <p>&quot;no_index&quot; META field will be recognised and things found in it will cause respective packages to not be provided in the metadata.</p> </li>
</ul>
<p>&quot;meta_noindex&quot; in Dist::Zilla::Role::MetaProvider::Provider</p> <h3>&quot;file&quot;</h3>
<p>( Dist::Zilla::Plugin::MetaProvides::FromFile )</p>
<p>This is a mandatory parameter that points to the file that contains manually ( or otherwise ) crafted metadata to be integrated into your final META.yml</p>
<p>File Must exist.</p> <h3>&quot;reader_name&quot;</h3>
<p>( Dist::Zilla::Plugin::MetaProvides::FromFile )</p>
<p>This parameter is by default Config::INI::Reader, but it can be in fact anything that meets the following criteria.</p>
<ul> <li>Can be initialized an instance of</li> <li>has a read_file method on the instance</li> <li>read_file can take the parameter 'file'</li> <li>read_file can return a hashref matching the following structure  <pre>    { 'Package::Name' =&gt; {
        'file' =&gt; '/path/to/file',
        'version' =&gt; 0.1,
    }}
    </pre> </li>
</ul> <h2>AUTHOR</h2>
<p>Kent Fredric &lt;kentnl@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Kent Fredric &lt;kentfredric@gmail.com&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
