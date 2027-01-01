---
title: "Software::License::Custom(3)"
name: "software-license-custom"
section: "3"
letter: "s"
url: "/docs/linux/man/3-software-license-custom/"
description: "Software::License::Custom – custom license handler"
---

<p>Software::License::Custom – custom license handler</p> <h2>VERSION</h2>
<p>version 0.104007</p> <h2>DESCRIPTION</h2>
<p>This module extends Software::License to give the possibility of specifying all aspects related to a software license in a custom file. This allows for setting custom dates, notices, etc. while still preserving compatibility with all places where Software::License is used, e.g. Dist::Zilla.</p>
<p>In this way, you should be able to customise some aspects of the licensing messages that would otherwise be difficult to tinker, e.g. adding a note in the notice, setting multiple years for the copyright notice or set multiple authors and/or copyright holders.</p>
<p>The license details should be put inside a file that contains different sections. Each section has the following format:</p>
<dl> 
<dt>header line</dt> 
<dd>This is a line that begins and ends with two underscores &quot;__&quot;. The string between the begin and the end of the line is first depured of any non-word character, then used as the name of the section;</dd> 
<dt>body</dt> 
<dd>a Text::Template (possibly a plain text file) where items to be expanded are enclosed between double braces</dd>
</dl>
<p>Each section is terminated by the header of the following section or by the end of the file. Example:</p>

<pre>   __[ NAME ]__
   The Foo-Bar License
   __URL__
   http://www.example.com/foo-bar.txt
   __[ META_NAME ]__
   foo_bar_meta
   __{ META2_NAME }__
   foo_bar_meta2
   __{ SPDX_EXPRESSION }__
   foo_bar_spdx_expression
   __[ NOTICE ]__
   Copyright (C) 2000-2002 by P.R. Evious
   Copyright (C) {{$self-&gt;year}} by {{$self-&gt;holder}}.
   This is free software, licensed under {{$self-&gt;name}}.
   __[ LICENSE ]__
               The Foo-Bar License
   Well... this is only some sample text.  Verily... only sample text!!!
   Yes, spanning more lines and more paragraphs.
</pre>
<p>The different formats for specifying the section name in the example above are only examples, you're invited to use a consistent approach.</p> <h2>PERL VERSION</h2>
<p>This module is part of CPAN toolchain, or is treated as such. As such, it follows the agreement of the Perl Toolchain Gang to require no newer version of perl than one released in the last ten years. This version may change by agreement of the Toolchain Gang, but for now is governed by the Lancaster Consensus &lt;https://github.com/Perl-Toolchain-Gang/toolchain-site/blob/master/lancaster-consensus.md&gt; of 2013 and the Lyon Amendment of 2023 (described at the linked-to document).</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>   my $slc = Software::License::Custom-&gt;new({filename =&gt; 'LEGAL'});
</pre>
<p>Create a new object. Arguments are passed through an anonymous hash, the following keys are allowed:</p>

<pre>  filename - the file where the custom software license details are stored
</pre> <h3>load_sections_from</h3>
<pre>   $slc-&gt;load_sections_from('MY-LEGAL-ASPECTS');
</pre>
<p>Loads the different sections of the license from the provided filename.</p>
<p>Returns the input object.</p> <h3>section_data</h3>
<pre>   my $notice_template_reference = $slc-&gt;section_data('NOTICE');
</pre>
<p>Returns a reference to a textual template that can be fed to Text::Template (it could be simple text), according to what is currently loaded in the object.</p> <h2>MORE METHODS</h2>
<p>The following methods, found in all software license classes, look up and render the template with the capitalized form of their name. In other words, the &quot;license&quot; method looks in the &quot;LICENSE&quot; template.</p>
<p>For now, the &quot;meta_name&quot; and &quot;meta2_name&quot; methods return &quot;custom&quot; if called on the class. This may become fatal in the future.</p>
<ul> <li>name</li> <li>url</li> <li>meta_name</li> <li>meta2_name</li> <li>license</li> <li>notice</li> <li>fulltext</li> <li>version</li>
</ul> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2025 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
