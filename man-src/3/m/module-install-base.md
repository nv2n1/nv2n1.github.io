---
title: "Module::Install::Base(3)"
name: "module-install-base"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-base/"
description: "Module::Install::Base – Base class for Module::Install extensions"
---

<p>Module::Install::Base – Base class for Module::Install extensions</p> <h2>SYNOPSIS</h2>
<p>In a Module::Install extension:</p><pre><code>    use Module::Install::Base ();
    @ISA = qw(Module::Install::Base);</code></pre><h2>DESCRIPTION</h2>
<p>This module provide essential methods for all <b>Module::Install</b> extensions, in particular the common constructor &quot;new&quot; and method dispatcher &quot;AUTOLOAD&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt>new(%args)</dt> 
<dd>Constructor -- need to preserve at least _top</dd> 
<dt>AUTOLOAD</dt> 
<dd>The main dispatcher - copy extensions if missing</dd> 
<dt><b>_top()</b></dt> 
<dd>Returns the top-level <b>Module::Install</b> object.</dd> 
<dt><b>admin()</b></dt> 
<dd>Returns the &quot;_top&quot; object's associated <b>Module::Install::Admin</b> object on the first run (i.e. when there was no <i>inc/</i> when the program started); on subsequent (user-side) runs, returns a fake admin object with an empty &quot;AUTOLOAD&quot; method that does nothing at all.</dd> 
<dt><b>is_admin()</b></dt> 
<dd>Tells whether this is the first run of the installer (on author's side). That is when there was no <i>inc/</i> at program start. True if that's the case. False, otherwise.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Module::Install</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003, 2004 by Audrey Tang &lt;autrijus@autrijus.org&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
