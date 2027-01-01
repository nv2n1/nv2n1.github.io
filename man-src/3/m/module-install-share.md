---
title: "Module::Install::Share(3)"
name: "module-install-share"
section: "3"
letter: "m"
url: "/docs/linux/man/3-module-install-share/"
description: "Module::Install::Share – Install non-code files for use during run-time"
---

<p>Module::Install::Share – Install non-code files for use during run-time</p> <h2>SYNOPSIS</h2>
<pre><code>    # Put everything inside ./share/ into the distribution 'auto' path
    install_share 'share';
    # Same thing as above using the default directory name
    install_share;</code></pre><h2>DESCRIPTION</h2>
<p>As well as Perl modules and Perl binary applications, some distributions need to install read-only data files to a location on the file system for use at run-time.</p>
<p>XML Schemas, YAML data files, and SQLite databases are examples of the sort of things distributions might typically need to have available after installation.</p>
<p>&quot;Module::Install::Share&quot; is a Module::Install extension that provides commands to allow these files to be installed to the applicable location on disk.</p>
<p>To locate the files after installation so they can be used inside your module, see this extension's companion module File::ShareDir.</p> <h2>TO DO</h2>
<p>Currently &quot;install_share&quot; installs not only the files you want, but if called by the author will also copy <i>.svn</i> and other source-control directories, and other junk.</p>
<p>Enhance this to copy only files under <i>share</i> that are in the <i>MANIFEST</i>, or possibly those not in <i>MANIFEST.SKIP</i>.</p> <h2>AUTHORS</h2>
<p>Audrey Tang &lt;autrijus@autrijus.org&gt;</p>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Module::Install, File::ShareDir</p> <h2>COPYRIGHT</h2>
<p>Copyright 2006 Audrey Tang, Adam Kennedy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See &lt;http://www.perl.com/perl/misc/Artistic.html&gt;</p>
