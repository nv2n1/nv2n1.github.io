---
title: "Log::Report::Extract(3)"
name: "log-report-extract"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-extract/"
description: "Log::Report::Extract – Collect translatable strings"
---

<p>Log::Report::Extract – Collect translatable strings</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Extract is extended by
   Log::Report::Extract::PerlPPI
   Log::Report::Template::Extract
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # See the extensions</code></pre><h2>DESCRIPTION</h2>
<p>This module helps maintaining the POT files, updating the list of message-ids which are kept in them. After initiation, the <b>process()</b> method needs to be called with all files which changed since last processing and the existing PO files will get updated accordingly. If no translations exist yet, one &quot;textdomain/xx.po&quot; file will be created.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>   <pre> -Option --Default
  charset  'utf-8'
  lexicon  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
<dd>The character-set used in the PO files.</dd> 
<dt>lexicon =&gt; DIRECTORY</dt> 
<dd>The place where the lexicon is kept. When no lexicon is defined yet, this will be the directory where an &quot;domain/xx.po&quot; file will be created.</dd>
</dl>  <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>addPot</b>($domain, $pot, %options)</dt> 
 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Returns the character-set used inside the POT files.</dd> 
<dt>$obj-&gt;<b>domains</b>()</dt> 
<dd>Returns a sorted list of all known domain names.</dd> 
<dt>$obj-&gt;<b>index</b>()</dt> 
<dd>Returns the Log::Report::Lexicon::Index object, which is listing the files in the lexicon directory tree.</dd> 
<dt>$obj-&gt;<b>pots</b>($domain)</dt> 
<dd>Returns the list of Log::Report::Lexicon::POT objects which contain the tables for $domain.</dd>
</dl> <h3>Processors</h3>
<dl> 
<dt>$obj-&gt;<b>cleanup</b>(%options)</dt> 
<dd>Remove all references.  <pre> -Option--Default
  keep    []
    </pre> </dd>
</dl> <dl> 
<dt>keep =&gt; HASH|ARRAY</dt> 
<dd>Keep the information about these filename, either specified as ARRAY of names, or a HASH where the keys are the named.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>process</b>($filename, %options)</dt> 
<dd>Update the domains mentioned in the $filename. All text-domains defined in the file will get updated automatically, but should not written before all files are processed. <p>Returned is the number of messages found in this particular file.</p> </dd> 
<dt>$obj-&gt;<b>showStats</b>( [$domains] )</dt> 
<dd>Show a status about the DOMAIN (by default all domains). At least mode verbose is required to see this. <p>The statistics are sent to (Log::Report) dispatchers which accept notice and info. This could be syslog. When you have no explicit dispatchers in your program, the level of detail get controlled by the 'mode':</p>  <pre>  use Log::Report mode =&gt; 'DEBUG';  # or 'VERBOSE'
    </pre> </dd> 
<dt>$obj-&gt;<b>store</b>( $domain, $filename, $linenr, $context, $msg, [$msg_plural] )</dt> 
<dd>Register the existence of a ($msg, $msg_plural) in all POTs of the $domain.</dd> 
<dt>$obj-&gt;<b>write</b>( [$domain], %options )</dt> 
<dd>Update the information of the files related to $domain, by default all processed DOMAINS. <p>All information known about the written $domain is removed from the cache. The %options are passed to the write() of the specific lexicon manager.</p> </dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Fault: cannot create lexicon directory $dir: $!</dt> 
<dd>Cast by new()</dd> 
<dt>Error: extractions require an explicit lexicon directory</dt> 
<dd>Cast by new()</dd> 
<dt>Error: no context tags allowed in plural `$msgid'</dt> 
<dd>Cast by store()</dd> 
<dt>Info: starting new textdomain $domain, template in $filename</dt> 
<dd>Cast by write()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
