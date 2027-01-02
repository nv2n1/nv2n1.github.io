---
title: "Pod::Pandoc(3)"
name: "pod-pandoc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pandoc/"
description: "Pod::Pandoc – process Plain Old Documentation format with Pandoc"
---

<p>Pod::Pandoc – process Plain Old Documentation format with Pandoc</p> <h2>DESCRIPTION</h2>
<p>The Plain Old Documentation format (Pod) is a markup language used to document Perl code (see perlpod for reference). Several Perl modules exist to process and convert Pod into other formats.</p>
<p>Pod::Pandoc is an attempt to unify and extend Pod converting based on the Pandoc &lt;http://pandoc.org/&gt; document converter. Pandoc supports more document formats in a more detailled and uniform way than any set of Perl modules will ever do. For this reason Pod::Pandoc provides methods to convert Pod to the Pandoc document model for further processing with Pandoc.</p> <h2>OUTLINE</h2>
<ul> <li>pod2pandoc is a command line script to convert Pod to any format supported by Pandoc.</li> <li>App::pod2pandoc provides functionality of pod2pandoc to be used in Perl code.</li> <li>Pod::Simple::Pandoc converts Pod to the abstract document model of Pandoc.</li> <li>Pod::Pandoc::Modules manages a set of Pod documents of Perl modules.</li>
</ul> <h2>REQUIREMENTS</h2>
<p>Installation of this module does not require Pandoc but it is needed to make actual use of it. See &lt;http://pandoc.org/installing.html&gt; for installation.</p> <h2>USAGE EXAMPLES</h2> <h3>Replace pod2html</h3>
<pre>  # pod2html --infile=input.pm --css=style.css --title=TITLE &gt; output.html
  pod2pandoc input.pm --css=style.css --toc --name -o output.html
</pre>
<p>Pandoc option &quot;--toc&quot; corresponds to pod2html option &quot;--index&quot; and is disabled by default. pod2pandoc adds title and subtitle from NAME section.</p> <h3>Replace pod2markdown</h3>
<pre>  # pod2markdown input.pod
  pod2pandoc input.pod -t markdown
  # pod2markdown input.pod output.md
  pod2pandoc input.pod -o output.md
</pre> <h3>GitHub wiki</h3>
<p>The GitHub wiki of this project &lt;https://github.com/nichtich/Pod-Pandoc/wiki&gt; is automatically populated with its module documentation. Wiki pages are created with pod2pandoc as following (see script &quot;update-wiki.sh&quot;):</p>

<pre>  pod2pandoc lib/ script/ wiki/ --ext md --index Home --wiki -t markdown_github
</pre> <h3>Sphinx and Read The Docs</h3>
<p>The Sphinx documentation generator &lt;https://sphinx-doc.org/&gt; recommends documents in reStructureText format. It further requires a configuration file &quot;conf.py&quot; and some links need to be adjusted because Pandoc does not support wikilinks in rst output format (see script &quot;update-docs.sh&quot;:</p>

<pre>  pod2pandoc lib/ script/ docs/ --ext rst --wiki -t rst --standalone
  perl -pi -e 's!`([^`]+) &lt;([^&gt;]+)&gt;`__!-e &quot;docs/$2.rst&quot; ? &quot;:doc:`$1 &lt;$2&gt;`&quot; : &quot;`$1 &lt;$2&gt;`__&quot;!e' docs/*.rst
  make -C docs html
</pre>
<p>The result is published automatically at &lt;http://pod-pandoc.rtfd.io/en/latest/Pod-Pandoc.html&gt;.</p> <h2>SEE ALSO</h2>
<p>This module is based on the wrapper module Pandoc to execute pandoc from Perl and on the module Pandoc::Elements for pandoc document processing.</p>
<p>This module makes obsolete several specialized &quot;Pod::Simple::...&quot; modules such as Pod::Simple::HTML, Pod::Simple::XHTML, Pod::Simple::LaTeX, Pod::Simple::RTF Pod::Simple::Text, Pod::Simple::Wiki, Pod::WordML, Pod::Perldoc::ToToc etc. It also covers batch conversion such as Pod::Simple::HTMLBatch, Pod::ProjectDocs, Pod::POM::Web, and Pod::HtmlTree.</p> <h2>AUTHOR</h2>
<p>Jakob Voss &lt;jakob.voss@gbv.de&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Benct Philip Jonsson</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2017- Jakob Voss</p>
<p>GNU General Public License, Version 2</p>
