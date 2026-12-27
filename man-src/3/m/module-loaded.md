---
title: "Module::Loaded(3)"
name: "module-loaded"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-loaded/"
description: "Module::Loaded – mark modules as loaded or unloaded"
---

<p>Module::Loaded – mark modules as loaded or unloaded</p> <h2>SYNOPSIS</h2>
<pre><code>    use Module::Loaded;
    $bool = mark_as_loaded('Foo');   # Foo.pm is now marked as loaded
    $loc  = is_loaded('Foo');        # location of Foo.pm set to the
                                     # loaders location
    eval "require 'Foo'";            # is now a no-op
    $bool = mark_as_unloaded('Foo'); # Foo.pm no longer marked as loaded
    eval "require 'Foo'";            # Will try to find Foo.pm in @INC</code></pre><h2>DESCRIPTION</h2>
<p>When testing applications, often you find yourself needing to provide functionality in your test environment that would usually be provided by external modules. Rather than munging the %INC by hand to mark these external modules as loaded, so they are not attempted to be loaded by perl, this module offers you a very simple way to mark modules as loaded and/or unloaded.</p> <h2>FUNCTIONS</h2> <h3>$bool = mark_as_loaded( PACKAGE );</h3>
<p>Marks the package as loaded to perl. &quot;PACKAGE&quot; can be a bareword or string.</p>
<p>If the module is already loaded, &quot;mark_as_loaded&quot; will carp about this and tell you from where the &quot;PACKAGE&quot; has been loaded already.</p> <h3>$bool = mark_as_unloaded( PACKAGE );</h3>
<p>Marks the package as unloaded to perl, which is the exact opposite of &quot;mark_as_loaded&quot;. &quot;PACKAGE&quot; can be a bareword or string.</p>
<p>If the module is already unloaded, &quot;mark_as_unloaded&quot; will carp about this and tell you the &quot;PACKAGE&quot; has been unloaded already.</p> <h3>$loc = is_loaded( PACKAGE );</h3>
<p>&quot;is_loaded&quot; tells you if &quot;PACKAGE&quot; has been marked as loaded yet. &quot;PACKAGE&quot; can be a bareword or string.</p>
<p>It returns falls if &quot;PACKAGE&quot; has not been loaded yet and the location from where it is said to be loaded on success.</p> <h2>BUG REPORTS</h2>
<p>Please report bugs or other issues to &lt;bug-module-loaded@rt.cpan.org&lt;gt&gt;.</p> <h2>AUTHOR</h2>
<p>This module by Jos Boumans &lt;kane@cpan.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>This library is free software; you may redistribute and/or modify it under the same terms as Perl itself.</p>
