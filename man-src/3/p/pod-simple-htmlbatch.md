---
title: "Pod::Simple::HTMLBatch(3)"
name: "pod-simple-htmlbatch"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-simple-htmlbatch/"
description: "Pod::Simple::HTMLBatch – convert several Pod files to several HTML files"
---

<p>Pod::Simple::HTMLBatch – convert several Pod files to several HTML files</p> <h2>SYNOPSIS</h2>
<pre><code>  perl -MPod::Simple::HTMLBatch -e 'Pod::Simple::HTMLBatch::go' in out</code></pre><h2>DESCRIPTION</h2>
<p>This module is used for running batch-conversions of a lot of HTML documents</p>
<p>This class is NOT a subclass of Pod::Simple::HTML (nor of bad old Pod::Html) -- although it uses Pod::Simple::HTML for doing the conversion of each document.</p>
<p>The normal use of this class is like so:</p>

<pre>  use Pod::Simple::HTMLBatch;
  my $batchconv = Pod::Simple::HTMLBatch-&gt;new;
  $batchconv-&gt;some_option( some_value );
  $batchconv-&gt;some_other_option( some_other_value );
  $batchconv-&gt;batch_convert( \@search_dirs, $output_dir );
</pre> <h3>FROM THE COMMAND LINE</h3>
<p>Note that this class also provides (but does not export) the function Pod::Simple::HTMLBatch::go. This is basically just a shortcut for &quot;Pod::Simple::HTMLBatch-&gt;batch_convert(@ARGV)&quot;. It's meant to be handy for calling from the command line.</p>
<p>However, the shortcut requires that you specify exactly two command-line arguments, &quot;indirs&quot; and &quot;outdir&quot;.</p>
<p>Example:</p>

<pre>  % mkdir out_html
  % perl -MPod::Simple::HTMLBatch -e Pod::Simple::HTMLBatch::go @INC out_html
      (to convert the pod from Perl's @INC
       files under the directory ./out_html)
