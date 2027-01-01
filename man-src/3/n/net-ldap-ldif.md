---
title: "Net::LDAP::LDIF(3)"
name: "net-ldap-ldif"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-ldif/"
description: "Net::LDAP::LDIF – LDIF reading and writing"
---

<p>Net::LDAP::LDIF – LDIF reading and writing</p> <h2>SYNOPSIS</h2>
<pre><code> use Net::LDAP::LDIF;
 $ldif = Net::LDAP::LDIF-&gt;new( "file.ldif", "r", onerror =&gt; 'undef' );
 while ( not $ldif-&gt;eof ( ) ) {
   $entry = $ldif-&gt;read_entry ( );
   if ( $ldif-&gt;error ( ) ) {
     print "Error msg: ", $ldif-&gt;error ( ), "\n";
     print "Error lines:\n", $ldif-&gt;error_lines ( ), "\n";
   } else {
     # do stuff
   }
 }
 $ldif-&gt;done ( );</code></pre><h2>DESCRIPTION</h2>
<p><b>Net::LDAP::LDIF</b> provides a means to convert between Net::LDAP::Entry objects and LDAP entries represented in LDIF format files. Reading and writing are supported and may manipulate single entries or lists of entries.</p>
<p>As when reading an entire file into memory with perl normally, take into account the possibility of memory use when loading an LDIF file in one go.</p> <h2>SPECIAL FEATURES</h2>
<p>By default, Net::LDAP::LDIF supports reading attribute values from URLs of type &quot;file://&quot;.</p>
<p>When Gisle Aas' LWP module package is installed, Net::LDAP::LDIF uses it to also support reading data from the URL types supported by these modules; most prominently &quot;http://&quot;, &quot;https://&quot;, and &quot;ftp://&quot; resources. This extended feature is dynamically detected at runtime.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ( FILE [[, MODE ], OPTIONS ] )</dt> 
<dd>Open the file with the given mode. <p>&quot;FILE&quot; may be the name of a file or an already open filehandle. If &quot;FILE&quot; begins or ends with a &quot;|&quot; then &quot;FILE&quot; will be passed directly to &quot;open&quot;.</p> <p>&quot;MODE&quot; can be any of the modes allowed for Perl's <b>open()</b> function, potentially extended by PerlIO layers as described in perlopentut. Alternatively, it can be one of the mode indicators &quot;r&quot;, &quot;r+&quot;, &quot;w&quot;, &quot;w+&quot;, &quot;a&quot;, &quot;a+&quot; known from C's <b>fopen()</b> function, which get mapped to their Perl counterparts. If &quot;MODE&quot; is omitted, it defaults to &quot;r&quot; for reading.</p> <p>&quot;OPTIONS&quot; is a list of name/value pairs, recognizing:</p> </dd>
</dl> <dl> 
<dt>encode =&gt; 'none' | 'canonical' | 'base64'</dt> 
<dd>Some DN values in LDIF cannot be written verbatim and have to be encoded in some way:</dd>
</dl> <dl> 
<dt>'none'</dt> 
<dd>The default.</dd> 
<dt>'canonical'</dt> 
<dd>See &quot;canonical_dn&quot; in Net::LDAP::Util.</dd> 
<dt>'base64'</dt> 
<dd>Use base64.</dd>
</dl> 
<dl> 
<dt>onerror =&gt; 'die' | 'warn' | 'undef'</dt> 
<dd>Specify what happens when an error is detected.</dd>
</dl> <dl> 
<dt>'die'</dt> 
<dd>&quot;Net::LDAP::LDIF&quot; will croak with an appropriate message.</dd> 
<dt>'warn'</dt> 
<dd>&quot;Net::LDAP::LDIF&quot; will warn with an appropriate message.</dd> 
<dt>'undef'</dt> 
<dd>&quot;Net::LDAP::LDIF&quot; will warn with an appropriate message if &quot;-w&quot; is in effect. The method that was called will return &quot;undef&quot;. <p>Note this value is the string 'undef', not the &quot;undef&quot; value.</p> </dd>
</dl> 
<dl> 
<dt>change =&gt; 1</dt> 
<dd>Write entry changes to the LDIF file instead of the entries itself. I.e. write LDAP operations acting on the entries to the file instead of the entries contents.</dd> 
<dt>lowercase =&gt; 1</dt> 
<dd>Convert attribute names to lowercase when writing.</dd> 
<dt>sort =&gt; 1</dt> 
<dd>Sort attribute names when writing entries according to the rule: objectclass first then all other attributes alphabetically sorted</dd> 
<dt>version =&gt; '1'</dt> 
<dd>Set the LDIF version to write to the resulting LDIF file. <p>According to RFC 2849 currently the only legal value for this option is <i>1</i>.</p> <p>When this option is set Net::LDAP::LDIF tries to adhere more strictly to the LDIF specification in RFC2489 in a few places.</p> <p>The default is <i>undef</i> meaning no version information is written to the LDIF file.</p> </dd> 
<dt>wrap =&gt; 78</dt> 
<dd>Number of columns where output line wrapping shall occur. <p>Default is 78. Setting it to 40 or lower inhibits wrapping.</p> </dd> 
<dt>raw =&gt; REGEX</dt> 
<dd>Use REGEX to denote the names of attributes that are to be considered binary when reading. <p>When this option is given, Net::LDAP converts all values of attributes not matching this REGEX into Perl UTF-8 strings so that the regular Perl operators (pattern matching, ...) can operate as one expects even on strings with international characters.</p> <p>If this option is not given, attribute values are treated as byte strings.</p> <p>Example: raw =&gt; qr/(?i:^jpegPhoto|;binary)/</p> </dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>read_entry ( )</dt> 
<dd>Read one entry from the file and return it as a &quot;Net::LDAP::Entry&quot; object. <p>In scalar mode, the &quot;Net::LDAP::Entry&quot; object is returned alone, while in list mode a list is returned consisting of the &quot;Net::LDAP::Entry&quot; object as first element followed by all &quot;Net::LDAP::Control&quot; objects that were part of the LDIF entry. See RFC 2849 for details.</p> </dd> 
<dt>eof ( )</dt> 
<dd>Returns <i>true</i> when the end of the file is reached.</dd> 
<dt>write_entry ( ENTRY [, OPTIONS ], ... )</dt> 
<dd>Write entries to the LDIF file. <p>The arguments accepted are a list of entries, optionally interspersed with options belonging to the preceding entry.</p> <p>For each entry, &quot;OPTIONS&quot; is a list of key-value pairs, recognizing:</p> </dd>
</dl> <dl> 
<dt>control =&gt; CONTROL</dt> 
 
