---
title: "Module::Install::Admin(3)"
name: "module-install-admin"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-admin/"
description: "Module::Install::Admin – Author-side manager for Module::Install"
---

<p>Module::Install::Admin – Author-side manager for Module::Install</p> <h2>SYNOPSIS</h2>
<p>In a Module::Install extension module:</p><pre><code>    sub extension_method {
        my $self = shift;
        $self-&gt;admin-&gt;some_method(@args);
    }</code></pre><p>As an one-liner:</p><pre><code>    % perl "-MModule::Install::Admin" -e'&amp;some_method(@args);'</code></pre><p>The two snippets above are really shorthands for</p><pre><code>    $some_obj-&gt;some_method(@args)</code></pre><p>where $some_obj is the singleton object of a class under the "Module::Install::Admin::*" namespace that provides the method "some_method". See "METHODS" for a list of built-in methods.</p><h2>DESCRIPTION</h2>
<p>This module implements the internal mechanism for initializing, including and managing extensions, and should only be of interest to extension developers; it is <i>never</i> included under a distribution's <i>inc/</i> directory, nor are any of the <b>Module::Install::Admin::*</b> extensions.</p>
<p>For normal usage of <b>Module::Install</b>, please see Module::Install and &quot;COOKBOOK / EXAMPLES&quot; in Module::Install instead.</p> <h3>Bootstrapping</h3>
<p>When someone runs a <i>Makefile.PL</i> that has &quot;use inc::Module::Install&quot;, and there is no <i>inc/</i> in the current directory, <b>Module::Install</b> will load this module bootstrap itself, through the steps below:</p>
<ul> <li>First, <i>Module/Install.pm</i> is POD-stripped and copied from @INC to <i>inc/</i>. This should only happen on the author's side, never on the end-user side.</li> <li>Reload <i>inc/Module/Install.pm</i> if the current file is somewhere else. This ensures that the included version of <i>inc/Module/Install.pm</i> is always preferred over the installed version.</li> <li>Look at <i>inc/Module/Install/*.pm</i> and load all of them.</li> <li>Set up a &quot;main::AUTOLOAD&quot; function to delegate missing function calls to &quot;Module::Install::Admin::load&quot; -- again, this should only happen at the author's side.</li> <li>Provide a &quot;Module::Install::purge_self&quot; function for removing included files under <i>inc/</i>.</li>
</ul>  <h2>SEE ALSO</h2>
<p>Module::Install</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003, 2004 by Audrey Tang &lt;autrijus@autrijus.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
