---
title: "Debian::Control::Stanza(3)"
name: "debian-control-stanza"
section: "3"
letter: "d"
url: "/docs/linux/man/3-debian-control-stanza/"
description: "Debian::Control::Stanza – single stanza of Debian source package control file"
---

<p>Debian::Control::Stanza – single stanza of Debian source package control file</p> <h2>SYNOPSIS</h2>
<pre><code>    package Binary;
    use base 'Debian::Control::Stanza';
    use constant fields =&gt; qw( Package Depends Conflicts );
    1;</code></pre><h2>DESCRIPTION</h2>
<p>Debian::Control::Stanza is the base class for Debian::Control::Stanza::Source and Debian::Control::Stanza::Binary classes.</p> <h2>FIELDS</h2>
<p>Stanza fields are to be defined in the class method <i>fields</i>. Typically this can be done like:</p>

<pre>    use constant fields =&gt; qw( Foo Bar Baz );
</pre>
<p>Fields that are to contain dependency lists (as per &quot;is_dependency_list&quot; method below) are automatically converted to instances of the Debian::Dependencies class.</p> <h3>User-defined fields</h3>
<p>User-defined fields are supported. These start with &quot;X&quot;, optionally followed by &quot;S&quot;, &quot;B&quot; or &quot;C&quot;, then &quot;_&quot;, capital letter and other letters and digits.</p>
<p>Examples: &quot;X_Moon_Phase&quot;, &quot;XS_Hemisphere&quot;.</p>
<p>See &lt;https://www.debian.org/doc/debian-policy/#user-defined-fields&gt;.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new</dt> 
 
<dt>new( { field =&gt; value, ... } )</dt> 
<dd>Creates a new Debian::Control::Stanza object and optionally initializes it with the supplied data. The object is hashref based and tied to Tie::IxHash. <p>You may use dashes for initial field names, but these will be converted to underscores:</p>  <pre>    my $s = Debian::Control::Stanza::Source( {Build-Depends =&gt; &quot;perl&quot;} );
    print $s-&gt;Build_Depends;
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>is_dependency_list($field)</dt> 
<dd>Returns true if <i>$field</i><i></i> contains a list of dependencies. By default returns true for the following fields:</dd>
</dl> <dl> 
<dt>Build_Depends</dt> 
 
<dt>Build_Depends_Indep</dt> 
 
<dt>Build_Depends_Arch</dt> 
 
<dt>Build_Conflicts</dt> 
 
<dt>Build_Conflicts_Indep</dt> 
 
<dt>Build_Conflicts_Arch</dt> 
 
<dt>Depends</dt> 
 
<dt>Conflicts</dt> 
 
<dt>Enhances</dt> 
 
<dt>Replaces</dt> 
 
<dt>Breaks</dt> 
 
<dt>Pre_Depends</dt> 
 
<dt>Recommends</dt> 
 
<dt>Suggests</dt> 

</dl> 
<dl> 
<dt>is_comma_separated($field)</dt> 
<dd>Returns true if the given field is to contain a comma-separated list of values. This is used in stringification, when considering where to wrap long lines. <p>By default the following fields are flagged to contain such lists:</p> </dd>
</dl> <dl> 
<dt>All fields that contain dependencies (see above)</dt> 
 
<dt>Uploaders</dt> 
 
<dt>Provides</dt> 

</dl> 
<dl> 
<dt>looks_like_an_x_field($field)</dt> 
<dd>Returns true if <b>$field</b><b></b> is considered appropriate to name a user-defined field.</dd> 
<dt>get($field)</dt> 
<dd>Overrides the default get method from Class::Accessor with Tie::IxHash's FETCH.</dd> 
<dt>set( $field, $value )</dt> 
<dd>Overrides the default set method from Class::Accessor with Tie::IxHash's STORE. In the process, converts <i>$value</i><i></i> to an instance of the Debian::Dependencies class if <i></i><i>$field</i><i></i> is to contain dependency list (as determined by the &quot;is_dependency_list&quot; method).</dd> 
<dt>as_string([$width])</dt> 
<dd>Returns a string representation of the object. Ready to be printed into a real <i>debian/control</i> file. Used as a stringification operator. <p>Fields that are comma-separated use one line per item, except if they are like &quot;${some:Field}&quot;, in which case they are wrapped at <i>$width</i><i></i>th column. <i></i><i>$width</i><i></i> defaults to 80.</p> </dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (C) 2009, 2017 Damyan Ivanov dmn@debian.org</p>
<p>Copyright (C) 2020 gregor herrmann gregoa@debian.org</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
