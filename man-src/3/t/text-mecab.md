---
title: "Text::MeCab(3)"
name: "text-mecab"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-mecab/"
description: "Text::MeCab – Alternate Interface To libmecab"
---

<p>Text::MeCab – Alternate Interface To libmecab</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::MeCab;
  my $mecab = Text::MeCab-&gt;new({
    rcfile             =&gt; $rcfile,
    dicdir             =&gt; $dicdir,
    userdic            =&gt; $userdic,
    lattice_level      =&gt; $lattice_level,
    all_morphs         =&gt; $all_morphs,
    output_format_type =&gt; $output_format_type,
    partial            =&gt; $partial,
    node_format        =&gt; $node_format,
    unk_format         =&gt; $unk_format,
    bos_format         =&gt; $bos_format,
    eos_format         =&gt; $eos_format,
    input_buffer_size  =&gt; $input_buffer_size,
    allocate_sentence  =&gt; $allocate_sentence,
    nbest              =&gt; $nbest,
    theta              =&gt; $theta,
  });
  for (my $node = $mecab-&gt;parse($text); $node; $node = $node-&gt;next) {
     # See perdoc for Text::MeCab::Node for list of methods
     print $node-&gt;surface, "\n";
  }
  # use constants
  use Text::MeCab qw(:all);
  use Text::MeCab qw(MECAB_NOR_NODE);
  # check what mecab version we compiled against?
  print "Compiled with ", &amp;Text::MeCab::MECAB_VERSION, "\n";</code></pre><h2>DESCRIPTION</h2>
<p>libmecab (http://mecab.sourceforge.ne.jp) already has a perl interface built with it, so why a new module? I just feel that while a subtle difference, making the perl interface through a tied hash is just... weird.</p>
<p>So Text::MeCab gives you a more natural, Perl-ish way to access libmecab!</p>
<p>WARNING: Version 0.20015 has only been tested against libmecab 0.99.</p> <h2>INSTALLATION</h2>
<p>You need to have mecab already installed. You also need a dictionary, such as ipadic.</p>
<p>Because we want to work with UTF-8 internally, we need to know what your dictionary's charset is. You need to tell our probe script (which gets invoked by Makefile.PL) interactively asks you this. If you want to specify it from elsewhere, you need to specify via environment variable:</p>

<pre>    PERL_TEXT_MECAB_ENCODING=utf-8 perl Makefile.PL
    # or, say, you're using cpanm
    PERL_TEXT_MECAB_ENCODING=utf-8 cpanm Text::MeCab
</pre>
<p>If you want to build Text::MeCab with debugging info, specify it on the command line to Makefile.PL:</p>

<pre>    perl Makefile.PL --debugging
</pre> <h2>Text::MeCab AND FORMATS</h2>
<p>mecab allows users to specify an output format, via --*-format options. These are respected ONLY if you use the <b>format()</b> method:</p>

<pre>  my $mecab = Text::MeCab-&gt;new({
    output_format_type =&gt; &quot;user&quot;,
    node_format =&gt; &quot;%m %pn&quot;
  });
  for(my $node = $mecab-&gt;parse($text); $node; $node = $node-&gt;next) {
    print $node-&gt;format($mecab);
  }
</pre>
<p>Note that you also need to set the output_format_type parameter as well.</p> <h2>Text::MeCab AND SCOPING</h2>
<p>[NOTE: The memory management issue has been changed since 0.09]</p>
<p>libmecab's default behavior is such that when you analyze a text and get a node back, that node is tied to the mecab &quot;tagger&quot; object that performed the analysis. Therefore, when that tagger is destroyed via <b>mecab_destroy()</b>, all nodes that are associated to it are freed as well.</p>
<p>Text::MeCab defaults to the same behavior, so the following won't work:</p>

<pre>  sub get_mecab_node {
     my $mecab = Text::MeCab-&gt;new;
     my $node  = $mecab-&gt;parse($_[0]);
     return $node;
  }
  my $node = get_mecab_node($text);
</pre>
<p>By the time <b>get_mecab_node()</b> returns, the Text::MeCab object is DESTROY'ed, and so is $node (actually, the object exists, but it will complain when you try to access the node's internals, because the C struct that was there has already been freed).</p>
<p>In such cases, use the <b>dclone()</b> method. This will copy the *entire* node structure and create a new Text::MeCab::Node::Cloned instance.</p>

<pre>  sub get_mecab_node {
     my $mecab = Text::MeCab-&gt;new;
     my $node  = $mecab-&gt;parse($_[0]);
     return $node-&gt;dclone();
  }
