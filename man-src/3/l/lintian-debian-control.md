---
title: "Lintian::Debian::Control(3)"
name: "lintian-debian-control"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lintian-debian-control/"
description: "Lintian::Debian::Control – Lintian interface to d/control fields"
---

<p>Lintian::Debian::Control – Lintian interface to d/control fields</p> <h2>SYNOPSIS</h2>
<pre><code>    use Lintian::Debian::Control;</code></pre><h2>DESCRIPTION</h2>
<p>Lintian::Debian::Control provides access to fields in d/control.</p> <h2>INSTANCE METHODS</h2>
<dl> 
<dt>item</dt>
<dt>source_fields</dt>
<dt>installable_fields_by_name</dt> 
 
<dt>load</dt> 
 
<dt>installables</dt> 
<dd>Returns a list of the binary and udeb packages listed in the <i>debian/control</i>.</dd> 
<dt>installable_package_type (NAME)</dt> 
<dd>Returns package type based on value of the Package-Type (or if absent, X-Package-Type) field. If the field is omitted, the default value &quot;deb&quot; is used. <p>If NAME is not an installable listed in the source packages <i>debian/control</i> file, this method return &quot;undef&quot;.</p> </dd> 
<dt>installable_fields (PACKAGE)</dt> 
<dd>Returns the Deb822::Section object for the installable. Returns an empty object if the installable does not exist.</dd>
</dl> <h2>AUTHOR</h2>
<p>Originally written by Russ Allbery &lt;rra@debian.org&gt; for Lintian. Amended by Felix Lechner &lt;felix.lechner@lease-up.com&gt; for Lintian.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lintian/">lintian</a></b>(1)</p>
