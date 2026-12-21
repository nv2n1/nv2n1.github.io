---
title: "Mail::Field(3)"
name: "mail-field"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-field/"
description: "Mail::Field – base-class for manipulation of mail header fields"
---

<p>Mail::Field – base-class for manipulation of mail header fields</p> <h2>INHERITANCE</h2>
<pre> Mail::Field is extended by
   Mail::Field::AddrList
   Mail::Field::Date
   Mail::Field::Generic
</pre> <h2>SYNOPSIS</h2>
<pre><code> use Mail::Field;
    
 my $field = Mail::Field-&gt;new('Subject', 'some subject text');
 my $field = Mail::Field-&gt;new(Subject =&gt; 'some subject text');
 print $field-&gt;tag,": ",$field-&gt;stringify,"\n";
 my $field = Mail::Field-&gt;subject('some subject text');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Mail::Field&quot; creates and manipulates fields in MIME headers, collected within a Mail::Header object. Different field types have their own sub-class (extension), defining additional useful accessors to the field content.</p>
<p>People are invited to merge their implementation to special fields into MailTools, to maintain a consistent set of packages and documentation.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<p>Mail::Field (and it's sub-classes) define several methods which return new objects. These can all be categorized as constructor.</p>
<dl> 
<dt>Mail::Field-&gt;<b>combine</b>($fields)</dt> 
<dd>Take a LIST of &quot;Mail::Field&quot; objects (which should all be of the same sub-class) and create a new object in that same class.</dd> 
<dt>Mail::Field-&gt;<b>extract</b>( $tag, $head [, $index ] )</dt> 
<dd>Takes as arguments the tag name, a &quot;Mail::Head&quot; object and optionally an index. <p>If the index argument is given then &quot;extract&quot; will retrieve the given tag from the &quot;Mail::Head&quot; object and create a new &quot;Mail::Field&quot; based object. <i>undef</i> will be returned in the field does not exist.</p> <p>If the index argument is not given the result depends on the context in which &quot;extract&quot; is called. If called in a scalar context the result will be as if &quot;extract&quot; was called with an index value of zero. If called in an array context then all tags will be retrieved and a list of &quot;Mail::Field&quot; objects will be returned.</p> </dd> 
<dt>Mail::Field-&gt;<b>new</b>( $tag [, STRING | %options] )</dt> 
<dd>Create an object in the class which defines the field specified by the $tag argument.</dd>
</dl> <h3>&quot;Fake&quot; constructors</h3>
<dl> 
<dt>$obj-&gt;<b>create</b>(%options)</dt> 
<dd>This constructor is used internally with preprocessed field information. When called on an existing object, its original content will get replaced.</dd> 
<dt>$obj-&gt;<b>parse</b>()</dt> 
<dd>Parse a field line.</dd>
</dl> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>set</b>(%options)</dt> 
<dd>Change the settings (the content, but then smart) of this field.</dd> 
<dt>$obj-&gt;<b>stringify</b>()</dt> 
<dd>Returns the field as a string.</dd> 
<dt>$obj-&gt;<b>tag</b>()</dt> 
 
<dt>Mail::Field-&gt;<b>tag</b>()</dt> 
<dd>Return the tag (in the correct case) for this item. Well, actually any casing is OK, because the field tags are treated case-insensitive; however people have some preferences.</dd>
</dl> <h3>Smart accessors</h3>
<dl> 
<dt>$obj-&gt;<b>text</b>( [STRING] )</dt> 
<dd>Without arguments, the field is returned as <b>stringify()</b> does. Otherwise, the STRING is parsed with <b>parse()</b> to replace the object's content. <p>It is more clear to call either <b>stringify()</b> or <b>parse()</b> directly, because this method does not add additional processing.</p> </dd>
</dl> <h2>DETAILS</h2> <h3>SUB-CLASS PACKAGE NAMES</h3>
<p>All sub-classes should be called Mail::Field::<i>name</i> where <i>name</i> is derived from the tag using these rules.</p>
<ul> <li>Consider a tag as being made up of elements separated by '-'</li> <li>Convert all characters to lowercase except the first in each element, which should be uppercase.</li> <li><i>name</i> is then created from these elements by using the first N characters from each element.</li> <li>N is calculated by using the formula :-  <pre>    int((7 + #elements) / #elements)
    </pre> </li> <li><i>name</i> is then limited to a maximum of 8 characters, keeping the first 8 characters.</li>
</ul>
<p>For an example of this take a look at the definition of the _header_pkg_name() subroutine in &quot;Mail::Field&quot;</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: Undefined subroutine &lt;method&gt; called</dt> 
<dd>Mail::Field objects use autoloading to compile new functionality. Apparently, the method called is not implemented for the specific class of the field object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of the MailTools distribution, <i>http://perl.overmeer.net/mailtools/</i>.</p> <h2>AUTHORS</h2>
<p>The MailTools bundle was developed by Graham Barr. Later, Mark Overmeer took over maintenance without commitment to further development.</p>
<p>Mail::Cap by Gisle Aas &lt;aas@oslonett.no&gt;. Mail::Field::AddrList by Peter Orbaek &lt;poe@cit.dk&gt;. Mail::Mailer and Mail::Send by Tim Bunce &lt;Tim.Bunce@ig.co.uk&gt;. For other contributors see ChangeLog.</p> <h2>LICENSE</h2>
<p>Copyrights 1995-2000 Graham Barr &lt;gbarr@pobox.com&gt; and 2001-2024 Mark Overmeer &lt;perl@overmeer.net&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://www.perl.com/perl/misc/Artistic.html</i></p>
