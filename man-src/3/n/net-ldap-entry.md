---
title: "Net::LDAP::Entry(3)"
name: "net-ldap-entry"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-entry/"
description: "Net::LDAP::Entry – An LDAP entry object"
---

<p>Net::LDAP::Entry – An LDAP entry object</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP;
 $ldap = Net::LDAP-&gt;new ( $host );
 $mesg = $ldap-&gt;search ( @search_args );
 my $max = $mesg-&gt;count;
 for ( $i = 0 ; $i &lt; $max ; $i++ ) {
   my $entry = $mesg-&gt;entry ( $i );
   foreach my $attr ( $entry-&gt;attributes ) {
     print join( "\n ", $attr, $entry-&gt;get_value( $attr ) ), "\n";
   }
 }
 # or
 use Net::LDAP::Entry;
 $entry = Net::LDAP::Entry-&gt;new;
 $entry-&gt;dn($dn);
 $entry-&gt;add (
   attr1 =&gt; 'value1',
   attr2 =&gt; [ qw(value1 value2) ]
 );
 $entry-&gt;delete ( 'unwanted' );
 $entry-&gt;replace (
   attr1 =&gt; 'newvalue',
   attr2 =&gt; [ qw(new values) ]
 );
 $entry-&gt;update ( $ldap ); # update directory server
 $entry2 = $entry-&gt;clone; # copies entry
 # new alternate syntax
 $entry = Net::LDAP::Entry-&gt;new ( $dn,
   attr1 =&gt; 'value1',
   attr2 =&gt; [ qw(value1 value2) ]
 )-&gt;add(
   attr3   =&gt; 'value'
 )-&gt;update( $ldap );</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Net::LDAP::Entry</b> object represents a single entry in the directory. It is a container for attribute-value pairs.</p>
<p>A <b>Net::LDAP::Entry</b> object can be used in two situations. The first and probably most common use is in the result of a search to the directory server.</p>
<p>The other is where a new object is created locally and then a single command is sent to the directory server to add, modify or replace an entry. Entries for this purpose can also be created by reading an LDIF file with the Net::LDAP::LDIF module.</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>new ( )</dt> 
<dd>Create a new entry object with the changetype set to 'add'. Optionally, you can provide a DN and a list of arguments passed to the add method.  <pre> Net::LDAP::Entry-&gt;new()
 # or
 Net::LDAP::Entry-&gt;new( $dn )
 # or
 Net::LDAP::Entry-&gt;new( $dn ,
  objectClass =&gt; [qw( top posixAccount )] , uid =&gt; 'admin'
 )
    </pre> </dd> 
<dt>clone ( )</dt> 
<dd>Returns a copy of the <b>Net::LDAP::Entry</b> object.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>add ( ATTR =&gt; VALUE, ... )</dt> 
<dd>Add more attributes or values to the entry and returns the entry itself. Each &quot;VALUE&quot; should be a string if only a single value is wanted in the attribute, or a reference to an array of strings if multiple values are wanted. The values given will be added to the values which already exist for the given attributes.  <pre> $entry-&gt;add ( 'sn' =&gt; 'Barr' );
 $entry-&gt;add ( 'street' =&gt; [ '1 some road','nowhere' ] );
    </pre> <p><b>NOTE</b>: these changes are local to the client and will not appear on the directory server until the &quot;update&quot; method is called. As &quot;add&quot; returns the entry, you can write something like.</p>  <pre> $entry-&gt;add ( 'sn' =&gt; 'Barr' )-&gt;update( $ldap );
    </pre> </dd> 
<dt>attributes ( OPTIONS )</dt> 
<dd>Return a list of attributes in this entry</dd>
</dl> <dl> 
<dt>nooptions =&gt; 1</dt> 
<dd>Return a list of the attribute names excluding any options. For example for the entry  <pre>  name: Graham Barr
  name;en-us: Bob
  jpegPhoto;binary: **binary data**
    </pre> <p>then</p>  <pre>  @values = $entry-&gt;attributes;
  print &quot;default: @values\n&quot;;
  @values = $entry-&gt;attributes ( nooptions =&gt; 1 );
  print &quot;nooptions: @values\n&quot;;
    </pre> <p>will output</p>  <pre>  default: name name;en-us jpegPhoto;binary
  nooptions: name jpegPhoto
    </pre> </dd>
