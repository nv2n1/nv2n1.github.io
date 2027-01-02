---
title: "MediaWiki::DumpFile::Compat::Pages(3)"
name: "mediawiki-dumpfile-compat-pages"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mediawiki-dumpfile-compat-pages/"
description: "Parse::MediaWikiDump::Pages – Object capable of processing dump files with a single revision per article"
---

<p>Parse::MediaWikiDump::Pages – Object capable of processing dump files with a single revision per article</p> <h2>ABOUT</h2>
<p>This object is used to access the metadata associated with a MediaWiki instance and provide an iterative interface for extracting the individual articles out of the same. This module does not allow more than one revision for each specific article; to parse a comprehensive dump file use the Parse::MediaWikiDump::Revisions object.</p> <h2>SYNOPSIS</h2>
<pre><code>  use MediaWiki::DumpFile::Compat;
  
  $pmwd = Parse::MediaWikiDump-&gt;new;
  
  $input = 'pages-articles.xml';
  $input = \*FILEHANDLE;
  
  $pages = $pmwd-&gt;pages();
  $pages = $pmwd-&gt;pages();
  $pages = $pmwd-&gt;pages(input =&gt; $input, fast_mode =&gt; 0);
  
  #print the title and id of each article inside the dump file
  while(defined($page = $pages-&gt;next)) {
    print "title '", $page-&gt;title, "' id ", $page-&gt;id, "\n";
  }</code></pre><h2>METHODS</h2>
<dl> 
<dt>$pages-&gt;new</dt> 
<dd>Open the specified MediaWiki dump file. If the single argument to this method is a string it will be used as the path to the file to open. If the argument is a reference to a filehandle the contents will be read from the filehandle as specified. <p>If more than one argument is supplied the arguments must be a hash of configuration options. The input option is required and is the same as previously described. The fast_mode option is optional, defaults to being off, and if set to a true value will cause the parser to run in a mode that is much faster but only provides access to the title and text contents of a page. See the MediaWiki::DumpFile::Pages for details about fast mode.</p> </dd> 
<dt>$pages-&gt;next</dt> 
<dd>Returns an instance of the next available Parse::MediaWikiDump::page object or returns undef if there are no more articles left.</dd> 
<dt>$pages-&gt;version</dt> 
<dd>Returns a plain text string of the dump file format revision number</dd> 
<dt>$pages-&gt;sitename</dt> 
<dd>Returns a plain text string that is the name of the MediaWiki instance.</dd> 
<dt>$pages-&gt;base</dt> 
<dd>Returns the URL to the instances main article in the form of a string.</dd> 
<dt>$pages-&gt;generator</dt> 
<dd>Returns a string containing 'MediaWiki' and a version number of the instance that dumped this file. Example: 'MediaWiki 1.14alpha'</dd> 
<dt>$pages-&gt;case</dt> 
<dd>Returns a string describing the case sensitivity configured in the instance.</dd> 
<dt>$pages-&gt;namespaces</dt> 
<dd>Returns a reference to an array of references. Each reference is to another array with the first item being the unique identifier of the namespace and the second element containing a string that is the name of the namespace.</dd> 
<dt>$pages-&gt;namespaces_names</dt> 
<dd>Returns an array reference the array contains strings of all the namespaces each as an element.</dd> 
<dt>$pages-&gt;current_byte</dt> 
<dd>Returns the number of bytes that has been processed so far</dd> 
<dt>$pages-&gt;size</dt> 
<dd>Returns the total size of the dump file in bytes.</dd>
</dl> <h3>Scan an article dump file for double redirects that exist in the most recent article revision</h3>
<pre>  #!/usr/bin/perl
  
  #progress information goes to STDERR, a list of double redirects found
  #goes to STDOUT
  
  binmode(STDOUT, &quot;:utf8&quot;);
  binmode(STDERR, &quot;:utf8&quot;);
  
  use strict;
  use warnings;
  use MediaWiki::DumpFile::Compat;
  
  my $file = shift(@ARGV);
  my $pmwd = Parse::MediaWikiDump-&gt;new;
  my $pages;
  my $page;
  my %redirs;
  my $artcount = 0;
  my $file_size;
  my $start = time;
  
  if (defined($file)) {
        $file_size = (stat($file))[7];
        $pages = $pmwd-&gt;pages($file);
  } else {
        print STDERR &quot;No file specified, using standard input\n&quot;;
        $pages = $pmwd-&gt;pages(\*STDIN);
  }
  
  #the case of the first letter of titles is ignored - force this option
  #because the other values of the case setting are unknown
  die 'this program only supports the first-letter case setting' unless
        $pages-&gt;case eq 'first-letter';
  
  print STDERR &quot;Analyzing articles:\n&quot;;
  
  while(defined($page = $pages-&gt;next)) {
    update_ui() if ++$artcount % 500 == 0;
  
    #main namespace only
    next unless $page-&gt;namespace eq '';
    next unless defined($page-&gt;redirect);
  
    my $title = case_fixer($page-&gt;title);
    #create a list of redirects indexed by their original name
    $redirs{$title} = case_fixer($page-&gt;redirect);
  }
  
  my $redir_count = scalar(keys(%redirs));
  print STDERR &quot;done; searching $redir_count redirects:\n&quot;;
  
  my $count = 0;
  
  #if a redirect location is also a key to the index we have a double redirect
  foreach my $key (keys(%redirs)) {
    my $redirect = $redirs{$key};
  
    if (defined($redirs{$redirect})) {
      print &quot;$key\n&quot;;
      $count++;
    }
  }
  
  print STDERR &quot;discovered $count double redirects\n&quot;;
  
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
  
  sub pretty_bytes {
    my $bytes = shift;
    my $pretty = int($bytes) . ' bytes';
  
    if (($bytes = $bytes / 1024) &gt; 1) {
      $pretty = int($bytes) . ' kilobytes';
    }
  
    if (($bytes = $bytes / 1024) &gt; 1) {
      $pretty = sprintf(&quot;%0.2f&quot;, $bytes) . ' megabytes';
    }
  
    if (($bytes = $bytes / 1024) &gt; 1) {
      $pretty = sprintf(&quot;%0.4f&quot;, $bytes) . ' gigabytes';
    }
  
    return $pretty;
  }
  
  sub pretty_number {
    my $number = reverse(shift);
    $number =~ s/(...)/$1,/g;
    $number = reverse($number);
    $number =~ s/^,//;
  
    return $number;
  }
  
  sub update_ui {
    my $seconds = time - $start;
    my $bytes = $pages-&gt;current_byte;
  
    print STDERR &quot;  &quot;, pretty_number($artcount),  &quot; articles; &quot;; 
    print STDERR pretty_bytes($bytes), &quot; processed; &quot;;
  
    if (defined($file_size)) {
      my $percent = int($bytes / $file_size * 100);
  
      print STDERR &quot;$percent% completed\n&quot;; 
    } else {
      my $bytes_per_second = int($bytes / $seconds);
      print STDERR pretty_bytes($bytes_per_second), &quot; per second\n&quot;;
    }
  }
</pre> <h3>Version 0.4</h3>
<p>This class was updated to support version 0.4 dump files from a MediaWiki instance but it does not currently support any of the new information available in those files.</p>
