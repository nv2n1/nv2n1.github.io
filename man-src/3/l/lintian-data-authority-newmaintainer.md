---
title: "Lintian::Data::Authority::NewMaintainer(3)"
name: "lintian-data-authority-newmaintainer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-data-authority-newmaintainer/"
description: "Lintian::Data::Authority::NewMaintainer – Lintian interface for manual references"
---

<p>Lintian::Data::Authority::NewMaintainer – Lintian interface for manual references</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::Data::Authority::NewMaintainer;</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Data::Authority::NewMaintainer provides a way to load data files for manual references.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt>title</dt> 
 
<dt>shorthand</dt> 
 
<dt>location</dt> 
 
<dt>by_section_key</dt> 
 
<dt>markdown_citation</dt> 
 
<dt>recognizes (KEY)</dt> 
<dd>Returns true if KEY is known, and false otherwise.</dd> 
<dt>value (KEY)</dt> 
<dd>Returns the value attached to KEY if it was listed in the data file represented by this Lintian::Data instance and the undefined value otherwise.</dd> 
<dt>load</dt> 
 
<dt>refresh</dt> 

</dl> <h2>AUTHOR</h2>
<p>Originally written by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