</pre>
<p>The returned Text::MeCab::Node::Cloned object is exactly the same as Text::MeCab::Node object on the surface. It just uses a different but very similar C struct underneath. It is blessed into a different namespace only because we need to use a different memory management strategy.</p>
<p>Do be aware of the memory issue. You WILL use up twice as much memory.</p>
<p>Also please note that if you try the first example, accessing the node *WILL* result in a segfault. This is *NOT* a bug: it's a feature :) While it is possible to control the memory management such that accessing a field in a node that has already expired results in a legal <b>croak()</b>, we do not go to the length to ensure this, because it will result in a performance penalty.</p>
<p>Just remember that unless you <b>dclone()</b> a node, then you are NOT allowed to access it when the original tagger goes out scope:</p>

<pre>   {
       my $mecab = Text::MeCab-&gt;new;
       $node = $mecab-&gt;parse(...);
   }
   $node-&gt;surface; # segfault!!!!
</pre>
<p>Always remember to <b>dclone()</b> before doing this!</p> <h2>PERFORMANCE</h2>
<p>Belows is the result of running tools/benchmark.pl on my PowerBook:</p>

<pre>  daisuke@beefcake Text-MeCab$ perl tools/benchmark.pl 
               Rate      mecab text_mecab
  mecab      5.53/s         --       -63%
  text_mecab 14.9/s       170%         --
</pre> <h2>METHODS</h2> <h3>new HASHREF | LIST</h3>
<p>Creates a new Text::MeCab instance.</p>
<p>You can either specify a hashref and use named parameters, or you can use the exact command line arguments that the mecab command accepts.</p>
<p>Below is the list of accepted named options. See the man page for mecab for details about each option.</p>
<dl> 
<dt><b>rcfile</b></dt> 
 
<dt><b>dicdir</b></dt> 
 
<dt><b>lattice_level</b></dt> 
 
<dt><b>all_morphs</b></dt> 
 
<dt><b>output_format_type</b></dt> 
 
<dt><b>partial</b> t =item <b>node_format</b></dt> 
 
<dt><b>unk_format</b></dt> 
 
<dt><b>bos_format</b></dt> 
 
<dt><b>eos_format</b></dt> 
 
<dt><b>input_buffer_size</b></dt> 
 
<dt><b>allocate_sentence</b></dt> 
 
<dt><b>nbest</b></dt> 
 
<dt><b>theta</b></dt> 

</dl> <h3>$node = $tagger-&gt;parse(SCALAR)</h3>
<p>Parses the given text via mecab, and returns a Text::MeCab::Node object.</p> <h3>$version = <b>Text::MeCab::version()</b></h3>
<p>The version number, as returned by libmecab's <b>mecab_version()</b>;</p> <h3>CONSTANTS</h3>
<dl> 
<dt>ENCODING</dt> 
<dd> <pre>  my $encoding = Text::MeCab::ENCODING
    </pre> <p>Returns the encoding of the underlying mecab library that was detected at compile time.</p> </dd> 
<dt>MECAB_VERSION</dt> 
<dd>The version number, same as <b>Text::MeCab::version()</b></dd> 
<dt>MECAB_TARGET_VERSION</dt> 
<dd>The version number detected at compile time of Text::MeCab.</dd> 
<dt>MECAB_TARGET_MAJOR_VERSION</dt> 
<dd>The version number detected at compile time of Text::MeCab.</dd> 
<dt>MECAB_TARGET_MINOR_VERSION</dt> 
<dd>The version number detected at compile time of Text::MeCab.</dd> 
<dt>MECAB_CONFIG</dt> 
<dd>Path to mecab-config, if available.</dd> 
<dt>MECAB_NOR_NODE</dt> 
 
<dt>MECAB_UNK_NODE</dt> 
 
<dt>MECAB_BOS_NODE</dt> 
 
<dt>MECAB_EOS_NODE</dt> 
 
<dt>MECAB_EON_NODE</dt> 
 
<dt>MECAB_SYS_DIC</dt> 
 
<dt>MECAB_USR_DIC</dt> 
 
<dt>MECAB_UNK_DIC</dt> 
 
<dt>MECAB_ONE_BEST</dt> 
 
<dt>MECAB_NBEST</dt> 
 
<dt>MECAB_PARTIAL</dt> 
 
<dt>MECAB_MARGINAL_PROB</dt> 
 
<dt>MECAB_ALTERNATIVE</dt> 
 
<dt>MECAB_ALL_MORPHS</dt> 
 
<dt>MECAB_ALLOCATE_SENTENCE</dt> 

</dl> <h2>SEE ALSO</h2>
<p>http://mecab.sourceforge.ne.jp</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See http://www.perl.com/perl/misc/Artistic.html</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2006-2011 Daisuke Maki &lt;daisuke@endeworks.jp&gt; All rights reserved.</p>
