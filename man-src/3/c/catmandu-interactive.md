---
title: "Catmandu::Interactive(3)"
name: "catmandu-interactive"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-interactive/"
description: "Catmandu::Interactive – An interactive command line interpreter of the Fix language"
---

<p>Catmandu::Interactive – An interactive command line interpreter of the Fix language</p> <h2>SYNOPSIS</h2>
<pre><code>   # On the command line
   catmandu run
   # Or, in Perl
   use Catmandu::Interactive;
   use Getopt::Long;
   my $exporter = 'YAML';
   GetOptions("exporter=s" =&gt; \$exporter);
   my $app = Catmandu::Interactive-&gt;new(exporter =&gt; $exporter);
   $app-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>This module provide a simple interactive interface to the Catmandu Fix language.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>in</dt> 
<dd>Read input from an IO::Handle</dd> 
<dt>out</dt> 
<dd>Write output to an IO::Handle</dd> 
<dt>silent</dt> 
<dd>If set true, then no headers or prompts are printed</dd> 
<dt>data</dt> 
<dd>A hash containing the input record</dd> 
<dt>exporter</dt> 
<dd>The name of an exporter package</dd> 
<dt>exporter_args</dt> 
<dd>The options for the exporter</dd>
</dl> <h2>METHODS</h2> <h3>run</h3>
<p>Run the interactive environment.</p> <h2>SEE ALSO</h2>
<p>Catmandu</p>
