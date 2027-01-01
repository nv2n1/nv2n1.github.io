---
title: "Net::LDAP::DSML(3)"
name: "net-ldap-dsml"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ldap-dsml/"
description: "Net::LDAP::DSML – A DSML Writer for Net::LDAP"
---

<p>Net::LDAP::DSML -- A DSML Writer for Net::LDAP</p> <h2>SYNOPSIS</h2>
<pre><code> For a directory entry;
 use Net::LDAP;
 use Net::LDAP::DSML;
 use IO::File;
 my $server = "localhost";
 my $file = "testdsml.xml";
 my $ldap = Net::LDAP-&gt;new($server);
 $ldap-&gt;bind();
 #
 # For file i/o
 #
 my $file = "testdsml.xml";
 my $io = IO::File-&gt;new($file,"w")
     or die ("failed to open $file as filehandle.$!\n");
 my $dsml = Net::LDAP::DSML-&gt;new(output =&gt; $io, pretty_print =&gt; 1 )
     or die ("DSML object creation problem using an output file.\n");
 #      OR
 #
 # For file i/o
 #
 open (IO,"&gt;$file") or die("failed to open $file.$!");
 my $dsml = Net::LDAP::DSML-&gt;new(output =&gt; *IO, pretty_print =&gt; 1)
     or die ("DSML object creation problem using an output file.\n");
 #      OR
 #
 # For array usage.
 # Pass a reference to an array.
 #
 my @data = ();
 $dsml = Net::LDAP::DSML-&gt;new(output =&gt; \@data, pretty_print =&gt; 1)
     or die ("DSML object creation problem using an output array.\n");
  my $mesg = $ldap-&gt;search(
                           base     =&gt; 'o=airius.com',
                           scope    =&gt; 'sub',
                           filter   =&gt; 'ou=accounting',
                           callback =&gt; sub {
                                         my ($mesg,$entry) =@_;
                                         $dsml-&gt;write_entry($entry)
                                          if (ref $entry eq 'Net::LDAP::Entry');
                                       }
                            );
 die ("search failed with ",$mesg-&gt;code(),"\n")  if $mesg-&gt;code();
 For directory schema;
 A file or array can be used for output, in the following example
 only an array will be used.
 my $schema = $ldap-&gt;schema();
 my @data = ();
 my $dsml = Net::LDAP::DSML-&gt;new(output =&gt; \@data, pretty_print =&gt; 1 )
      or die ("DSML object creation problem using an output array.\n");
 $dsml-&gt;write_schema($schema);
 print "Finished printing DSML\n";</code></pre><h2>DESCRIPTION</h2>
<p>Directory Service Markup Language (DSML) is the XML standard for representing directory service information in XML.</p>
<p>At the moment this module only writes DSML entry and schema entities. Reading DSML entities is a future project.</p>
<p>Eventually this module will be a full level 2 consumer and producer enabling you to give you full DSML conformance. Currently this module has the ability to be a level 2 producer. The user must understand the his/her directory server will determine the consumer and producer level they can achieve.</p>
<p>To determine conformance, it is useful to divide DSML documents into four types:</p>

<pre>  1.Documents containing no directory schema nor any references to
    an external schema.
  2.Documents containing no directory schema but containing at
    least one reference to an external schema.
  3.Documents containing only a directory schema.
  4.Documents containing both a directory schema and entries.
</pre>
<p>A producer of DSML must be able to produce documents of type 1. A producer of DSML may, in addition, be able to produce documents of types 2 through 4.</p>
<p>A producer that can produce documents of type 1 is said to be a level 1 producer. A producer than can produce documents of all four types is said to be a level 2 producer.</p> <h2>CALLBACKS</h2>
<p>The module uses callbacks to improve performance (at least the appearance of improving performance ;) and to reduce the amount of memory required to parse large DSML files. Every time a single entry or schema is processed we pass the Net::LDAP object (either an Entry or Schema object) to the callback routine.</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>new ()</dt> 
<dd>Creates a new Net::LDAP::DSML object. There are 2 options to this method. <p>&quot;output&quot; is a reference to either a file handle that has already been opened or to an array.</p> <p>&quot;pretty_print&quot; is an option to print a new line at the end of each element sequence. It makes the reading of the XML output easier for a human.</p> <p><b>Example</b></p>  <pre>  my $dsml = Net::LDAP::DSML-&gt;new();
  Prints xml data to standard out.
  my $dsml = Net::LDAP::DSML-&gt;new(output =&gt; \@array);
  my $dsml = Net::LDAP::DSML-&gt;new(output =&gt; *FILE);
  Prints xml data to a file or array.
  my $dsml = Net::LDAP::DSML-&gt;new(output =&gt; \@array, pretty_print =&gt; 1);
  my $dsml = Net::LDAP::DSML-&gt;new(output =&gt; *FILE, pretty_print =&gt; 1);
  Prints xml data to a file or array in pretty print style.
    </pre> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>start_dsml ()</dt> 
<dd>Start a DSML file.</dd> 
<dt>end_dsml ()</dt> 
<dd>End a DSML file.</dd> 
<dt>write_entry ( ENTRY )</dt> 
<dd>Entry is a Net::LDAP::Entry object. The write method will parse the LDAP data in the Entry object and put it into DSML XML format. <p><b>Example</b></p>  <pre>  my $entry = $mesg-&gt;entry();
  $dsml-&gt;write_entry($entry);
    </pre> </dd> 
<dt>write_schema ( SCHEMA )</dt> 
<dd>Schema is a Net::LDAP::Schema object. The write_schema method will parse the LDAP data in the Schema object and put it into DSML XML format. <p><b>Example</b></p>  <pre>  my $schema = $ldap-&gt;schema();
  $dsml-&gt;write_schema($schema);
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Graham Barr gbarr@pobox.com</p> <h2>SEE ALSO</h2>
<p>Net::LDAP, XML::SAX::Base</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002-2006 Graham Barr. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
