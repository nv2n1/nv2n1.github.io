---
title: "Pod::LaTeX(3)"
name: "pod-latex"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-latex/"
description: "Pod::LaTeX – Convert Pod data to formatted Latex"
---

<p>Pod::LaTeX – Convert Pod data to formatted Latex</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::LaTeX;
  my $parser = Pod::LaTeX-&gt;new ( );
  $parser-&gt;parse_from_filehandle;
  $parser-&gt;parse_from_file ('file.pod', 'file.tex');</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Pod::LaTeX&quot; is a module to convert documentation in the Pod format into Latex. The <b>pod2latex</b> command uses this module for translation.</p>
<p>&quot;Pod::LaTeX&quot; is a derived class from Pod::Select.</p> <h2>OBJECT METHODS</h2>
<p>The following methods are provided in this module. Methods inherited from &quot;Pod::Select&quot; are not described in the public interface.</p> <h3>Data Accessors</h3>
<p>The following methods are provided for accessing instance data. These methods should be used for accessing configuration parameters rather than assuming the object is a hash.</p>
<p>Default values can be supplied by using these names as keys to a hash of arguments when using the &quot;new()&quot; constructor.</p>
<dl> 
<dt><b>AddPreamble</b></dt> 
<dd>Logical to control whether a &quot;latex&quot; preamble is to be written. If true, a valid &quot;latex&quot; preamble is written before the pod data is written. This is similar to:  <pre>  \documentclass{article}
  \usepackage[T1]{fontenc}
  \usepackage{textcomp}
  \begin{document}
    </pre> <p>but will be more complicated if table of contents and indexing are required. Can be used to set or retrieve the current value.</p>  <pre>  $add = $parser-&gt;AddPreamble();
  $parser-&gt;AddPreamble(1);
    </pre> <p>If used in conjunction with &quot;AddPostamble&quot; a full latex document will be written that could be immediately processed by &quot;latex&quot;.</p> <p>For some pod escapes it may be necessary to include the amsmath package. This is not yet added to the preamble automatically.</p> </dd> 
<dt><b>AddPostamble</b></dt> 
<dd>Logical to control whether a standard &quot;latex&quot; ending is written to the output file after the document has been processed. In its simplest form this is simply:  <pre>  \end{document}
    </pre> <p>but can be more complicated if a index is required. Can be used to set or retrieve the current value.</p>  <pre>  $add = $parser-&gt;AddPostamble();
  $parser-&gt;AddPostamble(1);
    </pre> <p>If used in conjunction with &quot;AddPreaamble&quot; a full latex document will be written that could be immediately processed by &quot;latex&quot;.</p> </dd> 
<dt><b>Head1Level</b></dt> 
<dd>The &quot;latex&quot; sectioning level that should be used to correspond to a pod &quot;=head1&quot; directive. This can be used, for example, to turn a &quot;=head1&quot; into a &quot;latex&quot; &quot;subsection&quot;. This should hold a number corresponding to the required position in an array containing the following elements:  <pre> [0] chapter
 [1] section
 [2] subsection
 [3] subsubsection
 [4] paragraph
 [5] subparagraph
    </pre> <p>Can be used to set or retrieve the current value:</p>  <pre>  $parser-&gt;Head1Level(2);
  $sect = $parser-&gt;Head1Level;
    </pre> <p>Setting this number too high can result in sections that may not be reproducible in the expected way. For example, setting this to 4 would imply that &quot;=head3&quot; do not have a corresponding &quot;latex&quot; section (&quot;=head1&quot; would correspond to a &quot;paragraph&quot;).</p> <p>A check is made to ensure that the supplied value is an integer in the range 0 to 5.</p> <p>Default is for a value of 1 (i.e. a &quot;section&quot;).</p> </dd> 
<dt><b>Label</b></dt> 
<dd>This is the label that is prefixed to all &quot;latex&quot; label and index entries to make them unique. In general, pods have similarly titled sections (NAME, DESCRIPTION etc) and a &quot;latex&quot; label will be multiply defined if more than one pod document is to be included in a single &quot;latex&quot; file. To overcome this, this label is prefixed to a label whenever a label is required (joined with an underscore) or to an index entry (joined by an exclamation mark which is the normal index separator). For example, &quot;\label{text}&quot; becomes &quot;\label{Label_text}&quot;. <p>Can be used to set or retrieve the current value:</p>  <pre>  $label = $parser-&gt;Label;
  $parser-&gt;Label($label);
    </pre> <p>This label is only used if &quot;UniqueLabels&quot; is true. Its value is set automatically from the &quot;NAME&quot; field if &quot;ReplaceNAMEwithSection&quot; is true. If this is not the case it must be set manually before starting the parse.</p> <p>Default value is &quot;undef&quot;.</p> </dd> 
<dt><b>LevelNoNum</b></dt> 
<dd>Control the point at which &quot;latex&quot; section numbering is turned off. For example, this can be used to make sure that &quot;latex&quot; sections are numbered but subsections are not. <p>Can be used to set or retrieve the current value:</p>  <pre>  $lev = $parser-&gt;LevelNoNum;
  $parser-&gt;LevelNoNum(2);
    </pre> <p>The argument must be an integer between 0 and 5 and is the same as the number described in &quot;Head1Level&quot; method description. The number has nothing to do with the pod heading number, only the &quot;latex&quot; sectioning.</p> <p>Default is 2. (i.e. &quot;latex&quot; subsections are written as &quot;subsection*&quot; but sections are numbered).</p> </dd> 
