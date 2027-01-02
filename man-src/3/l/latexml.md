---
title: "LaTeXML(3)"
name: "latexml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-latexml/"
description: "\"LaTeXML\" – A converter that transforms TeX and LaTeX into XML/HTML/MathML"
---

<p>&quot;LaTeXML&quot; – A converter that transforms TeX and LaTeX into XML/HTML/MathML</p> <h2>SYNOPSIS</h2>
<pre><code>    use LaTeXML;
    my $converter = LaTeXML-&gt;get_converter($config);
    my $converter = LaTeXML-&gt;new($config);
    $converter-&gt;prepare_session($opts);
    $converter-&gt;initialize_session; # SHOULD BE INTERNAL
    $hashref = $converter-&gt;convert($tex);
    my ($result,$log,$status)
         = map {$hashref-&gt;{$_}} qw(result log status);</code></pre><h2>DESCRIPTION</h2>
<p>LaTeXML is a converter that transforms TeX and LaTeX into XML/HTML/MathML and other formats.</p>
<p>A LaTeXML object represents a converter instance and can convert files on demand, until dismissed.</p> <h3>METHODS</h3>
<dl> 
<dt>&quot;my $converter = LaTeXML-&gt;new($config);&quot;</dt> 
<dd>Creates a new converter object for a given LaTeXML::Common::Config object, $config.</dd> 
<dt>&quot;my $converter = LaTeXML-&gt;get_converter($config);&quot;</dt> 
<dd>Either creates, or looks up a cached converter for the $config configuration object.</dd> 
<dt>&quot;$converter-&gt;prepare_session($opts);&quot;</dt> 
<dd>Top-level preparation routine that prepares both a correct options object <br/> and an initialized LaTeXML object, <br/> using the &quot;initialize_options&quot; and &quot;initialize_session&quot; routines, when needed. <p>Contains optimization checks that skip initializations unless necessary.</p> <p>Also adds support for partial option specifications during daemon runtime, <br/> falling back on the option defaults given when converter object was created.</p> </dd> 
<dt>&quot;my ($result,$status,$log) = $converter-&gt;convert($tex);&quot;</dt> 
<dd>Converts a TeX input string $tex into the LaTeXML::Core::Document object $result. <p>Supplies detailed information of the conversion log ($log), <br/> as well as a brief conversion status summary ($status).</p> </dd>
</dl> <h3>INTERNAL ROUTINES</h3>
<dl> 
<dt>&quot;$converter-&gt;initialize_session($opts);&quot;</dt> 
<dd>Given an options hash reference $opts, initializes a session by creating a new LaTeXML object <br/> with initialized state and loading a daemonized preamble (if any). <p>Sets the &quot;ready&quot; flag to true, making a subsequent &quot;convert&quot; call immediately possible.</p> </dd> 
<dt>&quot;my $latexml = new_latexml($opts);&quot;</dt> 
<dd>Creates a new LaTeXML object and initializes its state.</dd> 
<dt>&quot;my $postdoc = $converter-&gt;convert_post($dom);&quot;</dt> 
<dd>Post-processes a LaTeXML::Core::Document object $dom into a final format, <br/> based on the preferences specified in $$self{opts}. <p>Typically used only internally by &quot;convert&quot;.</p> </dd> 
<dt>&quot;$converter-&gt;bind_log;&quot;</dt> 
<dd>Binds STDERR to a &quot;log&quot; field in the $converter object</dd> 
<dt>&quot;my $log = $converter-&gt;flush_log;&quot;</dt> 
<dd>Flushes out the accumulated conversion log into $log, <br/> resetting STDERR to its usual stream.</dd>
</dl> <h2>AUTHOR</h2>
<p>Bruce Miller &lt;bruce.miller@nist.gov&gt; Deyan Ginev &lt;deyan.ginev@nist.gov&gt;</p> <h2>COPYRIGHT</h2>
<p>Public domain software, produced as part of work done by the United States Government &amp; not subject to copyright in the US. You may consider this as released under the CC0 License.</p>
