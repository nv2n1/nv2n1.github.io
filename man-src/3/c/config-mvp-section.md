---
title: "Config::MVP::Section(3)"
name: "config-mvp-section"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-mvp-section/"
description: "Config::MVP::Section – one section of an MVP configuration sequence"
---

<p>Config::MVP::Section – one section of an MVP configuration sequence</p> <h2>VERSION</h2>
<p>version 2.200013</p> <h2>DESCRIPTION</h2>
<p>For the most part, you can just consult Config::MVP to understand what this class is and how it's used.</p> <h2>PERL VERSION</h2>
<p>This module should work on any version of perl still receiving updates from the Perl 5 Porters. This means it should work on any version of perl released in the last two to three years. (That is, if the most recently released version is v5.40, then this module should work on both v5.40 and v5.38.)</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>This is the section's name. It's a string, and it must be provided.</p> <h3>package</h3>
<p>This is the (Perl) package with which the section is associated. It is optional. When the section is instantiated, it will ensure that this package is loaded.</p> <h3>multivalue_args</h3>
<p>This attribute is an arrayref of value names that should be considered multivalue properties in the section. When added to the section, they will always be wrapped in an arrayref, and they may be added to the section more than once.</p>
<p>If this attribute is not given during construction, it will default to the result of calling section's package's &quot;mvp_multivalue_args&quot; method. If the section has no associated package or if the package doesn't provide that method, it default to an empty arrayref.</p> <h3>aliases</h3>
<p>This attribute is a hashref of name remappings. For example, if it contains this hashref:</p>

<pre>  {
    file =&gt; 'files',
    path =&gt; 'files',
  }
</pre>
<p>Then attempting to set either the &quot;file&quot; or &quot;path&quot; setting for the section would actually set the &quot;files&quot; setting.</p>
<p>If this attribute is not given during construction, it will default to the result of calling section's package's &quot;mvp_aliases&quot; method. If the section has no associated package or if the package doesn't provide that method, it default to an empty hashref.</p> <h3>payload</h3>
<p>This is the storage into which properties are set. It is a hashref of names and values. You should probably not alter the contents of the payload, and should read its contents only.</p> <h3>is_finalized</h3>
<p>This attribute is true if the section has been marked finalized, which will prevent any new values from being added to it. It can be set with the &quot;finalize&quot; method.</p> <h3>sequence</h3>
<p>This attributes points to the sequence into which the section has been assembled. It may be unset if the section has been created but not yet placed in a sequence.</p> <h2>METHODS</h2> <h3>add_value</h3>
<pre>  $section-&gt;add_value( $name =&gt; $value );
</pre>
<p>This method sets the value for the named property to the given value. If the property is a multivalue property, the new value will be pushed onto the end of an arrayref that will store all values for that property.</p>
<p>Attempting to add a value for a non-multivalue property whose value was already added will result in an exception.</p> <h3>load_package</h3>
<pre>  $section-&gt;load_package($package, $section_name);
</pre>
<p>This method is used to ensure that the given $package is loaded, and is called whenever a section with a package is created. By default, it delegates to Class::Load. If the package can't be found, it calls the missing_package method. Errors in compilation are not suppressed.</p> <h3>missing_package</h3>
<pre>  $section-&gt;missing_package($package, $section_name);
</pre>
<p>This method is called when &quot;load_package&quot; encounters a package that is not installed. By default, it throws an exception.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
