---
title: "biblatex2xml(1)"
name: "biblatex2xml"
section: "1"
letter: "b"
url: "/docs/linux/man/1-biblatex2xml/"
description: "bibutils – bibliography conversion utilities"
---

<p>bibutils – bibliography conversion utilities</p> <h2>SYNOPSIS</h2>
<p>format2xml [OPTIONS] [file.format]</p><p>xml2format [OPTIONS] [file.xml]</p><h2>DESCRIPTION</h2>
<p>The bibutils program set inter-converts between various bibliography formats using <b>Library of Congress</b>[1]'s <b>Metadata Object Description Schema (MODS)</b>[2]version 3.1. For example, one can convert RIS-format files to Bibtex by doing two transformations: RIS-&gt;MODS-&gt;Bibtex.</p> <h2>CONVERTING TO MODS</h2> <h3>Overview</h3>
<table> <tr> <td><i>Command</i></td> <td><i>Description</i></td> </tr> <tr> <td>bib2xml</td> <td>convert bibtex to MODS</td> </tr> <tr> <td>biblatex2xml</td> <td>convert biblatex to MODS</td> </tr> <tr> <td>copac2xml</td> <td>convert <b>COPAC</b>[3]format references to MODS</td> </tr> <tr> <td>ebi2xml</td> <td>convert EBI XML to MODS</td> </tr> <tr> <td>end2xml</td> <td>convert EndNote (Refer format) to MODS</td> </tr> <tr> <td>endx2xml</td> <td>convert EndNote XML to MODS</td> </tr> <tr> <td>isi2xml</td> <td>convert ISI web of science to MODS</td> </tr> <tr> <td>med2xml</td> <td>convert Pubmed XML references to MODS</td> </tr> <tr> <td>nbib2xml</td> <td>convert Pubmed nbib format references to MODS</td> </tr> <tr> <td>modsclean</td> <td>a MODS to MODS converter</td> </tr> <tr> <td>ris2xml</td> <td>convert RIS format to MODS</td> </tr> <tr> <td>wordbib2xml</td> <td>convert Word2007 bibliography XML to MODS</td> </tr>
</table>
 <h3>Common Options Converting to MODS</h3>
<p>Several flags available for the end2xml, endx2xml, bib2xml, ris2xml, med2xml, and copac2xml programs. Most options have both a short and a long version.</p>
<table> <tr> <td></td> <td></td> </tr> <tr> <td>-h</td> <td>--help</td> <td>display help</td> </tr> <tr> <td>-v</td> <td>--version</td> <td>display version</td> </tr> <tr> <td>-a</td> <td>--add-refcount</td> <td>add &quot;_#&quot;, where # is reference count to reference id</td> </tr> <tr> <td>-s</td> <td>--single-refperfile</td> <td>put one reference per file name by the reference number</td> </tr> <tr> <td>-i</td> <td>--input-encoding</td> <td>interpret the input file as using the requested character set (use w/o argument for current list derived from character sets at <b>www.kostis.net</b>[4]) unicode is now a character set option</td> </tr> <tr> <td>-u</td> <td>--unicode-characters</td> <td>encode unicode characters directly in the file rather than as XML entities</td> </tr> <tr> <td>-un</td> <td>--unicode-no-bom</td> <td>as -u, but don't include a byte order mark</td> </tr> <tr> <td>-x</td> <td>--xml-entities</td> <td>encode unicode characters as XML entities (opposite of -u)</td> </tr> <tr> <td>-nl</td> <td>--no-latex</td> <td>do not convert latex-style character combinations</td> </tr> <tr> <td>-s</td> <td>--single-refperfile</td> <td>one reference per output file</td> </tr> <tr> <td>-d</td> <td>--drop-key</td> <td>don't put citation key in the mods id field</td> </tr> <tr> <td>-c</td> <td>--corporation-file</td> <td>with argument specifying a file containing a list of corporation names to be placed in &lt;name type=&quot;corporate&quot;&gt;&lt;/name&gt; instead of type=&quot;personal&quot; and eliminate name mangling</td> </tr> <tr> <td>-a</td> <td>--asis</td> <td>with argument specifying a file containing a list of names to be treated verbatim</td> </tr> <tr> <td>-nt</td> <td>--nosplit-title</td> <td>don't split titles into TITLE/SUBTITLE pairs</td> </tr> <tr> <td></td> <td>--verbose</td> <td>verbose output</td> </tr> <tr> <td></td> <td>--debug</td> <td>very verbose output (mostly for debugging)</td> </tr>
</table>
 <h3>bib2xml</h3>
