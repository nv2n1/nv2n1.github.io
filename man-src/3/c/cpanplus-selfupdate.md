---
title: "CPANPLUS::Selfupdate(3)"
name: "cpanplus-selfupdate"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-selfupdate/"
description: "CPANPLUS::Selfupdate – self-updating for CPANPLUS"
---

<p>CPANPLUS::Selfupdate – self-updating for CPANPLUS</p> <h2>SYNOPSIS</h2>
<pre><code>    $su     = $cb-&gt;selfupdate_object;
    @feats  = $su-&gt;list_features;
    @feats  = $su-&gt;list_enabled_features;
    @mods   = map { $su-&gt;modules_for_feature( $_ ) } @feats;
    @mods   = $su-&gt;list_core_dependencies;
    @mods   = $su-&gt;list_core_modules;
    for ( @mods ) {
        print $_-&gt;name " should be version " . $_-&gt;version_required;
        print "Installed version is not uptodate!"
            unless $_-&gt;is_installed_version_sufficient;
    }
    $ok     = $su-&gt;selfupdate( update =&gt; 'all', latest =&gt; 0 );</code></pre><h2>METHODS</h2> <h3>$self = CPANPLUS::Selfupdate-&gt;new( $backend_object );</h3>
<p>Sets up a new selfupdate object. Called automatically when a new backend object is created.</p> <h3>@cat = $self-&gt;list_categories</h3>
<p>Returns a list of categories that the &quot;selfupdate&quot; method accepts.</p>
<p>See &quot;selfupdate&quot; for details.</p> <h3>%list = $self-&gt;list_modules_to_update( update =&gt; &quot;core|dependencies|enabled_features|features|all&quot;, [latest =&gt; BOOL] )</h3>
<p>List which modules &quot;selfupdate&quot; would upgrade. You can update either the core (CPANPLUS itself), the core dependencies, all features you have currently turned on, or all features available, or everything.</p>
<p>The &quot;latest&quot; option determines whether it should update to the latest version on CPAN, or if the minimal required version for CPANPLUS is good enough.</p>
<p>Returns a hash of feature names and lists of module objects to be upgraded based on the category you provided. For example:</p>

<pre>    %list = $self-&gt;list_modules_to_update( update =&gt; 'core' );
</pre>
<p>Would return:</p>

<pre>    ( core =&gt; [ $module_object_for_cpanplus ] );
</pre> <h3>$bool = $self-&gt;selfupdate( update =&gt; &quot;core|dependencies|enabled_features|features|all&quot;, [latest =&gt; BOOL, force =&gt; BOOL] )</h3>
<p>Selfupdate CPANPLUS. You can update either the core (CPANPLUS itself), the core dependencies, all features you have currently turned on, or all features available, or everything.</p>
<p>The &quot;latest&quot; option determines whether it should update to the latest version on CPAN, or if the minimal required version for CPANPLUS is good enough.</p>
<p>Returns true on success, false on error.</p> <h3>@features = $self-&gt;list_features</h3>
<p>Returns a list of features that are supported by CPANPLUS.</p> <h3>@features = $self-&gt;list_enabled_features</h3>
<p>Returns a list of features that are enabled in your current CPANPLUS installation.</p> <h3>@mods = $self-&gt;modules_for_feature( FEATURE [,AS_HASH] )</h3>
<p>Returns a list of &quot;CPANPLUS::Selfupdate::Module&quot; objects which represent the modules required to support this feature.</p>
<p>For a list of features, call the &quot;list_features&quot; method.</p>
<p>If the &quot;AS_HASH&quot; argument is provided, no module objects are returned, but a hashref where the keys are names of the modules, and values are their minimum versions.</p> <h3>@mods = $self-&gt;list_core_dependencies( [AS_HASH] )</h3>
<p>Returns a list of &quot;CPANPLUS::Selfupdate::Module&quot; objects which represent the modules that comprise the core dependencies of CPANPLUS.</p>
<p>If the &quot;AS_HASH&quot; argument is provided, no module objects are returned, but a hashref where the keys are names of the modules, and values are their minimum versions.</p> <h3>@mods = $self-&gt;list_core_modules( [AS_HASH] )</h3>
<p>Returns a list of &quot;CPANPLUS::Selfupdate::Module&quot; objects which represent the modules that comprise the core of CPANPLUS.</p>
<p>If the &quot;AS_HASH&quot; argument is provided, no module objects are returned, but a hashref where the keys are names of the modules, and values are their minimum versions.</p> <h2>CPANPLUS::Selfupdate::Module</h2>
<p>&quot;CPANPLUS::Selfupdate::Module&quot; extends &quot;CPANPLUS::Module&quot; objects by providing accessors to aid in selfupdating CPANPLUS.</p>
<p>These objects are returned by all methods of &quot;CPANPLUS::Selfupdate&quot; that return module objects.</p> <h3>$version = $mod-&gt;version_required</h3>
<p>Returns the version of this module required for CPANPLUS.</p> <h3>$bool = $mod-&gt;is_installed_version_sufficient</h3>
<p>Returns true if the installed version of this module is sufficient for CPANPLUS, or false if it is not.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-cpanplus@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>The CPAN++ interface (of which this module is a part of) is copyright (c) 2001 - 2007, Jos Boumans &lt;kane@cpan.org&gt;. All rights reserved.</p>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
