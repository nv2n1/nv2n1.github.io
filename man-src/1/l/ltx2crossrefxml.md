---

title: "ltx2crossrefxml(1)"
name: "ltx2crossrefxml"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ltx2crossrefxml/"
description: "ltx2crossrefxml.pl – create XML files for submitting to crossref.org"
---

<p>ltx2crossrefxml.pl – create XML files for submitting to crossref.org</p> <h2>SYNOPSIS</h2>
<pre><code>ltx2crossrefxml [--debug] [-c config_file] [-o output_file] [-input-is-xml]
latex_file1 latex_file2 ...</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>config_file</i></dt> 
<dd>Configuration file. If this file is absent, defaults are used. See below for its format.</dd> 
<dt><b>-o</b> <i>output_file</i></dt> 
<dd>Output file. If this option is not used, the XML is output to stdout.</dd> 
<dt><b>-rpi-is-xml</b></dt> 
<dd>Do not transform author and title input strings, assume they are valid XML.</dd> 
<dt><b>--debug</b></dt> 
<dd>Output some progress reports.</dd>
</dl>
<p>The usual &quot;--help&quot; and &quot;--version&quot; options are also supported. Options can begin with either &quot;-&quot; or &quot;--&quot;, and ordered arbitrarily.</p> <h2>DESCRIPTION</h2>
<p>For each given <i>latex_file</i>, this script reads &quot;.rpi&quot; and (if they exist) &quot;.bbl&quot; and &quot;.aux&quot; files and outputs corresponding XML that can be uploaded to Crossref (&lt;https://crossref.org&gt;). Any extension of <i>latex_file</i> is ignored, and <i>latex_file</i> itself is not read (and need not even exist).</p>
<p>Each &quot;.rpi&quot; file specifies the metadata for a single article to be uploaded to Crossref (a &quot;journal_article&quot; element in their schema); an example is below. These files are output by the &quot;resphilosophica&quot; package (&lt;https://ctan.org/pkg/resphilosophica&gt;), &quot;aomart&quot; package (&lt;https://ctan.org/pkg/aomart&gt;), the TUGboat publication procedure (&lt;https://tug.org/TUGboat/repository.html&gt;) and other packages. They can also be created by hand or by whatever other method you implement.</p>
<p>Any &quot;.bbl&quot;, &quot;.aux&quot;, and &quot;.bib&quot; files are used for the citation information in the output XML. See the CITATIONS section below.</p>
<p>Unless &quot;--rpi-is-xml&quot; is specified, for all text (authors, title, citations), standard TeX control sequences are replaced with plain text or UTF-8 or eliminated, as appropriate. The &quot;LaTeX::ToUnicode::convert&quot; routine is used for this (&lt;https://ctan.org/pkg/bibtexperllibs&gt;). Tricky TeX control sequences will almost surely not be handled correctly.</p>
<p>If &quot;--rpi-is-xml&quot; is given, the author and title strings from the rpi files are output as-is, assuming they are valid XML; no checking is done.</p>
<p>Citation text from &quot;.bbl&quot; files is always converted from LaTeX to plain text.</p>
<p>This script just writes an XML file. It's up to you to do the uploading to Crossref; for example, you can use their Java tool &quot;crossref-upload-tool.jar&quot; (&lt;https://www.crossref.org/education/member-setup/direct-deposit-xml/https-post&gt;).</p>
<p>For the definition of the Crossref schema currently output by this script, see &lt;https://data.crossref.org/reports/help/schema_doc/5.4.0/index.html&gt; with additional links and information at &lt;https://www.crossref.org/documentation/schema-library/metadata-deposit-schema-5-4-0/&gt;.</p> <h2>CONFIGURATION FILE FORMAT</h2>
<p>The configuration file is read as Perl code. Thus, comment lines starting with &quot;#&quot; and blank lines are ignored. The other lines are typically assignments in the form (spaces are optional):</p>

<pre>    $variable = value ;
</pre>
<p>Usually the value is a &quot;string&quot; enclosed in ASCII double-quote or single-quote characters, per Perl syntax. The idea is to specify the user-specific and journal-specific values needed for the Crossref upload. The variables which are used are these:</p>

<pre>    $depositorName = &quot;Depositor Name&quot;;
    $depositorEmail = 'depositor@example.org';
    $registrant = 'Registrant';  # required, organization name
    $fullTitle = &quot;FULL TITLE&quot;;   # required, journal name
    $issn = &quot;1234-5678&quot;;         # required, ISSN
    $abbrevTitle = &quot;ABBR. TTL.&quot;; # optional, abbreviated journal name
    $coden = &quot;CODEN&quot;;            # optional
</pre>
<p>For a given run, all &quot;.rpi&quot; data read is assumed to belong to the journal that is specified in the configuration file. More precisely, the configuration data is written as a &quot;journal_metadata&quot; element, with given &quot;full_title&quot;, &quot;issn&quot;, etc., and then each &quot;.rpi&quot; is written as &quot;journal_issue&quot; plus &quot;journal_article&quot; elements.</p>
<p>The configuration file can also define a Perl function &quot;LaTeX_ToUnicode_convert_hook&quot;. If it is defined, it is called at the beginning of the procedure that converts LaTeX text to Unicode, which is done with the LaTeX::ToUnicode module, from the &quot;bibtexperllibs&quot; package (&lt;https://ctan.org/pkg/bibtexperllibs&gt;). The function must accept one string (the LaTeX text), and return one string (presumably the transformed string). The standard conversions are then applied to the returned string, so the configured function need only handle special cases, such as control sequences particular to the journal at hand. (See TUGboat's &quot;ltx2crossrefxml-tugboat.cfg&quot; for an example.)</p>
<p>The configuration file can also define a hash &quot;BibentryToCrossref&quot;) that maps Crossref entry types to BibTeX entry types used in the bibliography processing (see CITATIONS), for example</p>

<pre>  %BibentryToCrossref = ('WEBPAGE' =&gt; 'other',
                         'MISC' =&gt; 'other');
</pre>
<p>The keys in this hash must be in the upper case, while the entries must be in the lower case.</p> <h2>RPI FILE FORMAT</h2>
<p>Here's the (relevant part of the) &quot;.rpi&quot; file corresponding to the &quot;rpsample.tex&quot; example in the &quot;resphilosophica&quot; package (&lt;https://ctan.org/pkg/resphilosophica&gt;):</p>

<pre>  %authors=Boris Veytsman\and A. U. Th{\o }r\and C. O. R\&quot;espondent
  %title=A Sample Paper:\\ \emph  {A Template}
  %year=2012
  %volume=90
  %issue=1--2
  %startpage=1
  %endpage=1
  %doi=10.11612/resphil.A31245
  %paperUrl=http://borisv.lk.net/paper12
  %publicationType=full_text
</pre>
<p>Other lines, some not beginning with %, are ignored (and not shown). For more details on processing, see the code.</p>
<p>The %paperUrl value is what will be associated with the given %doi (output as the &quot;resource&quot; element). Crossref strongly recommends that the url be for a so-called landing page, and not directly for a pdf (&lt;https://www.crossref.org/education/member-setup/creating-a-landing-page/&gt;). Special case: if the url is not specified, and the journal is <i>Res Philosophica</i>, a special-purpose search url using pdcnet.org is returned. Any other journal must always specify this.</p>
<p>The %authors field is split at &quot;\and&quot; (ignoring whitespace before and after), and output as the &quot;contributors&quot; element, using &quot;sequence=&quot;first&quot;&quot; for the first listed, &quot;sequence=&quot;additional&quot;&quot; for the remainder. The authors are parsed using &quot;BibTeX::Parser::Author&quot; (&lt;https://ctan.org/pkg/bibtexperllibs&gt;).</p>
<p>If the %publicationType is not specified, it defaults to &quot;full_text&quot;, since that has historically been the case; &quot;full_text&quot; can also be given explicitly. The other values allowed by the Crossref schema are &quot;abstract_only&quot; and &quot;bibliographic_record&quot;. Finally, if the value is &quot;omit&quot;, the &quot;publication_type&quot; attribute is omitted entirely from the given &quot;journal_article&quot; element.</p>
<p>Each &quot;.rpi&quot; must contain information for only one article, but multiple files can be read in a single run. It would not be difficult to support multiple articles in a single &quot;.rpi&quot; file, but it makes debugging and error correction easier to keep the input to one article per file.</p> <h3>MORE ABOUT AUTHOR NAMES</h3>
<p>The three formats for names recognized are (not coincidentally) the same as BibTeX:</p>

<pre>   First von Last
   von Last, First
   von Last, Jr., First
</pre>
<p>The forms can be freely intermixed within a single %authors line, separated with &quot;\and&quot; (including the backslash). Commas as name separators are not supported, unlike BibTeX.</p>
<p>In short, you may almost always use the first form; you shouldn't if either there's a Jr part, or the Last part has multiple tokens but there's no von part. See the &quot;btxdoc&quot; (``BibTeXing'' by Oren Patashnik) document for details. The authors are parsed using &quot;BibTeX::Parser::Author&quot; (&lt;https://ctan.org/pkg/bibtexperllibs&gt;).</p>
<p>In the %authors line of a &quot;.rpi&quot; file, some secondary directives are recognized, indicated by &quot;|&quot; characters. Easiest to explain with an example:</p>

<pre>  %authors=|organization|\LaTeX\ Project Team \and Alex Brown|orcid=123
</pre>
<p>Thus: 1) if &quot;|organization|&quot; is specified, the author name will be output as an &quot;organization&quot; contributor, instead of the usual &quot;person_name&quot;, as the Crossref schema requires.</p>
<p>2) If &quot;|orcid=<i>value</i>|&quot; is specified, the <i>value</i> is output as an &quot;ORCID&quot; element for that &quot;person_name&quot;.</p>
<p>These two directives, &quot;|organization&quot;| and &quot;|orcid|&quot; are mutually exclusive, because that's how the Crossref schema defines them. The &quot;=&quot; sign after &quot;orcid&quot; is required, while all spaces after the &quot;orcid&quot; keyword are ignored. Other than that, the ORCID value is output literally. (E.g., the ORCID value of 123 above is clearly invalid, but it would be output anyway, with no warning.)</p>
<p>Extra &quot;|&quot; characters, at the beginning or end of the entire %authors string, or doubled in the middle, are accepted and ignored. Whitespace is ignored around all &quot;|&quot; characters.</p> <h2>CITATIONS</h2>
<p>Each &quot;.bbl&quot; file corresponding to an input &quot;.rpi&quot; file is read and used to output a &quot;citation_list&quot; element for that &quot;journal_article&quot; in the output XML. If no &quot;.bbl&quot; file exists for a given &quot;.rpi&quot;, no &quot;citation_list&quot; is output for that article.</p>
<p>The &quot;.bbl&quot; files are processed to create the &quot;unstructured_citation&quot; references defined by Crossref, that is, the contents of the citation (each paragraph in the &quot;.bbl&quot;) as a single flat string without markup of any kind, including font changes.</p>
<p>Bibliography text is unconditionally converted from TeX to XML, via the method described above. It is not unusual for the conversion to be incomplete or incorrect. It is up to you to check for this; e.g., if any backslashes or pairs of dollar signs remain in the output, it is most likely an error.</p>
<p>Furthermore, it is assumed that the &quot;.bbl&quot; file contains a sequence of references, each starting with &quot;\bibitem{<i>KEY</i>}&quot; (which itself must be at the beginning of a line, preceded only by whitespace), and the whole bibliography ending with &quot;\end{thebibliography}&quot; (similarly at the beginning of a line). A &quot;.bbl&quot; file not following this format will not produce useful results. The &quot;.bbl&quot; file can be created by hand, or with BibTeX, or any other method, as long as it has this format.</p>
<p>The &quot;key&quot; attribute for the &quot;citation&quot; element is taken as the <i>KEY</i> argument to the &quot;\bibitem&quot; command. The sequential number of the citation (1, 2, ...). The argument to &quot;\bibitem&quot; can be empty (&quot;\bibitem{}&quot;, and the sequence number will be used on its own. Although TeX will not handle empty &quot;\bibitem&quot; keys, it can be convenient when creating a &quot;.bbl&quot; purely for Crossref.</p>
<p>The &quot;.rpi&quot; file is also checked for the bibliography information, in this same format.</p>
<p>Crossref's structured citations are added as follows:</p>
<dl> 
<dt>1. If an &quot;.aux&quot; file is present, it is checked for any &quot;\bibdata&quot; commands. The &quot;bib&quot; files in these commands are read, and the information there is used to generate XML entries. The script uses &quot;kpsewhich&quot; to look for the bib files, so the usual BibTeX conventions for the search paths are followed.</dt> 
 
<dt>2. For any citation the corresponding entry in the &quot;bib&quot; file is processed.</dt> 
 
<dt>3. The Crossref entry type is determined according to the algorithm describe below (&quot;CITATION ENTRY TYPES&quot;).</dt> 
 
<dt>4. The entry fields are used to populate structured citation.</dt> 

</dl> <h3>CITATION ENTRY TYPES</h3>
<p>The current Crossref schema &lt;https://data.crossref.org/reports/help/schema_doc/5.4.0/schema_5_4_0.html&gt; defines &quot;type&quot; attribute for a citation. Unfortunately the list of possible types does not fully coincide with the list of BibTeX entry types. Therefore the script uses the following algorithm to determine the Crossref entry type for a citation:</p>
<dl> 
<dt>1. If the entry has the field &quot;crossrefentrytype&quot;, it is used.</dt> 
 
<dt>2. Otherwise if BibTeX entry type appears in the hash &quot;BibentryToCrossref&quot;) in the configuration file (&quot;CONFIGURATION FILE FORMAT&quot;), its value is used.</dt> 
 
<dt>3. Otherwise the default mapping is used. The script knows many BibTeX entry types, and should do a good job in most cases.</dt> 

</dl> <h2>EXAMPLES</h2>
<pre>  ltx2crossrefxml.pl ../paper1/paper1.tex ../paper2/paper2.tex \
                      -o result.xml
  ltx2crossrefxml.pl -c myconfig.cfg paper.tex -o paper.xml
</pre> <h2>AUTHOR</h2>
<p>Boris Veytsman &lt;https://github.com/borisveytsman/crossrefware&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2012-2026 Boris Veytsman</p>
<p>This is free software. You may redistribute copies of it under the terms of the GNU General Public License (any version) &lt;https://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