<p><b>bib2xml</b> converts a bibtex-formatted reference file to an XML-intermediate bibliography file. Specify file(s) to be converted on the command line. Files containing bibtex substitutions strings should be specified before the files where substitutions are specified (or in the same file before their use). If no files are specified, then bibtex information will be read from standard input.</p>
 <pre>bib2xml bibtex_file.bib &gt; output_file.xml</pre> <h3>biblatex2xml</h3>
<p><b>biblatex2xml</b> converts a biblatex (not to be confused with bibtex) formatted reference file to an MODS XML-intermediate bibliography file.</p>
 <pre>biblatex2xml biblatex_file.bib &gt; outputfile.xml</pre> <h3>copac2xml</h3>
<p><b>copac2xml</b>converts a COPAC formatted reference file to a MODS XML-intermediate bibliography file.</p> <h3>end2xml</h3>
<p><b>end2xml</b> converts a text endnote-formatted reference file to an XML-intermediate bibliography file. This program will not work on the binary library; the file needs to be exported first. Endnote tagged formats (&quot;Refer&quot; format export) look like Example 1, “Example refer format file”. There are very nice instructions for making sure that you are properly exporting this at <b>http://www.sonnysoftware.com/endnoteimport.html</b>[5]</p>
<p>Usage for <b>end2xml</b> is the same as <b>bib2xml</b>.</p>
 <pre>end2xml endnote_file.end &gt; output_file.xml</pre> <h3>ebi2xml</h3>
<p><b>ebi2xml</b> converts a EBI XML file to a MODS XML-intermediate bibliography file.</p> <h3>endx2xml</h3>
<p><b>endx2xml</b> converts a EndNote-XML exported reference file to a MODS XML-intermediate bibliography file. This program will not work on the binary library; the file needs to be exported first.</p> <h3>isi2xml</h3>
<p><b>isi2xml</b> converts an ISI-web-of-science-formatted reference file to an XML-intermediate bibliography file.</p>
<p>Usage for <b>isi2xml</b> is the same as <b>bib2xml</b>.</p>
 <pre>isi2xml input_file.isi &gt; output_file.xml</pre> <h3>ris2xml</h3>
<p><b>ris2xml</b> converts a RIS-formatted reference file to an XML-intermediate bibliography file. <b>ris2xml</b> usage is as <b>end2xml</b> and <b>bib2xml</b></p>
 <pre>ris2xml ris_file.ris &gt;	output_file.xml</pre> <h3>wordbib2xml</h3>
<p><b>wordbib2xml</b> convert a Word2007-formatted reference file to an XML-intermediate bibliogrpahy file.</p> <h2>CONVERTING FROM MODS</h2> <h3>Overview</h3>
<table> <tr> <td><i>Command</i></td> <td><i>Description</i></td> </tr> <tr> <td>xml2ads</td> <td>convert MODS into the SAO/NASA ADS format</td> </tr> <tr> <td>xml2bib</td> <td>convert MODS into bibtex</td> </tr> <tr> <td>xml2end</td> <td>convert MODS into format for EndNote</td> </tr> <tr> <td>xml2isi</td> <td>convert MODS to ISI format</td> </tr> <tr> <td>xml2ris</td> <td>convert MODS into RIS format</td> </tr> <tr> <td>xml2wordbib</td> <td>convert MODS into Word 2007 bibliography format</td> </tr>
</table>
 <h3>Common Options Converting from MODS</h3>
<p>Note that <i>--output-encoding</i> refers to the input file</p>
<table> <tr> <td></td> <td></td> </tr> <tr> <td>-h</td> <td>--help</td> <td>display help</td> </tr> <tr> <td>-v</td> <td>--version</td> <td>display version</td> </tr> <tr> <td>-o</td> <td>--output-encoding</td> <td>interpret the input file as using the requested character set (use w/o argument for current list derived from character sets at <b>www.kostis.net</b>[4]) unicode is now a character set option</td> </tr> <tr> <td>-s</td> <td>--single-refperfile</td> <td>put one reference per file name by the reference number</td> </tr> <tr> <td>-nb</td> <td>--no-bom</td> <td>do not write Byte Order Mark if writing UTF8</td> </tr>
</table>
 <h3>xml2bib</h3>
