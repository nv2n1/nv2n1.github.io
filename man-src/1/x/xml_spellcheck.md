---

title: "xml_spellcheck(1)"
name: "xml_spellcheck"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xml_spellcheck/"
description: "xml_spellcheck – spellcheck XML files"
---

<p>xml_spellcheck – spellcheck XML files</p> <h2>SYNOPSIS</h2>
<pre><code>  xml_spellcheck [options] &lt;files&gt;</code></pre><h2>DESCRIPTION</h2>
<p>xml_spellcheck lets you spell check the content of an XML file. It extracts the text (the content of elements and optionally of attributes), call a spell checker on it and then recreates the XML document.</p> <h2>OPTIONS</h2>
<p>Note that all options can be abbreviated to the first letter</p>
<dl> 
<dt>--conf &lt;configuration_file&gt;</dt> 
<dd>Gets the options from a configuration file. NOT IMPLEMENTED YET.</dd> 
<dt>--spellchecker &lt;spellchecker&gt;</dt> 
<dd>The command to use for spell checking, including any option <p>By default &quot;aspell -c&quot; is used</p> </dd> 
<dt>--backup-extension &lt;extension&gt;</dt> 
<dd>By default the original file is saved with a &quot;.bak&quot; extension. This option changes the extension</dd> 
<dt>--attributes</dt> 
<dd>Spell check attribute content. By default attribute values are NOT spell checked. NOT YET IMPLEMENTED</dd> 
<dt>--exclude_elements &lt;list_of_excluded_elements&gt;</dt> 
<dd>A list of elements that should not be spell checked</dd> 
<dt>--include_elements &lt;list_of_included_elements&gt;</dt> 
<dd>A list of elements that should be spell checked (by default all elements are spell checked). <p>&quot;--exclude_elements&quot; and &quot;--include_elements&quot; are mutually exclusive</p> </dd> 
<dt>--pretty_print &lt;optional_pretty_print_style&gt;</dt> 
<dd>A pretty print style for the document, as defined in XML::Twig. If the option is provided without a value then the &quot;indented&quot; style is used</dd> 
<dt>--version</dt> 
<dd>Display the tool version and exit</dd> 
<dt>--help</dt> 
<dd>Display help message and exit</dd> 
<dt>--man</dt> 
<dd>Display longer help message and exit</dd>
</dl>   <h2>TODO</h2>
<dl> 
<dt>--conf option</dt> 
 
<dt>--attribute option</dt> 

</dl> <h2>PRE-REQUISITE</h2>
<p>XML::Twig, Getopt::Long, Pod::Usage, File::Temp XML::Twig requires XML::Parser.</p> <h2>SEE ALSO</h2>
<p>XML::Twig</p> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>This program is Copyright 2003 by Michel Rodriguez</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the Perl Artistic License or the GNU General Public License as published by the Free Software Foundation either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MER- CHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>If you do not have a copy of the GNU General Public License write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p> <h2>AUTHOR</h2>
<p>Michel Rodriguez &lt;mirod@xmltwig.com&gt;</p>
<p>xml_spellcheck is available at http://www.xmltwig.com/xmltwig/</p>
