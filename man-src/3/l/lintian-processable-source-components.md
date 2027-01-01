---
title: "Lintian::Processable::Source::Components(3)"
name: "lintian-processable-source-components"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-processable-source-components/"
description: "Lintian::Processable::Source::Components – interface to orig tar components"
---

<p>Lintian::Processable::Source::Components – interface to orig tar components</p> <h2>SYNOPSIS</h2>
<pre><code>   use Moo;
   with 'Lintian::Processable::Source::Components';</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Processable::Source::Components provides an interface to data for upstream source components. Most sources only use one tarball.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>components</dt> 
<dd>Returns a reference to a hash containing information about source components listed in the .dsc file. The key is the filename, and the value is the name of the component.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Adam D. Barratt &lt;adsb@debian.org&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1), Lintian::Processable</p>
