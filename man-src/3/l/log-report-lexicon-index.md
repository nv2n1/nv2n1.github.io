---
title: "Log::Report::Lexicon::Index(3)"
name: "log-report-lexicon-index"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-lexicon-index/"
description: "Log::Report::Lexicon::Index – search through available translation files"
---

<p>Log::Report::Lexicon::Index – search through available translation files</p> <h2>SYNOPSIS</h2>
<pre><code>  my $index = Log::Report::Lexicon::Index-&gt;new($directory);
  my $fn    = $index-&gt;find('my-domain', 'nl_NL.utf-8');</code></pre><h2>DESCRIPTION</h2>
<p>This module handles the lookup of translation files for a whole directory tree. It is lazy loading, which means that it will only build the search tree when addressed, not when the object is created.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>($directory, %options)</dt> 
<dd>Create an index for a certain directory. If the directory does not exist or is empty, then the object will still be created. <p>All files the $directory tree which are recognized as an translation table format which is understood will be listed. Momentarily, those are:</p> </dd>
</dl> <dl> 
<dt>. files with extension &quot;po&quot;, see Log::Report::Lexicon::POTcompact</dt> 
 
<dt>. [0.993] files with extension &quot;mo&quot;, see Log::Report::Lexicon::MOTcompact</dt> 

</dl> <p>[0.99] Files which are in directories which start with a dot (hidden directories) and files which start with a dot (hidden files) are skipped.</p> <h3>Accessors</h3>
<dl> 
<dt>$obj-&gt;<b>directory</b>()</dt> 
<dd>Returns the directory name.</dd>
</dl> <h3>Search</h3>
<dl> 
<dt>$obj-&gt;<b>addFile</b>( $basename, [$absolute] )</dt> 
<dd>Add a certain file to the index. This method returns the $absolute path to that file, which must be used to access it. When not explicitly specified, the $absolute path will be calculated.</dd> 
<dt>$obj-&gt;<b>find</b>($textdomain, $locale)</dt> 
<dd>Lookup the best translation table, according to the rules described in chapter &quot;DETAILS&quot;, below. <p>Returned is a filename, or &quot;undef&quot; if nothing is defined for the $locale (there is no default on this level).</p> </dd> 
<dt>$obj-&gt;<b>index</b>()</dt> 
<dd>For internal use only. Force the creation of the index (if not already done). Returns a hash with key-value pairs, where the key is the lower-cased version of the filename, and the value the case-sensitive version of the filename.</dd> 
<dt>$obj-&gt;<b>list</b>( $domain, [$extension] )</dt> 
<dd>Returned is a list of filenames which is used to update the list of MSGIDs when source files have changed. All translation files which belong to a certain $domain are listed. <p>The $extension filter can be used to reduce the filenames further, for instance to select only &quot;po&quot;, &quot;mo&quot; or &quot;gmo&quot; files, and ignore readme's. Use an string, without dot and interpreted case-insensitive, or a regular expression.</p> <p>» example:</p>  <pre>  my @l = $index-&gt;list('my-domain');
  my @l = $index-&gt;list('my-domain', 'po');
  my @l = $index-&gt;list('my-domain', qr/^readme/i);
    </pre> </dd>
</dl> <h2>DETAILS</h2>
<p>It's always complicated to find the lexicon files, because the perl package can be installed on any weird operating system. Therefore, you may need to specify the lexicon directory or alternative directories explicitly. However, you may also choose to install the lexicon files in between the perl modules.</p> <h3>merge lexicon files with perl modules</h3>
<p>By default, the filename which contains the package which contains the textdomain's translator configuration is taken (that can be only one) and changed into a directory name. The path is then extended with &quot;messages&quot; to form the root of the lexicon: the top of the index. After this, the locale indication, the lc-category (usually LC_MESSAGES), and the &quot;textdomain&quot; followed by &quot;.po&quot; are added. This is exactly as <a href="/docs/linux/man/1-gettext/">gettext</a>(1) does, but then using the PO text file instead of the MO binary file.</p>
<p>» Example: lexicon in module tree</p>
<p>My module is named &quot;Some::Module&quot; and installed in some of perl's directories, say &quot;~perl5.8.8&quot;. The module is defining textdomain &quot;my-domain&quot;. The translation is made into &quot;nl-NL.utf-8&quot; (locale for Dutch spoken in The Netherlands, utf-8 encoded text file).</p>
<p>The default location for the translation table is under <br/> ~perl5.8.8/Some/Module/messages/</p>
<p>for instance <br/> ~perl5.8.8/Some/Module/messages/nl-NL.utf-8/LC_MESSAGES/my-domain.po</p>
<p>There are alternatives, as described in Log::Report::Lexicon::Index, for instance <br/> ~perl5.8.8/Some/Module/messages/my-domain/nl-NL.utf-8.po <br/> ~perl5.8.8/Some/Module/messages/my-domain/nl.po</p> <h3>Locale search</h3>
<p>The exact gettext defined format of the locale is <br/> language[_territory[.codeset]][@modifier] The modifier will be used in above directory search, but only if provided explicitly.</p>
<p>The manual &quot;info gettext&quot; determines the rules. During the search, components of the locale get stripped, in the following order:</p>
<dl> 
<dt>1. codeset</dt> 
 
<dt>2. normalized codeset</dt> 
 
<dt>3. territory</dt> 
 
<dt>4. modifier</dt> 

</dl>
<p>The normalized codeset (character-set name) is derived by</p>
<dl> 
<dt>1. Remove all characters beside numbers and letters.</dt> 
 
<dt>2. Fold letters to lowercase.</dt> 
 
<dt>3. If the same only contains digits prepend the string &quot;iso&quot;.</dt> 

</dl>
<p>To speed-up the search for the right table, the full directory tree will be indexed only once when needed the first time. The content of all defined lexicon directories will get merged into one tree.</p> <h3>Example</h3>
<p>My module is named &quot;Some::Module&quot; and installed in some of perl's directories, say &quot;~perl5&quot;. The module is defining textdomain &quot;my-domain&quot;. The translation is made into &quot;nl-NL.utf-8&quot; (locale for Dutch spoken in The Netherlands, utf-8 encoded text file).</p>
<p>The translation table is taken from the first existing of these files: <br/> nl-NL.utf-8/LC_MESSAGES/my-domain.po <br/> nl-NL.utf-8/LC_MESSAGES/my-domain.po <br/> nl-NL.utf8/LC_MESSAGES/my-domain.po <br/> nl-NL/LC_MESSAGES/my-domain.po <br/> nl/LC_MESSAGES/my-domain.po</p>
<p>Then, attempts are made which are not compatible with gettext. The advantage is that the directory structure is much simpler. The idea is that each domain has its own locale installation directory, instead of everything merged in one place, what gettext presumes.</p>
<p>In order of attempts: <br/> nl-NL.utf-8/my-domain.po <br/> nl-NL.utf8/my-domain.po <br/> nl-NL/my-domain.po <br/> nl/my-domain.po <br/> my-domain/nl-NL.utf8.po <br/> my-domain/nl-NL.po <br/> my-domain/nl.po</p>
<p>Filenames may get mutulated by the platform (which we will try to hide from you [please help improve this]), and are treated case-INsensitive!</p> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
