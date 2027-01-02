---
title: "Parse::MediaWikiDump::Links(3)"
name: "parse-mediawikidump-links"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-mediawikidump-links/"
description: "Parse::MediaWikiDump::Links – Object capable of processing link dump files"
---

<p>Parse::MediaWikiDump::Links – Object capable of processing link dump files</p> <h2>ABOUT</h2>
<p>This object is used to access content of the SQL based category dump files by providing an iterative interface for extracting the indidivual article links to the same. Objects returned are an instance of Parse::MediaWikiDump::link.</p> <h2>SYNOPSIS</h2>
<pre><code>  $pmwd = Parse::MediaWikiDump-&gt;new;
  $links = $pmwd-&gt;links('pagelinks.sql');
  $links = $pmwd-&gt;links(\*FILEHANDLE);
  
  #print the links between articles 
  while(defined($link = $links-&gt;next)) {
    print 'from ', $link-&gt;from, ' to ', $link-&gt;namespace, ':', $link-&gt;to, "\n";
  }</code></pre><h2>STATUS</h2>
<p>This software is being RETIRED - MediaWiki::DumpFile is the official successor to Parse::MediaWikiDump and includes a compatibility library called MediaWiki::DumpFile::Compat that is 100% API compatible and is a near perfect standin for this module. It is faster in all instances where it counts and is actively maintained. Any undocumented deviation of MediaWiki::DumpFile::Compat from Parse::MediaWikiDump is considered a bug and will be fixed.</p> <h2>METHODS</h2>
<dl> 
<dt>Parse::MediaWikiDump::Links-&gt;new</dt> 
<dd>Create a new instance of a page links dump file parser</dd> 
<dt>$links-&gt;next</dt> 
<dd>Return the next available Parse::MediaWikiDump::link object or undef if there is no more data left</dd>
</dl> <h2>EXAMPLE</h2> <h3>List all links between articles in a friendly way</h3>
<pre>  #!/usr/bin/perl
  
  use strict;
  use warnings;
  
  use Parse::MediaWikiDump;
  
  my $pmwd = Parse::MediaWikiDump-&gt;new;
  my $links = $pmwd-&gt;links(shift) or die &quot;must specify a pagelinks dump file&quot;;
  my $dump = $pmwd-&gt;pages(shift) or die &quot;must specify an article dump file&quot;;
  my %id_to_namespace;
  my %id_to_pagename;
  
  binmode(STDOUT, ':utf8');
  
  #build a map between namespace ids to namespace names
  foreach (@{$dump-&gt;namespaces}) {
        my $id = $_-&gt;[0];
        my $name = $_-&gt;[1];     
  
        $id_to_namespace{$id} = $name;
  }
  
  #build a map between article ids and article titles
  while(my $page = $dump-&gt;next) {
        my $id = $page-&gt;id;
        my $title = $page-&gt;title;
  
        $id_to_pagename{$id} = $title;
  }
  
  $dump = undef; #cleanup since we don't need it anymore
  
  while(my $link = $links-&gt;next) {
        my $namespace = $link-&gt;namespace;
        my $from = $link-&gt;from;
        my $to = $link-&gt;to;
        my $namespace_name = $id_to_namespace{$namespace};      
        my $fully_qualified;
        my $from_name = $id_to_pagename{$from};
  
        if ($namespace_name eq '') {
                #default namespace
                $fully_qualified = $to;
        } else {
                $fully_qualified = &quot;$namespace_name:$to&quot;;
        }
  
        print &quot;Article \&quot;$from_name\&quot; links to \&quot;$fully_qualified\&quot;\n&quot;;
  }
</pre>