<dt>control =&gt; [ CONTROL, ... ]</dt> 
<dd>See &quot;CONTROLS&quot; in Net::LDAP.</dd>
</dl> 
<dl> 
<dt>write_version ( )</dt> 
<dd>If the object's version is defined, this method allows one to explicitly write the version before an entry is written. <p>If not called explicitly, it gets called automatically when writing the first entry.</p> </dd> 
<dt>version ( [ VERSION ] )</dt> 
<dd>If called without arguments it returns the version of the LDIF file or undef if no version has been set. If called with an argument it sets the LDIF version to VERSION. <p>According to RFC 2849 currently the only legal value for VERSION is <i>1</i>.</p> </dd> 
<dt>handle ( )</dt> 
<dd>Returns the file handle the &quot;Net::LDAP::LDIF&quot; object reads from or writes to.</dd> 
<dt>done ( )</dt> 
<dd>This method signals that the LDIF object is no longer needed. If a file was opened automatically when the object was created it will be closed. This method is called automatically via DESTROY when the object goes out of scope.</dd> 
<dt>error ( )</dt> 
<dd>Returns error message if error was found.</dd> 
<dt>error_lines ( )</dt> 
<dd>Returns lines that resulted in error.</dd> 
<dt>current_entry ( )</dt> 
<dd>Returns the current &quot;Net::LDAP::Entry&quot; object.</dd> 
<dt>current_lines ( )</dt> 
<dd>Returns the lines that generated the current &quot;Net::LDAP::Entry&quot; object.</dd> 
<dt>next_lines ( )</dt> 
<dd>Returns the lines that will generate the next &quot;Net::LDAP::Entry&quot; object.</dd>
</dl> <h2>AUTHOR</h2>
<p>Graham Barr &lt;gbarr@pobox.com&gt;.</p>
<p>Please report any bugs, or post any suggestions, to the perl-ldap mailing list &lt;perl-ldap@perl.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2004 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
