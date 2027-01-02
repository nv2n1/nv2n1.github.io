---
title: "Catmandu::Importer::LDAP(3)"
name: "catmandu-importer-ldap"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-importer-ldap/"
description: "Catmandu::Importer::LDAP – Package that imports LDAP directories"
---

<p>Catmandu::Importer::LDAP – Package that imports LDAP directories</p> <h2>SYNOPSIS</h2>
<pre><code>    # From the command line
    # Anonymous bind to find all 'Patrick's
    $ catmandu convert LDAP \
            --host ldaps://ldaps.ugent.be \
            --search-filter '(givenName=Patrick)' \
            --search-base 'dc=ugent, dc=be' to YAML
    # From Perl
    use Catmandu;
    my $importer = Catmandu-&gt;importer('LDAP',
                         host          =&gt; 'ldaps://ldaps.ugent.be' ,
                         search_filter =&gt; '(givenName=Patrick)' ,
                         search_base   =&gt; 'dc=ugent, dc=be'
                    );
    my $exporter = Catmandu-&gt;exporter('YAML');
    $exporter-&gt;add_many($importer);
    $exporter-&gt;commit;</code></pre><h2>CONFIGURATION</h2>
<dl> 
<dt>host</dt> 
<dd>The LDAP host to connect to</dd> 
<dt>base</dt> 
<dd>The base to bind to (if not specified it is an anonymous bind)</dd> 
<dt>password</dt> 
<dd>The password needed for the bind</dd> 
<dt>search_base</dt> 
<dd>The DN that is the base object entry relative to which the search is to be performed.</dd> 
<dt>search_filter</dt> 
<dd>One or more search filters. E.g.  <pre>   (givenName=Patrick)    # search Patrick
   (&amp;(givenName=Patrick)(postalCode=9000))  # search Patrick AND postalcode=9000
   (|)(givenName=Patrick)(postalCode=9000)) # search Patrick OR postcalcode=9000
    </pre> </dd>
</dl> <h2>METHODS</h2>
<p>Every Catmandu::Importer is a Catmandu::Iterable all its methods are inherited. The methods are not idempotent: LDAP streams can only be read once.</p> <h2>SEE ALSO</h2>
<p>Catmandu , Catmandu::Importer , Catmandu::Iterable</p>
