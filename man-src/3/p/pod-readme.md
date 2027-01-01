---
title: "Pod::Readme(3)"
name: "pod-readme"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-readme/"
description: "Pod::Readme – Intelligently generate a README file from POD"
---

<p>Pod::Readme – Intelligently generate a README file from POD</p> <h2>SYNOPSIS</h2>
<p>In a module's POD:</p><pre><code>  =head1 NAME
  MyApp - my nifty app
  =for readme plugin version
  =head1 DESCRIPTION
  This is a nifty app.
  =begin :readme
  =for readme plugin requires
  =head1 INSTALLATION
  ...
  =end :readme
  =for readme stop
  =head1 METHODS
  ...</code></pre><p>Then from the command-line:</p><pre><code>  pod2readme lib/MyModule.pm README</code></pre><p>From within Perl:</p><pre><code>  use Pod::Readme;
  my $prf = Pod::Readme-&gt;new(
    input_file          =&gt; 'lib/MyModule.pm',
    translate_to_file   =&gt; $dest,
    translation_class   =&gt; 'Pod::Simple::Text',
  );
  $prf-&gt;run();</code></pre><h2>DESCRIPTION</h2>
<p>This module filters POD to generate a <i>README</i> file, by using POD commands to specify which parts are included or excluded from the <i>README</i> file.</p> <h2>POD COMMANDS</h2> <h3>&quot;=for readme stop&quot;</h3>
<p>Stop including the POD that follows in the <i>README</i>.</p> <h3>&quot;=for readme start&quot;</h3> <h3>&quot;=for readme continue&quot;</h3>
<p>Start (or continue to) include the POD that follows in the <i>README</i>.</p>
<p>Note that the &quot;start&quot; command was added as a synonym in version 1.0.0.</p> <h3>&quot;=for readme include&quot;</h3>
<pre>  =for readme include file=&quot;INSTALL&quot; type=&quot;text&quot;
</pre>
<p>Include a text or POD file in the <i>README</i>. It accepts the following options:</p>
<dl> 
<dt>&quot;file&quot;</dt> 
<dd>Required. This is the file name to include.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Can be &quot;text&quot; or &quot;pod&quot; (default).</dd> 
<dt>&quot;start&quot;</dt> 
<dd>An optional regex of where to start including the file.</dd> 
<dt>&quot;stop&quot;</dt> 
<dd>An optional regex of where to stop including the file.</dd>
</dl> <h3>&quot;=for readme plugin&quot;</h3>
<p>Loads a plugin, e.g.</p>

<pre>  =for readme plugin version
</pre>
<p>Note that specific plugins may add options, e.g.</p>

<pre>  =for readme plugin changes title='CHANGES'
</pre>
<p>See Pod::Readme::Plugin for more information.</p>
<p>Note that the &quot;plugin&quot; command was added in version 1.0.0.</p> <h3>&quot;=begin :readme&quot;</h3> <h3>&quot;=end :readme&quot;</h3>
<p>Specify a block of POD to include only in the <i>README</i>.</p>
<p>You can also specify a block in another format:</p>

<pre>  =begin readme text
  ...
  =end readme text
</pre>
<p>This will be translated into</p>

<pre>  =begin text
  ...
  =end text
</pre>
<p>and will only be included in <i>README</i> files of that format.</p>
<p>Note: earlier versions of this module suggested using</p>

<pre>  =begin readme
  ...
  =end readme
</pre>
<p>While this version supports that syntax for backwards compatibility, it is not standard POD.</p> <h2>ATTRIBUTES</h2>
<p>This module extends Pod::Readme::Filter with the following attributes:</p> <h3>&quot;translation_class&quot;</h3>
<p>The class used to translate the filtered POD into another format, e.g. Pod::Simple::Text.</p>
<p>If it is &quot;undef&quot;, then there is no translation.</p>
<p>Only subclasses of Pod::Simple are supported.</p> <h3>&quot;translate_to_fh&quot;</h3>
<p>The IO::Handle to save the translated file to.</p> <h3>&quot;translate_to_file&quot;</h3>
<p>The Path::Tiny filename to save the translated file to. If omitted, then it will be saved to &quot;STDOUT&quot;.</p> <h3>&quot;output_file&quot;</h3>
<p>The Pod::Readme::Filter &quot;output_file&quot; will default to a temporary file.</p> <h3>&quot;force&quot;</h3>
<p>For a new <i>README</i> to be generated, even if the dependencies have not been updated.</p>
<p>See &quot;dependencies_updated&quot;.</p> <h3>&quot;zilla&quot;</h3>
<p>For use with Dist::Zilla plugins.</p>
<p>This allows plugins which normally depend on files in the distribution to use metadata from here instead.</p> <h2>METHODS</h2>
<p>This module extends Pod::Readme::Filter with the following methods:</p> <h3>&quot;default_readme_file&quot;</h3>
<p>The default name of the <i>README</i> file, which depends on the &quot;translation_class&quot;.</p> <h3>&quot;translate_file&quot;</h3>
<p>This method runs translates the resulting POD from &quot;filter_file&quot;.</p> <h3>&quot;dependencies_updated&quot;</h3>
<p>Used to determine when the dependencies have been updated, and a translation can be run.</p>
<p>Note that this only returns a meaningful value after the POD has been processed, since plugins may add to the dependencies. A side-effect of this is that when generating a POD formatted <i>README</i> is that it will always be updated, even when &quot;force&quot; is false.</p> <h3>&quot;run&quot;</h3>
<p>This method runs &quot;filter_file&quot; and then &quot;translate_file&quot;.</p> <h3>&quot;parse_from_file&quot;</h3>
<pre>  my $parser = Pod::Readme-&gt;new();
  $parser-&gt;parse_from_file( 'README.pod', 'README' );
  Pod::Readme-&gt;parse_from_file( 'README.pod', 'README' );
</pre>
<p>This is a class method that acts as a Pod::Select compatibility shim for software that is designed for versions of Pod::Readme prior to v1.0.</p>
<p>Its use is deprecated, and will be deleted in later versions.</p> <h3>&quot;parse_from_filehandle&quot;</h3>
<p>Like &quot;parse_from_file&quot;, this exists as a compatibility shim.</p>
<p>Its use is deprecated, and will be deleted in later versions.</p> <h2>CAVEATS</h2>
<p>This module is intended to be used by module authors for their own modules. It is not recommended for generating <i>README</i> files from arbitrary Perl modules from untrusted sources.</p> <h2>SEE ALSO</h2>
<p>See perlpod, perlpodspec and podlators.</p> <h2>AUTHORS</h2>
<p>The original version was by Robert Rothenberg &lt;rrwo@cpan.org&gt; until 2010, when maintenance was taken over by David Precious &lt;davidp@preshweb.co.uk&gt;.</p>
<p>In 2014, Robert Rothenberg rewrote the module to use filtering instead of subclassing a POD parser.</p> <h3>Acknowledgements</h3>
<p>Thanks to people who gave feedback and suggestions to posts about the rewrite of this module on &lt;http://blogs.perl.org&gt;.</p> <h3>Suggestions, Bug Reporting and Contributing</h3>
<p>This module is developed on GitHub at &lt;http://github.com/bigpresh/Pod-Readme&gt;</p> <h2>LICENSE</h2>
<p>Copyright (c) 2005-2014 Robert Rothenberg. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