</pre>
<p>(Note that the command line there contains a literal atsign-I-N-C. This is handled as a special case by batch_convert, in order to save you having to enter the odd-looking &quot;&quot; as the first command-line parameter when you mean &quot;just use whatever's in @INC&quot;.)</p>
<p>Example:</p>

<pre>  % mkdir ../seekrut
  % chmod og-rx ../seekrut
  % perl -MPod::Simple::HTMLBatch -e Pod::Simple::HTMLBatch::go . ../seekrut
      (to convert the pod under the current dir into HTML
       files under the directory ./seekrut)
</pre>
<p>Example:</p>

<pre>  % perl -MPod::Simple::HTMLBatch -e Pod::Simple::HTMLBatch::go happydocs .
      (to convert all pod from happydocs into the current directory)
</pre> <h2>MAIN METHODS</h2>
<dl> 
<dt>$batchconv = Pod::Simple::HTMLBatch-&gt;new;</dt> 
<dd>This creates a new batch converter. The method doesn't take parameters. To change the converter's attributes, use the &quot;ACCESSOR METHODS&quot;&quot; in &quot; below.</dd> 
<dt>$batchconv-&gt;batch_convert( <i>indirs</i>, <i>outdir</i> );</dt> 
<dd>This searches the directories given in <i>indirs</i> and writes HTML files for each of these to a corresponding directory in <i>outdir</i>. The directory <i>outdir</i> must exist.</dd> 
<dt>$batchconv-&gt;batch_convert( undef , ...);</dt> 
 
<dt>$batchconv-&gt;batch_convert( q{@INC}, ...);</dt> 
<dd>These two values for <i>indirs</i> specify that the normal Perl @INC</dd> 
<dt>$batchconv-&gt;batch_convert( \@dirs , ...);</dt> 
<dd>This specifies that the input directories are the items in the arrayref &quot;\@dirs&quot;.</dd> 
<dt>$batchconv-&gt;batch_convert( &quot;somedir&quot; , ...);</dt> 
<dd>This specifies that the director &quot;somedir&quot; is the input. (This can be an absolute or relative path, it doesn't matter.) <p>A common value you might want would be just &quot;.&quot; for the current directory:</p>  <pre>     $batchconv-&gt;batch_convert( &quot;.&quot; , ...);
    </pre> </dd> 
<dt>$batchconv-&gt;batch_convert( 'somedir:someother:also' , ...);</dt> 
<dd>This specifies that you want the dirs &quot;somedir&quot;, &quot;someother&quot;, and &quot;also&quot; scanned, just as if you'd passed the arrayref &quot;[qw( somedir someother also)]&quot;. Note that a &quot;:&quot;-separator is normal under Unix, but Under MSWin, you'll need 'somedir;someother;also' instead, since the pathsep on MSWin is &quot;;&quot; instead of &quot;:&quot;. (And <i>that</i> is because &quot;:&quot; often comes up in paths, like &quot;c:/perl/lib&quot;.) <p>(Exactly what separator character should be used, is gotten from $Config::Config{'path_sep'}, via the Config module.)</p> </dd> 
<dt>$batchconv-&gt;batch_convert( ... , undef );</dt> 
<dd>This specifies that you want the HTML output to go into the current directory. <p>(Note that a missing or undefined value means a different thing in the first slot than in the second. That's so that batch_convert() with no arguments (or undef arguments) means &quot;go from @INC, into the current directory.)</p> </dd> 
<dt>$batchconv-&gt;batch_convert( ... , 'somedir' );</dt> 
<dd>This specifies that you want the HTML output to go into the directory 'somedir'. (This can be an absolute or relative path, it doesn't matter.)</dd>
</dl>
<p>Note that you can also call &quot;batch_convert&quot; as a class method, like so:</p>

<pre>  Pod::Simple::HTMLBatch-&gt;batch_convert( ... );
</pre>
<p>That is just short for this:</p>

<pre>  Pod::Simple::HTMLBatch-&gt; new-&gt; batch_convert(...);
</pre>
<p>That is, it runs a conversion with default options, for whatever inputdirs and output dir you specify.</p> <h3>ACCESSOR METHODS</h3>
<p>The following are all accessor methods -- that is, they don't do anything on their own, but just alter the contents of the conversion object, which comprises the options for this particular batch conversion.</p>
<p>We show the &quot;put&quot; form of the accessors below (i.e., the syntax you use for setting the accessor to a specific value). But you can also call each method with no parameters to get its current value. For example, &quot;$self-&gt;contents_file()&quot; returns the current value of the contents_file attribute.</p>
<dl> 
<dt>$batchconv-&gt;verbose( <i>nonnegative_integer</i> );</dt> 
<dd>This controls how verbose to be during batch conversion, as far as notes to STDOUT (or whatever is &quot;select&quot;'d) about how the conversion is going. If 0, no progress information is printed. If 1 (the default value), some progress information is printed. Higher values print more information.</dd> 
<dt>$batchconv-&gt;index( <i>true-or-false</i> );</dt> 
<dd>This controls whether or not each HTML page is liable to have a little table of contents at the top (which we call an &quot;index&quot; for historical reasons). This is true by default.</dd> 
<dt>$batchconv-&gt;contents_file( <i>filename</i> );</dt> 
<dd>If set, should be the name of a file (in the output directory) to write the HTML index to. The default value is &quot;index.html&quot;. If you set this to a false value, no contents file will be written.</dd> 
<dt>$batchconv-&gt;contents_page_start( <i>HTML_string</i> );</dt> 
<dd>This specifies what string should be put at the beginning of the contents page. The default is a string more or less like this:  <pre>  &lt;html&gt;
  &lt;head&gt;&lt;title&gt;Perl Documentation&lt;/title&gt;&lt;/head&gt;
  &lt;body class='contentspage'&gt;
  &lt;h1&gt;Perl Documentation&lt;/h1&gt;
    </pre> </dd> 
<dt>$batchconv-&gt;contents_page_end( <i>HTML_string</i> );</dt> 
<dd>This specifies what string should be put at the end of the contents page. The default is a string more or less like this:  <pre>  &lt;p class='contentsfooty'&gt;Generated by
  Pod::Simple::HTMLBatch v3.01 under Perl v5.008
  &lt;br &gt;At Fri May 14 22:26:42 2004 GMT,
  which is Fri May 14 14:26:42 2004 local time.&lt;/p&gt;
    </pre> </dd> 
<dt>$batchconv-&gt;add_css( $url );</dt> 
<dd>TODO</dd> 
<dt>$batchconv-&gt;add_javascript( $url );</dt> 
<dd>TODO</dd> 
<dt>$batchconv-&gt;css_flurry( <i>true-or-false</i> );</dt> 
<dd>If true (the default value), we autogenerate some CSS files in the output directory, and set our HTML files to use those. TODO: continue</dd> 
<dt>$batchconv-&gt;javascript_flurry( <i>true-or-false</i> );</dt> 
<dd>If true (the default value), we autogenerate a JavaScript in the output directory, and set our HTML files to use it. Currently, the JavaScript is used only to get the browser to remember what stylesheet it prefers. TODO: continue</dd> 
<dt>$batchconv-&gt;no_contents_links( <i>true-or-false</i> );</dt> 
<dd>TODO</dd> 
<dt>$batchconv-&gt;html_render_class( <i>classname</i> );</dt> 
<dd>This sets what class is used for rendering the files. The default is &quot;Pod::Simple::HTML&quot;. If you set it to something else, it should probably be a subclass of Pod::Simple::HTML, and you should &quot;require&quot; or &quot;use&quot; that class so that's it's loaded before Pod::Simple::HTMLBatch tries loading it.</dd> 
<dt>$batchconv-&gt;search_class( <i>classname</i> );</dt> 
<dd>This sets what class is used for searching for the files. The default is &quot;Pod::Simple::Search&quot;. If you set it to something else, it should probably be a subclass of Pod::Simple::Search, and you should &quot;require&quot; or &quot;use&quot; that class so that's it's loaded before Pod::Simple::HTMLBatch tries loading it.</dd>
</dl> <h2>NOTES ON CUSTOMIZATION</h2>
<p>TODO</p>

<pre>  call add_css($someurl) to add stylesheet as alternate
  call add_css($someurl,1) to add as primary stylesheet
  call add_javascript
  subclass Pod::Simple::HTML and set $batchconv-&gt;html_render_class to
    that classname
  and maybe override
    $page-&gt;batch_mode_page_object_init($self, $module, $infile, $outfile, $depth)
  or maybe override
    $batchconv-&gt;batch_mode_page_object_init($page, $module, $infile, $outfile, $depth)
  subclass Pod::Simple::Search and set $batchconv-&gt;search_class to
    that classname
</pre> <h2>SEE ALSO</h2>
<p>Pod::Simple, Pod::Simple::HTMLBatch, perlpod, perlpodspec</p> <h2>SUPPORT</h2>
<p>Questions or discussion about POD and Pod::Simple should be sent to the pod-people@perl.org mail list. Send an empty email to pod-people-subscribe@perl.org to subscribe.</p>
<p>This module is managed in an open GitHub repository, &lt;https://github.com/perl-pod/pod-simple/&gt;. Feel free to fork and contribute, or to clone &lt;https://github.com/perl-pod/pod-simple.git&gt; and send patches!</p>
<p>Patches against Pod::Simple are welcome. Please send bug reports to &lt;bug-pod-simple@rt.cpan.org&gt;.</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2002 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p> <h2>AUTHOR</h2>
<p>Pod::Simple was created by Sean M. Burke &lt;sburke@cpan.org&gt;. But don't bother him, he's retired.</p>
<p>Pod::Simple is maintained by:</p>
<ul> <li>Allison Randal &quot;allison@perl.org&quot;</li> <li>Hans Dieter Pearcey &quot;hdp@cpan.org&quot;</li> <li>David E. Wheeler &quot;dwheeler@cpan.org&quot;</li>
</ul>
