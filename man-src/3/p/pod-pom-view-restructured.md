---
title: "Pod::POM::View::Restructured(3)"
name: "pod-pom-view-restructured"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-pom-view-restructured/"
description: "Pod::POM::View::Restructured – View for Pod::POM that outputs reStructuredText"
---

<p>Pod::POM::View::Restructured – View for Pod::POM that outputs reStructuredText</p> <h2>SYNOPSIS</h2>
<pre><code>    use Pod::POM::View::Restructured;
    
    my $view = Pod::POM::View::Restructured-&gt;new;
    my $parser = Pod::POM-&gt;new;
    my $pom = $parser-&gt;parse_file("$top_dir/lib/Pod/POM/View/Restructured.pm");
    my $out = $pom-&gt;present($view);</code></pre><h2>DESCRIPTION</h2>
<p>This module outputs reStructuredText that is expected to be used with Sphinx. Verbatim sections (indented paragraphs) in the POD will be output with syntax highlighting for Perl code by default. See &quot;POD commands specifically for reStructuredText&quot; for how to change this for a particular block.</p>
<p>This module can be downloaded from &lt;https://metacpan.org/release/Pod-POM-View-Restructured&gt;.</p> <h2>METHODS</h2> <h3>new(\%params)</h3>
<p>Constructor. \%params is optional. If present, the following keys are valid:</p>
<dl> 
<dt>&quot;callbacks&quot;</dt> 
<dd>See documentation below for convert_file().</dd> 
<dt>&quot;namespace&quot;</dt> 
<dd>If a namespace is declared then links to that namespace are converted to cross references and an anchor is added for each head tag.</dd>
</dl> <h3>&quot;convert_file($source_file, $title, $dest_file, $callbacks)&quot;</h3>
<p>Converts the POD in $source_file to reStructuredText. If $dest_file is defined, it writes the output there. If $title is defined, it is used for the title of the document. Otherwise, an attempt is made to infer the title from the NAME section (checks if the body looks like &quot;/\A\s*(\w+(?:::\w+)+)\s+-\s+/s&quot;).</p>
<p>Returns the output as a string.</p>
<p>$source_file and $dest_file can be either file names or file handles.</p> <h3>&quot;convert_files($file_spec, $index_file, $index_title, $out_dir)&quot;</h3>
<p>Converts the files given in $file_spec to reStructuredText. If $index_file is provided, it is the path to the index file to be created (with a table of contents pointing to all of the files created). If $index_title is provided, it is used as the section title for the index file. $out_dir is the directory the generated files will be written to.</p>
<p>$file_spec is a reference to an array of hashes specifying attributes for each file to be converted. The valid keys are:</p>
<dl> 
<dt>&quot;source_file&quot;</dt> 
<dd>File to convert.</dd> 
<dt>&quot;dest_file&quot;</dt> 
<dd>File to output the reStructuredText. If not provided, a file name will be generated based on the title.</dd> 
<dt>&quot;title&quot;</dt> 
<dd>Section title for the generated reStructuredText. If not provided, an attempt will be made to infer the title from the NAME section in the POD, if it exists. As a last resort, a title will be generated that looks like &quot;section_(\d+)&quot;.</dd> 
<dt>&quot;callbacks&quot;</dt> 
<dd>A reference to a hash containing names and the corresponding callbacks. <p>Currently the only valid callback is &quot;link&quot;. It is given the text inside a L&lt;&gt; section from the POD, and is expected to return a tuple &quot;($url, $label)&quot;. If the value returned for $label is undefined, the value of $url is used as the label.</p> </dd> 
<dt>&quot;no_toc&quot;</dt> 
<dd>Causes the item to not be printed to the index or return in the &quot;toc&quot; field.</dd>
</dl>
<p>This method returns a hash ref with a table of contents (the &quot;toc&quot; field) suitable for a reStructuredText table of contents.</p>
<p>E.g.,</p>

<pre>    my $conv = Pod::POM::View::Restructured-&gt;new;
    
    my $files = [
                  { source_file =&gt; &quot;$base_dir/Restructured.pm&quot; },
                  { source_file =&gt; &quot;$base_dir/DWIW.pm&quot; },
                  { source_file =&gt; &quot;$base_dir/Wrapper.pm&quot; },
                 ];
    
    my $rv = $conv-&gt;convert_files($files, &quot;$dest_dir/index.rst&quot;, 'My Big Test', $dest_dir);
</pre> <h2>POD commands specifically for reStructuredText</h2>
<p>The following sequences can be used in POD to request actions specifically for this module.</p> <h3>=for pod2rst next-code-block: <i>lang</i></h3>
<p>This sets up the next verbatim section, i.e., the next indented paragraph to be highlighted according to the syntax of the programming/markup/config language <i>lang</i>. Verbatim sections are assumed to be Perl code by default. Sphinx uses Pygments to do syntax highlighting in these sections, so you can use any value for <i>lang</i> that Pygments supports, e.g., Python, C, C++, Javascript, SQL, etc.</p> <h2>EXAMPLES</h2>
<dl> 
<dt>Converting a single file using &quot;pod2rst&quot;</dt> 
<dd> <pre>    pod2rst --infile=Restructured.pm --outfile=restructured.rst
    </pre> </dd>
</dl>
<p><b>Need to document:</b></p>
<dl> 
<dt><b>Document example of setting up sphinx build, generating rst from pod, and building</b></dt> 

</dl> <h2>TODO</h2>
<dl> 
<dt>code highlighting</dt> 
<dd>Currently, a verbatim block (indented paragraph) gets output as a Perl code block by default in reStructuredText. There should be an option (e.g., in the constructor) to change the language for highlighting purposes (for all verbatim blocks), or disable syntax highlighting and just make it a preformatted paragraph. There is a way to do this in POD (see &quot;POD commands specifically for reStructuredText&quot;), but there should also be an option in the constructor.</dd> 
<dt>improve escaping</dt> 
<dd>Text blocks are not escaped properly, so it is currently possible to invoke a command in reStructuredText by accident.</dd>
</dl> <h2>DEPENDENCIES</h2>
<p>Inherits from Pod::POM::View::Text that comes with the Pod::POM distribution.</p> <h2>SEE ALSO</h2>
<p>Pod::POM</p>
<p>Pod::POM::View::HTML</p>
<p>pod2rst (distributed with Pod::POM::View::HTML)</p>
<p>reStructuredText: &lt;http://docutils.sourceforge.net/rst.html&gt;</p>
<p>Sphinx (uses reStructuredText): &lt;https://www.sphinx-doc.org/&gt;</p>
<p>Pygments (used by Sphinx for syntax highlighting): &lt;https://pygments.org/&gt;</p> <h2>AUTHORS</h2>
<p>Don Owens &lt;don@regexguy.com&gt;</p>
<p>Jeff Fearn &lt;Jeff.Fearn@gmail.com&gt;</p>
<p>Alex Muntada &lt;alexm@alexm.org&gt;</p> <h2>COPYRIGHT</h2>
<p>This software is copyright (c) 2010 by Don Owens &lt;don@regexguy.com&gt;, 2016 by Jeff Fearn &lt;Jeff.Fearn@gmail.com&gt;, and 2016-2026 by Alex Muntada &lt;alexm@alexm.org&gt;.</p>
<p>This software is available under the same terms as the perl 5 programming language system itself.</p> <h2>VERSION</h2>
<p>1.000004</p>
