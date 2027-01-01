---
title: "Devel::Cover::Base::Editor(3)"
name: "devel-cover-base-editor"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-cover-base-editor/"
description: "Devel::Cover::Base::Editor – Base class for editor coverage report backends"
---

<p>Devel::Cover::Base::Editor – Base class for editor coverage report backends</p> <h2>VERSION</h2>
<p>version 1.52</p> <h2>SYNOPSIS</h2>
<pre><code> package Devel::Cover::Report::MyEditor;
 use parent "Devel::Cover::Base::Editor";
 my %Templates;
 $Templates{myeditor} = &lt;&lt;'EOT';
 ... template content ...
 EOT
 sub template_name   { "myeditor" }
 sub templates       { \%Templates }
 sub output_message ($self, $out) { "MyEditor script written to $out" }</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class for editor-specific coverage report modules (Vim, Nvim). It provides the shared report() method that constructs template variables and processes the editor-specific template.</p>
<p>Subclasses must implement:</p>
<dl> 
<dt>template_name</dt> 
<dd>Returns the template name (e.g., &quot;vim&quot;, &quot;nvim&quot;).</dd> 
<dt>templates</dt> 
<dd>Returns a hashref of template name to template content.</dd> 
<dt>output_message</dt> 
<dd>Returns the success message to display (receives output path as argument).</dd>
</dl> <h2>SEE ALSO</h2>
<p>Devel::Cover::Report::Vim, Devel::Cover::Report::Nvim</p> <h2>LICENCE</h2>
<p>Copyright 2026, Paul Johnson (paul@pjcj.net)</p>
<p>This software is free. It is licensed under the same terms as Perl itself.</p>
<p>The latest version of this software should be available from my homepage: https://pjcj.net</p>