</dl> 
<dl> 
<dt>changetype ( )</dt> 
<dd>Returns the type of operation that would be performed when the update method is called.</dd> 
<dt>changetype ( TYPE )</dt> 
<dd>Set the type of operation that will be performed when the update method is called to &quot;TYPE&quot;. Returns the entry itself. <p>Possible values for &quot;TYPE&quot; are</p> </dd>
</dl> <dl> 
<dt>add</dt> 
<dd>The update method will call the add method on the client object, which will result in the entry being added to the directory server.</dd> 
<dt>delete</dt> 
<dd>The update method will call the delete method on the client object, which will result in the entry being removed from the directory server.  <pre> $entry-&gt;delete-&gt;update( $ldap )
    </pre> </dd> 
<dt>modify</dt> 
<dd>The update method will call the modify method on the client object, which will result in any changes that have been made locally being made to the entry on the directory server.</dd> 
<dt>moddn/modrdn</dt> 
<dd>The update method will call the moddn method on the client object, which will result in any DN changes that have been made locally being made to the entry on the directory server. These DN changes are specified by setting the entry attributes newrdn, deleteoldrdn, and (optionally) newsuperior.</dd>
</dl> 
<dl> 
<dt>delete ( )</dt> 
<dd>Delete the entry from the server on the next call to &quot;update&quot;.</dd> 
<dt>delete ( ATTR =&gt; [ VALUE, ... ], ... )</dt> 
<dd>Delete the values of given attributes from the entry. Values are references to arrays; passing a reference to an empty array is the same as passing &quot;undef&quot;, and will result in the entire attribute being deleted. For example:  <pre> $entry-&gt;delete ( 'mail' =&gt; [ 'foo.bar@example.com' ] );
 $entry-&gt;delete ( 'description' =&gt; [ ], 'streetAddress' =&gt; [ ] );
    </pre> <p><b>NOTE</b>: these changes are local to the client and will not appear on the directory server until the &quot;update&quot; method is called.</p> </dd> 
<dt>dn ( )</dt> 
<dd>Get the DN of the entry.</dd> 
<dt>dn ( DN )</dt> 
<dd>Set the DN for the entry, and return the previous value. <p><b>NOTE</b>: these changes are local to the client and will not appear on the directory server until the &quot;update&quot; method is called.</p> </dd> 
<dt>ldif ( OPTION =&gt; VALUE, ... )</dt> 
<dd>Returns the entry as an LDIF string. Possible options are all options &quot;new&quot; in Net::LDAP::LDIF allows, with two being treated special:</dd>
</dl> <dl> 
<dt>change =&gt; VALUE</dt> 
<dd>If given a true value then the LDIF will be generated as a change record. If false, then the LDIF generated will represent the entry content. If unspecified then it will default to true if the entry has changes and false if no changes have been applied to the entry.</dd> 
<dt>version =&gt; VALUE</dt> 
<dd>No matter what value is passed, it will be ignored, and treated as if 0 were given.</dd>
</dl> 
<dl> 
<dt>dump ( [ FILEHANDLE ] )</dt> 
<dd>Dump the entry to the given filehandle. <p>This method is intended for debugging purposes and does not treat binary attributes specially. It also does not deal properly with entries resulting from LDIF change records.</p> <p>See Net::LDAP::LDIF on how to generate LDIF output.</p> <p>If &quot;FILEHANDLE&quot; is omitted &quot;STDOUT&quot; is used by default.</p> </dd> 
<dt>exists ( ATTR )</dt> 
<dd>Returns &quot;TRUE&quot; if the entry has an attribute called &quot;ATTR&quot;.</dd> 
<dt>get_value ( ATTR, OPTIONS )</dt> 
<dd>Get the values for the attribute &quot;ATTR&quot;. In a list context returns all values for the given attribute, or the empty list if the attribute does not exist. In a scalar context returns the first value for the attribute or undef if the attribute does not exist.</dd>
</dl> <dl> 
<dt>alloptions =&gt; 1</dt> 
<dd>The result will be a hash reference. The keys of the hash will be the options and the hash value will be the values for those attributes. For example if an entry had:  <pre> name: Graham Barr
 name;en-us: Bob
    </pre> <p>Then a get for attribute &quot;name&quot; with alloptions set to a true value</p>  <pre> $ref = $entry-&gt;get_value ( 'name', alloptions =&gt; 1 );
    </pre> <p>will return a hash reference that would be like</p>  <pre> {
   ''       =&gt; [ 'Graham Barr' ],
   ';en-us' =&gt; [ 'Bob' ]
 }
    </pre> <p>If alloptions is not set or is set to false only the attribute values for the exactly matching name are returned.</p> </dd> 