<p><b>xml2bib</b> converts the MODS XML bibliography into a bibtex-formatted reference file. <b>xml2bib</b> usage is as for other tools</p>
 <pre>xml2bib xml_file.xml &gt; output_file.bib</pre> <p>Since the BibTeX reference format is fairly flexible and seems to have the greatest number of personal preferences, it has also accumulated a number of specific options that are not available for other formats.</p>
<p>Starting with 3.24, xml2bib output uses lowercase tags and mixed case reference types for better interaction with other software. The older behavior with all uppercase tags/reference types can still be generated using the command-line switch -U/--uppercase.</p>
<p><b>xml2bib-specific Options:</b> <br/>
</p> <table> <tr> <td></td> <td></td> </tr> <tr> <td>-fc</td> <td>--finalcomma</td> <td>add final comma in the bibtex output for those that want it</td> </tr> <tr> <td>-sd</td> <td>--singledash</td> <td>use one dash instead of two (longer dash in latex) between numbers in page output</td> </tr> <tr> <td>-b</td> <td>--brackets</td> <td>use brackets instead of quotation marks around field data</td> </tr> <tr> <td>-w</td> <td>--whitespace</td> <td>add beautifying whitespace to output</td> </tr> <tr> <td>-U</td> <td>--uppercase</td> <td>use all uppercase for tags (field names) and reference types (pre-3.24 behavior)</td> </tr> <tr> <td>-sk</td> <td>--strictkey</td> <td>only use alphanumeric characters for bibtex citation keys</td> </tr>
</table>
 <h3>xml2ads</h3>
<p><b>xml2ads</b> converts the MODS XML bibliography to the Smithsonian Astrophysical Observatory (SAO)/National Aeronautics and Space Administration (NASA) Astrophyics Data System or <b>ADS reference format</b>[6] (which is very similar to the tagged Endnote style). <b>xml2ads</b> usage is as for other tools</p>
 <pre>xml2ads xml_file.xml &gt; output_file.ads</pre> <h3>xml2ris</h3>
<p><b>xml2ris</b> converts the MODS XML bibliography to RIS-formatted bibliography file. <b>xml2ris</b> usage is as for other tools</p>
 <pre>xml2ris xml_file.xml &gt; output_file.ris</pre> <h3>xml2end</h3>
<p><b>xml2end</b> converts the MODS XML bibliography to tagged Endnote (refer-format) bibliography file. <b>xml2end</b> usage is as for other tools</p>
 <pre>xml2end xml_file.xml &gt;  output_file.end</pre> <h3>xml2wordbib</h3>
<p><b>xml2wordbib</b> converts the MODS XML bibliography to Word 2007-formatted XML bibliography file. <b>xml2wordbib</b> usage is as for other tools</p>
 <pre>xml2wordbib xml_file.xml &gt;  output_file.word.xml</pre> <p><b>xml2wordbib</b> was called xml2word in versions of bibutils prior to 3.40. It was renamed to avoid confusion with other tools. Hopefully this will not break too many scripts already in use.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Example refer format file</b></p>
 <pre>%0 Journal Article 
%A C. D. Putnam
%A C. S. Pikaard 
%D 1992 
%T Cooperative binding of the Xenopus RNA polymerase I 
   transcription factor xUBF to repetitive ribosomal gene enhancers 
%J Mol Cell Biol 
%V 12 
%P 4970-4980 
%F Putnam1992
	</pre> <h3>xml2bib Output Variations</h3>
