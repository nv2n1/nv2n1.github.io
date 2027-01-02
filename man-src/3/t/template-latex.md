---
title: "Template::Latex(3)"
name: "template-latex"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-latex/"
description: "Template::Latex – Latex support for the Template Toolkit"
---

<p>Template::Latex – Latex support for the Template Toolkit</p> <h2>SYNOPSIS</h2>
<pre><code>    use Template::Latex;
    
    my $tt = Template::Latex-&gt;new({
        INCLUDE_PATH  =&gt; '/path/to/templates',
        OUTPUT_PATH   =&gt; '/path/to/pdf/output',
        LATEX_FORMAT  =&gt; 'pdf',
    });
    my $vars = {
        title =&gt; 'Hello World',
    }
    $tt-&gt;process('example.tt2', $vars, 'example.pdf', binmode =&gt; 1)
        || die $tt-&gt;error();</code></pre><h2>DESCRIPTION</h2>
<p>The Template::Latex module is a wrapper of convenience around the Template module, providing additional support for generating PDF, PostScript and DVI documents from LaTeX templates.</p>
<p>You use the Template::Latex module exactly as you would the Template module.</p>

<pre>    my $tt = Template::Latex-&gt;new(\%config);
    $tt-&gt;process($input, \%vars, $output)
        || die $t-&gt;error();
</pre>
<p>It supports the &quot;LATEX_FORMAT&quot; option to specify the default output format. This can be set to &quot;pdf&quot;, &quot;ps&quot; or &quot;dvi&quot;.</p>

<pre>    my $tt = Template::Latex-&gt;new({
        LATEX_FORMAT  =&gt; 'pdf',
    });
</pre>
<p>Previous versions of the module supported the &quot;LATEX_PATH&quot;, &quot;PDFLATEX_PATH&quot;, &quot;DVIPS_PATH&quot;, &quot;PS2PDF_PATH&quot;, &quot;BIBTEX_PATH&quot; and &quot;MAKEINDEX_PATH&quot; options. These are now deprecated and their use will result in a deprecation warning, as their use would result in modifying global state, disallowing different values for different simultaneous instances.</p>
<p>To change the paths of the various programs being called by the LaTeX::Driver module which this module wraps, the user is referred to the API of that module. This module provides a number of (wrapper) class methods around the LaTeX::Driver routine (<b>latex_path()</b> and friends).</p>
<p>The &quot;latex&quot; filter is automatically defined when you use the Template::Latex module. There's no need to load the Latex plugin in this case, although you can if you want (e.g. to set some configuration defaults). If you're using the regular Template module then you should first load the Latex plugin to define the &quot;latex&quot; filter.</p>

<pre>    [% USE Latex %]
    [% FILTER latex('example.pdf') %]
    ...LaTeX doc...
    [% END %]
</pre> <h2>PUBLIC METHODS</h2>
<p>The Template::Latex module is a subclass of the Template module and inherits all its methods. Please consult the documentation for the Template module for further information on using it for template processing. Wherever you see &quot;Template&quot; substitute it for &quot;Template::Latex&quot;.</p>
<p>In addition to those inherted from the Template module, the following methods are also defined.</p> <h3><b>latex_paths()</b></h3>
<p>Method to get or set the paths to the <i>latex</i>, <i>pdflatex</i> and <i>dvips</i> programs. These values are stored in the Template::Latex $LATEX, $PDFLATEX and $DVIPS package variables, respectively. It can be called as either a class or object method.</p>

<pre>    Template::Latex-&gt;latex_paths({
        latex    =&gt; '/usr/bin/latex',
        pdflatex =&gt; '/usr/bin/pdflatex',
        dvips    =&gt; '/usr/bin/dvips',
    });
    my $paths = Template::Latex-&gt;latex_paths();
    print $paths-&gt;{ latex };    # /usr/bin/latex
</pre> <h3><b>latex_path()</b></h3>
<p>Method to get or set the $Template::Latex::LATEX package variable which defines the location of the <i>latex</i> program on your system. It can be called as a class or object method.</p>

<pre>    Template::Latex-&gt;latex_path('/usr/bin/latex');
    print Template::Latex-&gt;latex_path();   # '/usr/bin/latex'
</pre> <h3><b>pdflatex_path()</b></h3>
<p>Method to get or set the $Template::Latex::PDFLATEX package variable which defines the location of the <i>pdflatex</i> program on your system. It can be called as a class or object method.</p>

