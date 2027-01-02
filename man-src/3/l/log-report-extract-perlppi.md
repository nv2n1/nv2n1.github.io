---
title: "Log::Report::Extract::PerlPPI(3)"
name: "log-report-extract-perlppi"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-extract-perlppi/"
description: "Log::Report::Extract::PerlPPI – Collect translatable strings from Perl using PPI"
---

<p>Log::Report::Extract::PerlPPI – Collect translatable strings from Perl using PPI</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Extract::PerlPPI
   is a Log::Report::Extract
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $ppi = Log::Report::Extract::PerlPPI-&gt;new(
    lexicon =&gt; '/usr/share/locale',
  );
  $ppi-&gt;process('lib/My/Pkg.pm');  # call for each .pm file
  $ppi-&gt;showStats;                 # optional
  $ppi-&gt;write;
  # See script  xgettext-perl
  bin/xgettext-perl -p $lexdir @source_dirs</code></pre><h2>DESCRIPTION</h2>
<p>This module helps maintaining the POT files, updating the list of message-ids which are kept in them. After initiation, the <b>process()</b> method needs to be called with all files which changed since last processing and the existing PO files will get updated accordingly.</p>
<p>If no translations exist yet, one &quot;$lexicon/$domain.po&quot; file will be created. If you want to start a translation, copy &quot;$lexicon/$domain.po&quot; to &quot;$lexicon/$domain/$lang.po&quot; and edit that file. You may use &quot;poedit&quot; to edit po-files. There are many smart translation management applications which can hand po-files, for instance Pootle and Weblate.</p>
<p>Do not forget to add the new po-file to your distribution (MANIFEST)</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Extract.</p> <h3>The extraction process</h3>
<p>All pm-files need to be processed in one go: no incremental processing!</p>
<p>The Perl source is parsed using PPI, which does understand Perl syntax quite well, but does not support all features.</p>
<p>Automatically, the textdomain of the translations is discovered, as first parameter of &quot;use Log::Report&quot;. You may switch textdomain inside one pm-file.</p>
<p>When all files have been processed, during the <b>write()</b>, all existing po-files for all discovered textdomains will get updated. Not only the &quot;$lexicon/$domain.po&quot; template, but also all &quot;$lexicon/$domain/$lang.po&quot; will be replaced. When a msgid has disappeared, existing translations will get disabled, not removed. New msgids will be added and flagged &quot;fuzzy&quot;.</p>
<p><i>What is extracted?</i></p>
<p>This script will extract the msgids used in &quot;__()&quot;, &quot;__x()&quot;, &quot;__xn()&quot;, and &quot;__n()&quot; (implemented by Log::Report) For instance</p>

<pre>  __x&quot;msgid&quot;, @more
  __x'msgid', @more  &lt;--- no!  syntax error!
  __x(&quot;msgid&quot;, @more)
  __x('msgid', @more)
  __x(msgid =&gt; @more)
</pre>
<p>Besides, there are some helpers which are no-ops in the code, only to fill the po-tables: &quot;N__()&quot;, &quot;N__n()&quot;, &quot;N__()&quot;</p>
<p><i>What is not extracted?</i></p>
<p><b>Not</b> extracted are the usage of anything above, where the first parameter is not a simple string. Not extracted are</p>

<pre>  __x($format, @more)
  __x$format, @more
  __x(+$format, _domain =&gt; 'other domain', @more)
  __x($first.$second, @more)
</pre>
<p>In these cases, you have to use &quot;N__()&quot; functions to declare the possible values of $format.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Extract.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Extract.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Log::Report::Extract</dd>
</dl> <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in Log::Report::Extract.</p>
<dl> 
<dt>$obj-&gt;<b>addPot</b>($domain, $pot, %options)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>domains</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>index</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>pots</b>($domain)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd>
</dl> <h3>Processors</h3>
<p>Extends &quot;Processors&quot; in Log::Report::Extract.</p>
<dl> 
<dt>$obj-&gt;<b>cleanup</b>(%options)</dt> 
<dd>Inherited, see &quot;Processors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>process</b>($filename, %options)</dt> 
<dd>Update the domains mentioned in the $filename. All textdomains defined in the file will get updated automatically, but not written before all files where processed. Improves base, see &quot;Processors&quot; in Log::Report::Extract  <pre> -Option --Default
  charset  'iso-8859-1'
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; $charset</dt> 
<dd>PPI v1.284 still does not support unicode by itself, so you need to help it by specifying the character-set which is used in the file.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>showStats</b>( [$domains] )</dt> 
<dd>Inherited, see &quot;Processors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>store</b>( $domain, $filename, $linenr, $context, $msg, [$msg_plural] )</dt> 
<dd>Inherited, see &quot;Processors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>write</b>( [$domain], %options )</dt> 
<dd>Inherited, see &quot;Processors&quot; in Log::Report::Extract</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Fault: cannot create lexicon directory $dir: $!</dt> 
<dd>Cast by new()</dd> 
<dt>Fault: cannot read perl from file $filename: $!</dt> 
<dd>Cast by process()</dd> 
<dt>Error: count missing in $function in line $line</dt> 
<dd>Cast by process()</dd> 
<dt>Error: extractions require an explicit lexicon directory</dt> 
<dd>Cast by new()</dd> 
<dt>Info: no Perl in file $filename</dt> 
<dd>Cast by process()</dd> 
<dt>Error: no context tags allowed in plural `$msgid'</dt> 
<dd>Cast by store()</dd> 
<dt>Info: processing file $fn in $charset</dt> 
<dd>Cast by process()</dd> 
<dt>Info: starting new textdomain $domain, template in $filename</dt> 
<dd>Cast by write()</dd> 
<dt>Error: string is incorrect at line $line: $error</dt> 
<dd>Cast by process()</dd> 
<dt>Warning: use double quotes not single, in $string on $file line $line</dt> 
<dd>Cast by process()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
