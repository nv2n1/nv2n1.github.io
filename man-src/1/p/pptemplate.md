---

title: "pptemplate(1)"
name: "pptemplate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pptemplate/"
description: "pptemplate – script to generate Makefile.PL and PP file skeleton"
---

<p>pptemplate – script to generate Makefile.PL and PP file skeleton</p> <h2>SYNOPSIS</h2>
<pre><code>  # generate Makefile.PL and mymodule.pd in PDL-MyModule
  pptemplate PDL::MyModule;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pptemplate</b> script is the easiest way to start a new module for PDL that contains PP code (see also PDL::PP). The usage is simply</p>

<pre>  pptemplate modulename;
</pre>
<p>As a result pptemplate will generate the usual directory structure you would expect for a CPAN module: if you called &quot;pptemplate&quot; as</p>

<pre>  pptemplate PDL::CleverAlgs::Mymod;
</pre>
<p>Then you get the following files and directories:</p>

<pre>  PDL-CleverAlgs-Mymod
  |-- lib
  |   |-- PDL
  |       |-- CleverAlgs
  |           |-- MyMod.pd
  |-- t
  |   |-- basic.t
  |-- Makefile.PL
  |   MANIFEST
  |   MANIFEST.SKIP
  |   .gitignore
</pre>
<p>Adapt <i>MyMod.pd</i> to your needs and then you can build and test the module as usual: From the directory <i>PDL-CleverAlgs-Mymod</i>:</p>

<pre>   $ perl Makefile.pl   # To create a Makefile
   $ make               # Build the module in blib
   $ make test          # Run the tests
   $ prove -vb          # ...or run the tests with prove
</pre>
<p>&quot;pptemplate&quot; will stop if the directory to be created already exists, to avoid accidents. Move it out of the way if you really want to scrap it.</p>
<p>The files <i>MANIFEST</i>, <i>MANIFEST.SKIP</i> and <i>.gitignore</i> are for bookkeeping: They avoid that temporary files created by building the module end up in a git repository or a CPAN distribution.</p>
<p>As of 2.096, the &quot;internal mode&quot; of this script has been removed, and it creates the files using the new &quot;deep mode&quot;. This is because the earlier practice of incorporating vast numbers of modules into the main PDL distribution has been rethought due to the problems it causes. Use this script to make it easy to create new CPAN-distributed PDL modules.</p> <h2>BUGS</h2>
<p>Feedback and bug reports are welcome.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001, Christian Soeller. All Rights Reserved. This module is free software. It may be used, redistributed and/or modified under the same terms as PDL itself (see &lt;http://pdl.perl.org&gt;).</p>
