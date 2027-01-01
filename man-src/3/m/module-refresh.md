---
title: "Module::Refresh(3)"
name: "module-refresh"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-refresh/"
description: "Module::Refresh – Refresh %INC files when updated on disk"
---

<p>Module::Refresh – Refresh %INC files when updated on disk</p> <h2>SYNOPSIS</h2>
<pre><code>    # During each request, call this once to refresh changed modules:
    Module::Refresh-&gt;refresh;
    # Each night at midnight, you automatically download the latest
    # Acme::Current from CPAN.  Use this snippet to make your running
    # program pick it up off disk:
    $refresher-&gt;refresh_module('Acme/Current.pm');</code></pre><h2>DESCRIPTION</h2>
<p>This module is a generalization of the functionality provided by Apache::StatINC and Apache::Reload. It's designed to make it easy to do simple iterative development when working in a persistent environment.</p>
<p>It does not require mod_perl.</p> <h3>new</h3>
<p>Initialize the module refresher.</p> <h3>refresh</h3>
<p>Refresh all modules that have mtimes on disk newer than the newest ones we've got. Calls &quot;new&quot; to initialize the cache if it had not yet been called.</p>
<p>Specifically, it will renew any module that was loaded before the previous call to &quot;refresh&quot; (or &quot;new&quot;) and has changed on disk since then. If a module was both loaded for the first time <b>and</b> changed on disk between the previous call and this one, it will <b>not</b> be reloaded by this call (or any future one); you will need to update the modification time again (by using the Unix &quot;touch&quot; command or making a change to it) in order for it to be reloaded.</p> <h3>refresh_module_if_modified $module</h3>
<p>If $module has been modified on disk, refresh it. Otherwise, do nothing</p> <h3>refresh_module $module</h3>
<p>Refresh a module. It doesn't matter if it's already up to date. Just do it.</p>
<p>Note that it only accepts module names like &quot;Foo/Bar.pm&quot;, not &quot;Foo::Bar&quot;.</p> <h3>unload_module $module</h3>
<p>Remove a module from %INC, and remove all subroutines defined in it.</p> <h3>mtime $file</h3>
<p>Get the last modified time of $file in seconds since the epoch;</p> <h3>update_cache $file</h3>
<p>Updates the cached &quot;last modified&quot; time for $file.</p> <h3>unload_subs $file</h3>
<p>Wipe out subs defined in $file.</p> <h2>BUGS</h2>
<p>When we walk the symbol table to whack reloaded subroutines, we don't have a good way to invalidate the symbol table properly, so we mess up on things like global variables that were previously set.</p> <h2>SEE ALSO</h2>
<p>Apache::StatINC, Module::Reload</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004,2011 by Jesse Vincent &lt;jesse@bestpractical.com&gt;, Audrey Tang &lt;audreyt@audreyt.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
