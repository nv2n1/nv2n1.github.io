---
title: "Code::TidyAll::Plugin(3)"
name: "code-tidyall-plugin"
section: "3"
letter: "c"
url: "/docs/linux/man/3-code-tidyall-plugin/"
description: "Code::TidyAll::Plugin – Create plugins for tidying or validating code"
---

<p>Code::TidyAll::Plugin – Create plugins for tidying or validating code</p> <h2>VERSION</h2>
<p>version 0.85</p> <h2>SYNOPSIS</h2>
<pre><code>    package Code::TidyAll::Plugin::SomeTidier;
    use Moo;
    extends 'Code::TidyAll::Plugin';
    sub transform_source {
        my ( $self, $source ) = @_;
        ...
        return $source;
    }
    package Code::TidyAll::Plugin::SomeValidator;
    use Moo;
    extends 'Code::TidyAll::Plugin';
    sub validate_file {
        my ( $self, $file ) = @_;
        die 'not valid' if ...;
    }</code></pre><h2>DESCRIPTION</h2>
<p>To use a tidier or validator with &quot;tidyall&quot; it must have a corresponding plugin class that inherits from this class. This document describes how to implement a new plugin.</p>
<p>The easiest way to start is to look at existing plugins, such as Code::TidyAll::Plugin::PerlTidy and Code::TidyAll::Plugin::PerlCritic.</p> <h2>NAMING</h2>
<p>If you are going to publicly release your plugin, call it &quot;Code::TidyAll::Plugin::<i>something</i>&quot; so that users can find it easily and refer to it by its short name in configuration.</p>
<p>If it's an internal plugin, you can call it whatever you like and refer to it with a plus sign prefix in the config file, e.g.</p>

<pre>    [+My::Tidier::Class]
    select = **/*.{pl,pm,t}
</pre> <h2>CONSTRUCTOR AND ATTRIBUTES</h2>
<p>Your plugin constructor will be called with the configuration key/value pairs as parameters. e.g. given</p>

<pre>    [PerlCritic]
    select = lib/**/*.pm
    ignore = lib/UtterHack.pm
    argv = -severity 3
</pre>
<p>then Code::TidyAll::Plugin::PerlCritic would be constructed with parameters</p>

<pre>    Code::TidyAll::Plugin::PerlCritic-&gt;new(
        select =&gt; 'lib/**/*.pm',
        ignore =&gt; 'lib/UtterHack.pm',
        argv   =&gt; '-severity 3',
    );
</pre>
<p>The following attributes are part of this base class. Your subclass can declare others, of course.</p> <h3>argv</h3>
<p>A standard attribute for passing command line arguments.</p> <h3>diff_on_tidy_error</h3>
<p>This only applies to plugins which transform source. If this is true, then when the plugin is run in check mode it will include a diff in the return value from &quot;process_source_or_file&quot; when the source is not tidy.</p> <h3>is_validator</h3>
<p>An attribute that indicates if this is a validator or not; By default this returns true if either &quot;validate_source&quot; or &quot;validate_file&quot; methods have been implemented.</p> <h3>name</h3>
<p>Name of the plugin to be used in error messages etc.</p> <h3>tidyall</h3>
<p>A weak reference back to the Code::TidyAll object.</p> <h3>weight</h3>
<p>A number indicating the relative weight of the plugin, used to calculate the order the plugins will execute in. The lower the number the sooner the plugin will be executed.</p>
<p>By default the weight will be 50 for non validators (anything where &quot;is_validator&quot; returns false) and 60 for validators (anything where &quot;is_validator&quot; returns true.)</p>
<p>The order of plugin execution is determined first by the value of the &quot;weight&quot; attribute, and then (if multiple plugins have the same weight&gt;) by sorting by the name of module.</p> <h2>METHODS</h2>
<p>Your plugin may define one or more of these methods. They are all no-ops by default.</p> <h3>$plugin-&gt;preprocess_source($source)</h3>
<p>Receives source code as a string; returns the processed string, or dies with error. This runs on all plugins <i>before</i> any of the other methods.</p> <h3>$plugin-&gt;transform_source($source)</h3>
<p>Receives source code as a string; returns the transformed string, or dies with error. This is repeated multiple times if --iterations was passed or specified in the configuration file.</p> <h3>$plugin-&gt;transform_file($file)</h3>
<p>Receives filename; transforms the file in place, or dies with error. Note that the file will be a temporary copy of the user's file with the same basename; your changes will only propagate back if there was no error reported from any plugin. This is repeated multiple times if --iterations was passed or specified in the configuration file.</p> <h3>$plugin-&gt;validate_source($source)</h3>
<p>Receives source code as a string; dies with error if invalid. Return value will be ignored.</p> <h3>$plugin-&gt;validate_file($file)</h3>
<p>Receives filename; validates file and dies with error if invalid. Should not modify file! Return value will be ignored.</p> <h3>$plugin-&gt;postprocess_source($source)</h3>
<p>Receives source code as a string; returns the processed string, or dies with error. This runs on all plugins <i>after</i> any of the other methods.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/perl-code-tidyall/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Code-TidyAll can be found at &lt;https://github.com/houseabsolute/perl-code-tidyall&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Jonathan Swartz &lt;swartz@pobox.com&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 - 2025 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