<dt>nooptions =&gt; 1</dt> 
<dd>Instead of only returning the values of the exactly matching attribute name, get the attribute values of all attributes with the base name given. I.e. in the example above, calling  <pre> @array = $entry-&gt;get_value ( 'name', nooptions =&gt; 1 );
    </pre> <p>will yield</p>  <pre> ( 'Graham Barr', 'Bob' )
    </pre> <p>The name of this option has neen chosen for consistency with the equally named option in the attributes method.</p> </dd> 
<dt>asref =&gt; 1</dt> 
<dd>The result will be a reference to an array containing all the values for the attribute, or &quot;undef&quot; if the attribute does not exist.  <pre> $scalar = $entry-&gt;get_value ( 'name' );
    </pre> <p>$scalar will be the first value for the &quot;name&quot; attribute, or &quot;undef&quot; if the entry does not contain a &quot;name&quot; attribute.</p>  <pre> $ref = $entry-&gt;get_value ( 'name', asref =&gt; 1 );
    </pre> <p>$ref will be a reference to an array, which will have all the values for the &quot;name&quot; attribute. If the entry does not have an attribute called &quot;name&quot; then $ref will be &quot;undef&quot;.</p> </dd>
</dl> <p><b>NOTE</b>: In the interest of performance the array references returned by &quot;get_value&quot; may be references to structures held inside the entry object. These values and their contents should <b>NOT</b> be modified directly.</p> <dl> 
<dt>replace ( ATTR =&gt; VALUE, ... )</dt> 
<dd>Similar to &quot;add&quot;, except that the values given will replace any values that already exist for the given attributes. <p><b>NOTE</b>: these changes are local to the client and will not appear on the directory server until the &quot;update&quot; method is called.</p> </dd> 
<dt>update ( CLIENT [, OPTIONS ] )</dt> 
<dd>Update the directory server with any changes that have been made locally to the attributes of this entry. This means any calls that have been made to add, replace or delete since the last call to changetype or update was made. <p>This method can also be used to modify the DN of the entry on the server, by specifying moddn or modrdn as the changetype, and setting the entry attributes newrdn, deleteoldrdn, and (optionally) newsuperior.</p> <p>&quot;CLIENT&quot; is a &quot;Net::LDAP&quot; object where the update will be sent to.</p> <p>&quot;OPTIONS&quot; may be options to the &quot;Net::LDAP&quot; actions on CLIENT corresponding to the entry's changetype.</p> <p>The result will be an object of type Net::LDAP::Message as returned by the add, modify or delete method called on CLIENT.</p> <p>Alternatively &quot;CLIENT&quot; can also be a &quot;Net::LDAP::LDIF&quot; object, that must be an LDIF file opened for writing.</p> <p>In this case, the entry, together with any &quot;OPTIONS&quot; is passed as arguments to the &quot;write_entry&quot; method of the &quot;CLIENT&quot; object.</p> <p>Here too, the result is an object class &quot;Net::LDAP::Message&quot;. On error, the error code is &quot;LDAP_OTHER&quot; with the LDIF error message in the error text.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::LDAP, Net::LDAP::LDIF</p> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
