---
title: "Parse::MediaWikiDump::Revisions(3)"
name: "parse-mediawikidump-revisions"
section: "3"
letter: "p"
url: "/docs/linux/man/3-parse-mediawikidump-revisions/"
description: "Parse::MediaWikiDump::Revisions – Object capable of processing dump files with multiple revisions per article"
---

<p>Parse::MediaWikiDump::Revisions – Object capable of processing dump files with multiple revisions per article</p> <h2>ABOUT</h2>
<p>This object is used to access the metadata associated with a MediaWiki instance and provide an iterative interface for extracting the indidivual article revisions out of the same. To gurantee that there is only a single revision per article use the Parse::MediaWikiDump::Revisions object.</p> <h2>SYNOPSIS</h2>
<pre><code>  $pmwd = Parse::MediaWikiDump-&gt;new;
  $revisions = $pmwd-&gt;revisions('pages-articles.xml');
  $revisions = $pmwd-&gt;revisions(\*FILEHANDLE);
  
  #print the title and id of each article inside the dump file
  while(defined($page = $revisions-&gt;next)) {
    print "title '", $page-&gt;title, "' id ", $page-&gt;id, "\n";
  }</code></pre><h2>STATUS</h2>
<p>This software is being RETIRED - MediaWiki::DumpFile is the official successor to Parse::MediaWikiDump and includes a compatibility library called MediaWiki::DumpFile::Compat that is 100% API compatible and is a near perfect standin for this module. It is faster in all instances where it counts and is actively maintained. Any undocumented deviation of MediaWiki::DumpFile::Compat from Parse::MediaWikiDump is considered a bug and will be fixed.</p> <h2>METHODS</h2>
<dl> 
<dt>$revisions-&gt;new</dt> 
<dd>Open the specified MediaWiki dump file. If the single argument to this method is a string it will be used as the path to the file to open. If the argument is a reference to a filehandle the contents will be read from the filehandle as specified.</dd> 
<dt>$revisions-&gt;next</dt> 
<dd>Returns an instance of the next available Parse::MediaWikiDump::page object or returns undef if there are no more articles left.</dd> 
<dt>$revisions-&gt;version</dt> 
<dd>Returns a plain text string of the dump file format revision number</dd> 
<dt>$revisions-&gt;sitename</dt> 
<dd>Returns a plain text string that is the name of the MediaWiki instance.</dd> 
<dt>$revisions-&gt;base</dt> 
<dd>Returns the URL to the instances main article in the form of a string.</dd> 
<dt>$revisions-&gt;generator</dt> 
<dd>Returns a string containing 'MediaWiki' and a version number of the instance that dumped this file. Example: 'MediaWiki 1.14alpha'</dd> 
<dt>$revisions-&gt;case</dt> 
<dd>Returns a string describing the case sensitivity configured in the instance.</dd> 
<dt>$revisions-&gt;namespaces</dt> 
<dd>Returns a reference to an array of references. Each reference is to another array with the first item being the unique identifier of the namespace and the second element containing a string that is the name of the namespace.</dd> 
<dt>$revisions-&gt;namespaces_names</dt> 
<dd>Returns an array reference the array contains strings of all the namespaces each as an element.</dd> 
<dt>$revisions-&gt;current_byte</dt> 
<dd>Returns the number of bytes that has been processed so far</dd> 
<dt>$revisions-&gt;size</dt> 
<dd>Returns the total size of the dump file in bytes.</dd>
</dl> <h2>EXAMPLE</h2> <h3>Extract the article text of each revision of an article using a given title</h3>
<pre>  #!/usr/bin/perl
  
  use strict;
  use warnings;
  use Parse::MediaWikiDump;
  
  my $file = shift(@ARGV) or die &quot;must specify a MediaWiki dump of the current pages&quot;;
  my $title = shift(@ARGV) or die &quot;must specify an article title&quot;;
  my $pmwd = Parse::MediaWikiDump-&gt;new;
  my $dump = $pmwd-&gt;revisions($file);
  my $found = 0;
  
  binmode(STDOUT, ':utf8');
  binmode(STDERR, ':utf8');
  
  #this is the only currently known value but there could be more in the future
  if ($dump-&gt;case ne 'first-letter') {
    die &quot;unable to handle any case setting besides 'first-letter'&quot;;
  }
  
  $title = case_fixer($title);
  
  while(my $revision = $dump-&gt;next) {
    if ($revision-&gt;title eq $title) {
      print STDERR &quot;Located text for $title revision &quot;, $revision-&gt;revision_id, &quot;\n&quot;;
      my $text = $revision-&gt;text;
      print $$text;
      
      $found = 1;
    }
  }
  
  print STDERR &quot;Unable to find article text for $title\n&quot; unless $found;
  exit 1;
  
  #removes any case sensativity from the very first letter of the title
  #but not from the optional namespace name
  sub case_fixer {
    my $title = shift;
  
    #check for namespace
    if ($title =~ /^(.+?):(.+)/) {
      $title = $1 . ':' . ucfirst($2);
    } else {
      $title = ucfirst($title);
    }
  
    return $title;
  }
</pre> <h2>LIMITATIONS</h2> <h3>Version 0.4</h3>
<p>This class was updated to support version 0.4 dump files from a MediaWiki instance but it does not currently support any of the new information available in those files.</p>