<p><b>Example 2. Default</b></p>
 <pre>	      @Article{Putnam1992, 
	      author=&quot;C. D. Putnam
	      and C. S. Pikaard&quot;,
	      year=&quot;1992&quot;,
	      month=&quot;Nov&quot;,
	      title=&quot;Cooperative binding of the 
	      Xenopus RNA polymerase I transcription 
	      factor xUBF to repetitive ribosomal 
	      gene enhancers&quot;,
	      journal=&quot;Mol Cell Biol&quot;,
	      volume=&quot;12&quot;,
	      pages=&quot;4970--4980&quot;,
	      number=&quot;11&quot;}
	    </pre> <p><b>Example 3. Final Comma</b></p>
 <pre>	      @Article{Putnam1992,
	      author=&quot;C. D. Putnam
	      and C. S. Pikaard&quot;,
	      year=&quot;1992&quot;,
	      month=&quot;Nov&quot;,
	      title=&quot;Cooperative binding of the 
	      Xenopus RNA polymerase I transcription 
	      factor xUBF to repetitive ribosomal 
	      gene enhancers&quot;,
	      journal=&quot;Mol Cell Biol&quot;,
	      volume=&quot;12&quot;,
	      pages=&quot;4970--4980&quot;,
	      number=&quot;11&quot;,}
	    </pre> <p><b>Example 4. Single Dash</b></p>
 <pre>	      @Article{Putnam1992,
	      author=&quot;C. D. Putnam
	      and C. S. Pikaard&quot;,
	      year=&quot;1992&quot;,
	      month=&quot;Nov&quot;,
	      title=&quot;Cooperative binding of the 
	      Xenopus RNA polymerase I transcription 
	      factor xUBF to repetitive ribosomal 
	      gene enhancers&quot;,
	      journal=&quot;Mol Cell Biol&quot;,
	      volume=&quot;12&quot;,
	      pages=&quot;4970-4980&quot;,
	      number=&quot;11&quot;}
	    </pre> <p><b>Example 5. Whitespace</b></p>
 <pre>@Article{Putnam1992,
  author =      &quot;C. D. Putnam
                and C. S. Pikaard&quot;,
  year =        &quot;1992&quot;,
  month =       &quot;Jan&quot;,
  title =       &quot;Cooperative binding of 
the Xenopus RNA polymerase I transcription 
factor xUBF to repetitive ribosomal gene 
enhancers&quot;,
  journal =     &quot;Mol Cell Biol&quot;,
  volume =      &quot;12&quot;,
  pages =       &quot;4970--4980&quot;
}</pre> <p><b>Example 6. Brackets</b></p>
 <pre>	    @Article{Putnam1992,
	    author={Putnam, C. D.
	    and Pikaard, C. S.},
	    title={Cooperative binding of the Xenopus 
	    RNA polymerase I transcription factor xUBF 
	    to repetitive ribosomal gene enhancers},
	    journal={Mol Cell Biol},
	    year={1992},
	    month={Nov},
	    volume={12},
	    number={11},
	    pages={4970--4980}
	    }
	  </pre> <p><b>Example 7. Uppercase</b></p>
 <pre>	      @ARTICLE{Putnam1992,
	      AUTHOR=&quot;Putnam, C. D.
	      and Pikaard, C. S.&quot;,
	      TITLE=&quot;Cooperative binding of the Xenopus
	      RNA polymerase I transcription factor xUBF
	      to repetitive ribosomal gene enhancers&quot;,
	      JOURNAL=&quot;Mol Cell Biol&quot;,
	      YEAR=&quot;1992&quot;,
	      MONTH=&quot;Nov&quot;,
	      VOLUME=&quot;12&quot;,
	      NUMBER=&quot;11&quot;,
	      PAGES=&quot;4970--4980&quot;
	      }
	    </pre> <h2>LICENSE</h2>
<p>All versions of bibutils are released under the GNU General Public License (GPL). In a nutshell, feel free to download, run, and modify these programs as required. If you re-release these, you need to release the modified version of the source. (And I'd appreciate patches as well...if you care enough to make the change, then I'd like to see what you're adding or fixing.)</p>
<p><b>Chris Putnam, Ludwig Institute for Cancer Research</b>[7]</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2021 David Bremner (Manual) <br/> Copyright © 2021 Christopher Putnam (Software and Manual) <br/>
</p>
<p>This manual page is distributed under the terms of version 2 of the GNU General Public License.</p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Library of Congress</dd>
</dl>
<p>http://www.loc.gov</p>
<dl> 
<dt> 2.</dt> 
<dd>Metadata Object Description Schema (MODS)</dd>
</dl>
<p>http://www.loc.gov/standards/mods/</p>
<dl> 
<dt> 3.</dt> 
<dd>COPAC</dd>
</dl>
<p>http://copac.ac.uk/</p>
<dl> 
<dt> 4.</dt> 
<dd>www.kostis.net</dd>
</dl>
<p>http://www.kostis.net/</p>
<dl> 
<dt> 5.</dt> 
<dd>http://www.sonnysoftware.com/endnoteimport.html</dd>
</dl>
<p>http://www.sonnysoftware.com/endnoteimport.html</p>
<dl> 
<dt> 6.</dt> 
<dd>ADS reference format</dd>
</dl>
<p>http://doc.adsabs.harvard.edu/abs_doc/help_pages/taggedformat.html</p>
<dl> 
<dt> 7.</dt> 
<dd>Chris Putnam, Ludwig Institute for Cancer Research</dd>
</dl>
<p>http://www.sourceforge.net/p/bibutils/home/Bibutils</p>
