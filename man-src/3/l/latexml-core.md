---
title: "LaTeXML::Core(3)"
name: "latexml-core"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml-core/"
description: "\"LaTeXML\" – transforms TeX into XML."
---

<p>&quot;LaTeXML&quot; – transforms TeX into XML.</p> <h2>SYNOPSIS</h2>
<pre><code>    use LaTeXML::Core;
    my $latexml = LaTeXML::Core-&gt;new();
    $latexml-&gt;convertAndWrite("adocument");</code></pre><p>But also see the convenient command line script latexml which suffices for most purposes.</p><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<dl> 
<dt>&quot;my $latexml = LaTeXML::Core-&gt;new(%options);&quot;</dt> 
<dd>Creates a new LaTeXML object for transforming TeX files into XML.  <pre> verbosity  : Controls verbosity; higher is more verbose,
              smaller is quieter. 0 is the default.
 strict     : If true, undefined control sequences and
              invalid document constructs give fatal
              errors, instead of warnings.
 includecomments : If false, comments will be excluded
              from the result document.
 preload    : an array of modules to preload
 searchpath : an array of paths to be searched for Packages
              and style files.
    </pre> <p>(these generally set config variables in the LaTeXML::Core::State object)</p> </dd> 
<dt>&quot;$latexml-&gt;convertAndWriteFile($file);&quot;</dt> 
<dd>Reads the TeX file $file.tex, digests and converts it to XML, and saves it in $file.xml.</dd> 
<dt>&quot;$doc = $latexml-&gt;convertFile($file);&quot;</dt> 
<dd>Reads the TeX file $file, digests and converts it to XML and returns the resulting XML::LibXML::Document.</dd> 
<dt>&quot;$doc = $latexml-&gt;convertString($string);&quot;</dt> 
<dd><b>OBSOLETE</b> Use &quot;$latexml-&quot;convertFile(&quot;literal:$string&quot;);&gt; instead.</dd> 
<dt>&quot;$latexml-&gt;writeDOM($doc,$name);&quot;</dt> 
<dd>Writes the XML document to $name.xml.</dd> 
<dt>&quot;$box = $latexml-&gt;digestFile($file);&quot;</dt> 
<dd>Reads the TeX file $file, and digests it returning the LaTeXML::Core::Box representation.</dd> 
<dt>&quot;$box = $latexml-&gt;digestString($string);&quot;</dt> 
<dd><b>OBSOLETE</b> Use &quot;$latexml-&quot;digestFile(&quot;literal:$string&quot;);&gt; instead.</dd> 
<dt>&quot;$doc = $latexml-&gt;convertDocument($digested);&quot;</dt> 
<dd>Converts $digested (the LaTeXML::Core::Box reprentation) into XML, returning the XML::LibXML::Document.</dd>
</dl> <h3>Customization</h3>
<p>In the simplest case, LaTeXML will understand your source file and convert it automatically. With more complicated (realistic) documents, you will likely need to make document specific declarations for it to understand local macros, your mathematical notations, and so forth. Before processing a file <i>doc.tex</i>, LaTeXML reads the file <i>doc.latexml</i>, if present. Likewise, the LaTeXML implementation of a TeX style file, say <i>style.sty</i> is provided by a file <i>style.ltxml</i>.</p>
<p>See LaTeXML::Package for documentation of these customization and implementation files.</p> <h2>SEE ALSO</h2>
<p>See latexml for a simple command line script.</p>
<p>See LaTeXML::Package for documentation of these customization and implementation files.</p>
<p>For cases when the high-level declarations described in LaTeXML::Package are not enough, or for understanding more of LaTeXML's internals, see</p>
<dl> 
<dt>LaTeXML::Core::State</dt> 
<dd>maintains the current state of processing, bindings or variables, definitions, etc.</dd> 
<dt>LaTeXML::Core::Token, LaTeXML::Core::Mouth and LaTeXML::Core::Gullet</dt> 
<dd>deal with tokens, tokenization of strings and files, and basic TeX sequences such as arguments, dimensions and so forth.</dd> 
<dt>LaTeXML::Core::Box and LaTeXML::Core::Stomach</dt> 
<dd>deal with digestion of tokens into boxes.</dd> 
<dt>LaTeXML::Core::Document, LaTeXML::Common::Model, LaTeXML::Core::Rewrite</dt> 
<dd>dealing with conversion of the digested boxes into XML.</dd> 
<dt>LaTeXML::Core::Definition and LaTeXML::Core::Parameters</dt> 
<dd>representation of LaTeX macros, primitives, registers and constructors.</dd> 
<dt>LaTeXML::MathParser</dt> 
<dd>the math parser.</dd> 
<dt>LaTeXML::Global, LaTeXML::Common::Error, LaTeXML::Common::Object</dt> 
<dd>other random modules.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US.</p>
