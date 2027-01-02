---
title: "User::Identity::Archive::Plain(3)"
name: "user-identity-archive-plain"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user-identity-archive-plain/"
description: "User::Identity::Archive::Plain – simple, plain text archiver"
---

<p>User::Identity::Archive::Plain – simple, plain text archiver</p> <h2>INHERITANCE</h2>
<pre> User::Identity::Archive::Plain
   is a User::Identity::Archive
   is a User::Identity::Item
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use User::Identity::Archive::Plain;
  my $friends = User::Identity::Archive::Plain-&gt;new('friends');
  $friends-&gt;from(\*FH);
  $friends-&gt;from('.friends');</code></pre><h2>DESCRIPTION</h2>
<p>This archiver, which extends User::Identity::Archive, uses a very simple plain text file to store the information of users. The syntax is described in the DETAILS section, below.</p>
<p>Extends &quot;DESCRIPTION&quot; in User::Identity::Archive.</p> <h2>OVERLOADED</h2>
<p>Extends &quot;OVERLOADED&quot; in User::Identity::Archive.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in User::Identity::Archive.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in User::Identity::Archive.</p>
<dl> 
<dt>$class-&gt;<b>new</b>( [$name], %options )</dt> 
<dd>   <pre> -Option       --Defined in             --Default
  abbreviations                           []
  description    User::Identity::Item     undef
  from           User::Identity::Archive  undef
  name           User::Identity::Item     &lt;required&gt;
  only                                    []
  parent         User::Identity::Item     undef
  tabstop                                 8
    </pre> </dd>
</dl> <dl> 
<dt>abbreviations =&gt; HASH|ARRAY</dt> 
<dd>Adds a set of abbreviations for collections to the syntax of the plain text archiver. See section &quot;Simplified class names&quot; for a list of predefined names.</dd> 
<dt>description =&gt; STRING</dt> 
 
<dt>from =&gt; $filehandle|$file</dt> 
 
<dt>name =&gt; STRING</dt> 
 
<dt>only =&gt; \@abbrevs|$abbrev</dt> 
<dd>Lists the only information (as (LIST of) abbreviations) which should be read. Other information is removed before even checking whether it is a valid abbreviation or not.</dd> 
<dt>parent =&gt; OBJECT</dt> 
 
<dt>tabstop =&gt; INTEGER</dt> 
<dd>Sets the default tab-stop width.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in User::Identity::Archive.</p>
<dl> 
<dt>$obj-&gt;<b>abbreviation</b>( $name, [$class] )</dt> 
<dd>Returns the class which is capable of storing information which is grouped as $name. With $class argument, you add (or overrule) the definitions of an abbreviation. The $class is automatically loaded. <p>If $class is &quot;undef&quot;, then the abbreviation is deleted. The class name which is deleted is returned.</p> </dd> 
<dt>$obj-&gt;<b>abbreviations</b>()</dt> 
<dd>Returns a sorted list of all names which are known as abbreviations.</dd> 
<dt>$obj-&gt;<b>defaultTabStop</b>( [$integer] )</dt> 
<dd>Returns the width of a tab, optionally after setting it. This must be the same as set in your editor.</dd> 
<dt>$obj-&gt;<b>description</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>name</b>( [$newname] )</dt> 
<dd>Inherited, see &quot;Attributes&quot; in User::Identity::Item</dd>
</dl> <h3>Collections</h3>
<p>Extends &quot;Collections&quot; in User::Identity::Archive.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>($collection, $role)</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>addCollection</b>( $object | &lt;[$type], %options&gt; )</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>collection</b>($name)</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>parent</b>( [$parent] )</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>removeCollection</b>($object|$name)</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$any-&gt;<b>type</b>()</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd> 
<dt>$obj-&gt;<b>user</b>()</dt> 
<dd>Inherited, see &quot;Collections&quot; in User::Identity::Item</dd>
</dl> <h3>Searching</h3>
<p>Extends &quot;Searching&quot; in User::Identity::Archive.</p>
<dl> 
<dt>$obj-&gt;<b>find</b>($collection, $role)</dt> 
<dd>Inherited, see &quot;Searching&quot; in User::Identity::Item</dd>
</dl> <h3>Access to the archive</h3>
<p>Extends &quot;Access to the archive&quot; in User::Identity::Archive.</p>
<dl> 
<dt>$obj-&gt;<b>from</b>( &lt;$fh|$filename|ARRAY&gt;, %options )</dt> 
<dd>Read the plain text information from the specified $fh, $filename, STRING, or &quot;ARRAY&quot; of lines. Improves base, see &quot;Access to the archive&quot; in User::Identity::Archive  <pre> -Option --Default
  tabstop  &lt;default from object&gt;
    </pre> </dd>