<dt><b>MakeIndex</b></dt> 
<dd>Controls whether &quot;latex&quot; commands for creating an index are to be inserted into the preamble and postamble  <pre>  $makeindex = $parser-&gt;MakeIndex;
  $parser-&gt;MakeIndex(0);
    </pre> <p>Irrelevant if both &quot;AddPreamble&quot; and &quot;AddPostamble&quot; are false (or equivalently, &quot;UserPreamble&quot; and &quot;UserPostamble&quot; are set).</p> <p>Default is for an index to be created.</p> </dd> 
<dt><b>ReplaceNAMEwithSection</b></dt> 
<dd>This controls whether the &quot;NAME&quot; section in the pod is to be translated literally or converted to a slightly modified output where the section name is the pod name rather than &quot;NAME&quot;. <p>If true, the pod segment</p>  <pre>  =head1 NAME
  pod::name - purpose
  =head1 SYNOPSIS
    </pre> <p>is converted to the &quot;latex&quot;</p>  <pre>  \section{pod::name\label{pod_name}\index{pod::name}}
  Purpose
  \subsection*{SYNOPSIS\label{pod_name_SYNOPSIS}%
               \index{pod::name!SYNOPSIS}}
    </pre> <p>(dependent on the value of &quot;Head1Level&quot; and &quot;LevelNoNum&quot;). Note that subsequent &quot;head1&quot; directives translate to subsections rather than sections and that the labels and index now include the pod name (dependent on the value of &quot;UniqueLabels&quot;).</p> <p>The &quot;Label&quot; is set from the pod name regardless of any current value of &quot;Label&quot;.</p>  <pre>  $mod = $parser-&gt;ReplaceNAMEwithSection;
  $parser-&gt;ReplaceNAMEwithSection(0);
    </pre> <p>Default is to translate the pod literally.</p> </dd> 
<dt><b>StartWithNewPage</b></dt> 
<dd>If true, each pod translation will begin with a &quot;latex&quot; &quot;\clearpage&quot;.  <pre>  $parser-&gt;StartWithNewPage(1);
  $newpage = $parser-&gt;StartWithNewPage;
    </pre> <p>Default is false.</p> </dd> 
<dt><b>TableOfContents</b></dt> 
<dd>If true, a table of contents will be created. Irrelevant if &quot;AddPreamble&quot; is false or &quot;UserPreamble&quot; is set.  <pre>  $toc = $parser-&gt;TableOfContents;
  $parser-&gt;TableOfContents(1);
    </pre> <p>Default is false.</p> </dd> 
<dt><b>UniqueLabels</b></dt> 
<dd>If true, the translator will attempt to make sure that each &quot;latex&quot; label or index entry will be uniquely identified by prefixing the contents of &quot;Label&quot;. This allows multiple documents to be combined without clashing common labels such as &quot;DESCRIPTION&quot; and &quot;SYNOPSIS&quot;  <pre>  $parser-&gt;UniqueLabels(1);
  $unq = $parser-&gt;UniqueLabels;
    </pre> <p>Default is true.</p> </dd> 
<dt><b>UserPreamble</b></dt> 
<dd>User supplied &quot;latex&quot; preamble. Added before the pod translation data. <p>If set, the contents will be prepended to the output file before the translated data regardless of the value of &quot;AddPreamble&quot;. &quot;MakeIndex&quot; and &quot;TableOfContents&quot; will also be ignored.</p> </dd> 
<dt><b>UserPostamble</b></dt> 
<dd>User supplied &quot;latex&quot; postamble. Added after the pod translation data. <p>If set, the contents will be prepended to the output file after the translated data regardless of the value of &quot;AddPostamble&quot;. &quot;MakeIndex&quot; will also be ignored.</p> </dd>
</dl> <h2>NOTES</h2>
<p>Compatible with &quot;latex2e&quot; only. Can not be used with &quot;latex&quot; v2.09 or earlier.</p>
<p>A subclass of &quot;Pod::Select&quot; so that specific pod sections can be converted to &quot;latex&quot; by using the &quot;select&quot; method.</p>
<p>Some HTML escapes are missing and many have not been tested.</p> <h2>SEE ALSO</h2>
<p>Pod::Parser, Pod::Select, pod2latex, Pod::Simple.</p> <h2>AUTHORS</h2>
<p>Tim Jenness &lt;tjenness@cpan.org&gt;</p>
<p>Bug fixes and improvements have been received from: Simon Cozens &lt;simon@cozens.net&gt;, Mark A. Hershberger &lt;mah@everybody.org&gt;, Marcel Grunauer &lt;marcel@codewerk.com&gt;, Hugh S Myers &lt;hsmyers@sdragons.com&gt;, Peter J Acklam &lt;jacklam@math.uio.no&gt;, Sudhi Herle &lt;sudhi@herle.net&gt;, Ariel Scolnicov &lt;ariels@compugen.co.il&gt;, Adriano Rodrigues Ferreira &lt;ferreira@triang.com.br&gt;, R. de Vries &lt;r.de.vries@dutchspace.nl&gt; and Dave Mitchell &lt;davem@iabyn.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2011 Tim Jenness. Copyright (C) 2000-2004 Tim Jenness. All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