<pre>    Template::Latex-&gt;pdflatex_path('/usr/bin/pdflatex');
    print Template::Latex-&gt;pdflatex_path();   # '/usr/bin/pdflatex'
</pre> <h3><b>dvips_path()</b></h3>
<p>Method to get or set the $Template::Latex::DVIPS package variable which defines the location of the <i>dvips</i> program on your system. It can be called as a class or object method.</p>

<pre>    Template::Latex-&gt;dvips_path('/usr/bin/dvips');
    print Template::Latex-&gt;dvips_path();   # '/usr/bin/dvips'
</pre> <h3><b>bibtex_path()</b></h3>
<p>Method to get or set the $Template::Latex::BIBTEX package variable which defines the location of the <i>bibtex</i> program on your system. It can be called as a class or object method.</p>

<pre>    Template::Latex-&gt;bibtex_path('/usr/bin/bibtex');
    print Template::Latex-&gt;bibtex_path();   # '/usr/bin/bibtex'
</pre> <h3><b>makeindex_path()</b></h3>
<p>Method to get or set the $Template::Latex::MAKEINDEX package variable which defines the location of the <i>makeindex</i> program on your system. It can be called as a class or object method.</p>

<pre>    Template::Latex-&gt;makeindex_path('/usr/bin/makeindex');
    print Template::Latex-&gt;makeindex_path();   # '/usr/bin/makeindex'
</pre> <h2>INTERNALS</h2>
<p>This section is aimed at a technical audience. It documents the internal methods and subroutines as a reference for the module's developers, maintainers and anyone interesting in understanding how it works. You don't need to know anything about them to use the module and can safely skip this section.</p> <h3>define_filter($context,\%config)</h3>
<p>This class method installs the &quot;latex&quot; filter in the context passed as the first argument. The second argument is a hash reference containing any default filter parameters (e.g. those specified when the Template::Plugin::Latex plugin is loaded via a &quot;USE&quot; directive).</p>

<pre>    Template::Latex-&gt;define_filter($context, { format =&gt; 'pdf' });
</pre>
<p>The filter is installed as a <i>dynamic filter factory</i>. This is just a fancy way of saying that the filter generates a new filter subroutine each time it is used to account for different invocation parameters. The filter subroutine it creates is effectively a wrapper (a &quot;closure&quot; in technical terms) around the &quot;filter()&quot; subroutine (see below) which does the real work. The closure keeps track of any configuration parameters specified when the filter is first defined and/or when the filter is invoked. It passes the merged configuration as the second argument to the &quot;filter()&quot; subroutine (see below).</p>
<p>See the Template::Filters module for further information on how filters work.</p> <h3>filter($text,\%config)</h3>
<p>This is the main LaTeX filter subroutine which is called by the Template Toolkit to generate a LaTeX document from the text passed as the first argument. The second argument is a reference to a hash array of configuration parameters. These are usually provided by the filter subroutine that is generated by the filter factory.</p>

<pre>    Template::Latex::filter($latex, { 
        latex    =&gt; '/usr/bin/latex',
        pdflatex =&gt; '/usr/bin/pdflatex',
        dvips    =&gt; '/usr/bin/dvips',
        output   =&gt; 'example.pdf',
    });
</pre> <h3>throw($message)</h3>
<p>Subroutine which throws a Template::Exception error using &quot;die&quot;. The exception type is set to &quot;latex&quot;.</p>

<pre>    Template::Latex::throw(&quot;I'm sorry Dave, I can't do that&quot;);
</pre> <h3>debug($message)</h3>
<p>Debugging subroutine which print all argument to STDERR. Set the $DEBUG package variable to enable debugging messages.</p>

<pre>    $Template::Latex::DEBUG = 1;
</pre> <h2>AUTHOR</h2>
<p>Andrew Ford &lt;a.ford@ford-mason.co.uk&gt; (current maintainer)</p>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p>
<p>The original Latex plugin on which this is based was written by Craig Barratt with additions for Win32 by Richard Tietjen.</p> <h2>COPYRIGHT</h2>
<pre>  Copyright (C) 1996-2006 Andy Wardley.  All Rights Reserved.
  Copyright (C) 2006-2014 Andrew Ford.  All Rights Reserved.
  Copyright (C) 2014-2016 Chris Travers. All Rights Reserved.
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::Latex</p>