</dl> <dl> 
<dt>tabstop =&gt; INTEGER</dt> 

</dl>  <h2>DETAILS</h2> <h3>The Plain Archiver Format</h3>
<p><i>Simplified class names</i></p>
<p>It is too much work to specify full class named on each spot where you want to create a new object with data. Therefore, abbreviations are introduced. Use new(abbreviations) or <b>abbreviations()</b> to add extra abbreviations or to overrule some predefined.</p>
<p>Predefined names: <br/> user User::Identity <br/> email Mail::Identity <br/> location User::Identity::Location <br/> system User::Identity::System <br/> list User::Identity::Collection::Emails</p>
<p>It would have been nicer to refer to a <i>person</i> in stead of a <i>user</i>, however that would add to the confusion with the name-space.</p>
<p><i>Indentation says all</i></p>
<p>The syntax is as simple as possible. An extra indentation on a line means that the variable or class is a collection within the class on the line before.</p>

<pre>  user markov
    location home
       country NL
    email home
       address  mark@overmeer.net
       location home
    email work
       address  solutions@overmeer.bet
  email tux
     address tux@fish.net
</pre>
<p>The above defines two items: one User::Identity named &quot;markov&quot;, and an e-mail address &quot;tux&quot;. The user has two collections: one contains a single location, and one stores two e-mail addresses.</p>
<p>To add to the confusion: the &quot;location&quot; is defined as field in &quot;email&quot; and as collection. The difference is easily detected: if there are indented fields following the line it is a collection. Mistakes will in most cases result in an error message.</p>
<p><i>Long lines</i></p>
<p>If you want to continue on the next line, because your content is too large, then add a backslash to the end, like this:</p>

<pre>  email home
     description This is my home address,     \
                 But I sometimes use this for \
                 work as well
     address tux@fish.aq
</pre>
<p>Continuations do not play the game of indentation, so what you also can do is:</p>

<pre>  email home
     description               \
  This is my home address,     \
  But I sometimes use this for \
  work as well
     address tux@fish.aq
</pre>
<p>The fields &quot;comment&quot; and &quot;address&quot; must be correctly indented. The line terminations are lost, which is useful for most fields. However, if you need them, you have to check the description of the applicable field.</p>
<p><i>Comments</i></p>
<p>You may add comments and white spaces. Comments start with a '#' as first non-blank character on the line. Comments are <b>not allowed</b> on the same line as real data, as some languages (like Perl) permit.</p>
<p>You can insert comments and blank lines on all places where you need them:</p>

<pre>  user markov
     # my home address
     email home
        # useless comment statement
        address tux@fish.aq
        location #mind_the_hash
</pre>
<p>is equivalent to:</p>

<pre>  user markov
     email home
        address tux@fish.aq
        location #mind_the_hash
</pre>
<p><i>References</i></p>
<p>Often you will have the need to add the same information to two items, for instance, multiple people share the same address. In this case, you can create a reference. However, this is only permitted for whole items: you can refer to someone's location, but not to the person's street.</p>
<p>To create a reference to an item of someone else, use</p>

<pre>  user markov
     location home = user(cleo).location(home)
     location work
        organization   MARKOV Solutions
</pre>
<p><i>Configuration parameters</i></p>
<p>You can add some configuration lines as well. On the moment, the only one defined is</p>

<pre>  tabstop = 4
</pre>
<p>which can be used to change the meaning of tabs in the file. The default setting is 8, but some people prefer 4 (or other values).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot load collection module for $type ($class): $@</dt> 
<dd>Either the specified $type does not exist, or that module named $class returns compilation errors. If the type as specified in the warning is not the name of a package, you specified a nickname which was not defined. Maybe you forgot the 'require' the package which defines the nickname. Cast by addCollection()</dd> 
<dt>Error: cannot read archive from a $type.</dt> 
<dd>Cast by from()</dd> 
<dt>Fault: cannot read archive from file $file: $!</dt> 
<dd>Cast by from()</dd> 
<dt>Error: nvalid collection $name.</dt> 
<dd>The collection with $name does not exist and can not be created. Cast by add()</dd> 
<dt>Warning: option 'only' specifies undefined abbreviation '$abbrev'.</dt> 
<dd>Cast by new()</dd> 
<dt>Info: reading archive data from $source.</dt> 
<dd>Cast by from()</dd> 
<dt>Error: this $object is not a collection.</dt> 
<dd>Cast by addCollection()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of User-Identity version 4.00, built on December 12, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2003-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
