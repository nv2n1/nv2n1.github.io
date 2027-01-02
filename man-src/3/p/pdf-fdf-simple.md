---
title: "PDF::FDF::Simple(3)"
name: "pdf-fdf-simple"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-fdf-simple/"
description: "PDF::FDF::Simple – Read and write (Acrobat) FDF files."
---

<p>PDF::FDF::Simple – Read and write (Acrobat) FDF files.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $fdf = new PDF::FDF::Simple ({ filename =&gt; '/tmp/test.fdf' });
  $fdf-&gt;skip_undefined_fields (1);
  $fdf-&gt;content ({
                  'name'                 =&gt; 'Fred Madison',
                  'organisation'         =&gt; 'Luna Lounge Ltd.',
                  'dotted.field.name'    =&gt; 'Hello world.',
                  'language.radio.value' =&gt; 'French',
                  'my.checkbox.value'    =&gt; 'On',   # 'On' / 'Off'
                 });
  $fdf-&gt;save or print $fdf-&gt;errmsg;
  $fdf-&gt;save ('otherfile.fdf');
  my $fdfcontent = $fdf-&gt;load;
  $fdfcontent = $fdf-&gt;load ($fdfstring);
  print $fdf-&gt;{'organisation'};
  print $fdf-&gt;{'dotted.field.name'};
  print $fdf-&gt;as_string;
  print "Corresponding PDF (attribute /F): ".$fdf-&gt;attribute_file."\n";
  print "IDs (attribute /ID): ";
  print $_ foreach @{$fdf-&gt;attribute_id}; print "\n";</code></pre><h2>DESCRIPTION</h2>
<p>Helps creating and extracting the content of FDF files. It is meant to be a simple replacement for the Adobe FdfToolkit. Therefore some of it's behavior, especially handling of diverse whitespace/newline artefacts is orientated on FdfToolkit's handling.</p>
<p>After the extraction process the content is available within a hash reference.</p>
<p>For creating FDF files it currently only supports setting text values. Anyway, this should be enough to create FDF files for text fields, text areas, checkboxes and radio buttons.</p>
<p>PDF::FDF::Simple uses Parse::RecDescent and understands both, the &quot;Kids&quot; notation and the &quot;dotted&quot; notation for field names. Saving will always use the &quot;dotted&quot;- notation.</p> <h3>Text fields / Text areas</h3>
<p>Text fields and text areas are simply filled with the given text.</p> <h3>Radio button groups</h3>
<p>In a radio button group the entry that matches exactly the field value is selected. The entries and their values are defined in the PDF where the FDF is loaded into.</p> <h3>Checkboxes</h3>
<p>In the PDF document into which the FDF is loaded a checkbox field is set to checked/unchecked with field values 'On' or 'Off', respectively.</p> <h2>API Methods</h2> <h3>new</h3>
<p>Constructor. Takes a hash reference for arguments.</p> <h3>skip_undefined_fields</h3>
<p>Option, default is 0. If set to a true value (e.g., 1), then fields whose value is undefined are not contained in generated fdf. By default undefined field values are converted to empty string ('').</p> <h3>filename</h3>
<p>Get/set target filename (string).</p> <h3>content</h3>
<p>Get/set content of fields (hashref).</p> <h3>attribute_file</h3>
<p>Get/set the corresponding PDF filename of the form. This method corresponds to the /F attribute in FDF content.</p> <h3>attribute_ufile</h3>
<p>Get/set the corresponding PDF filename of the form. This method corresponds to the /UF attribute in FDF content. It is not perfectly clear whether the /UF means the same as /F. It was used when Acrobat 8 appeared, but it seems to be not documented. I named it just &quot;ufile&quot; due to lack of better knowledge.</p> <h3>attribute_id</h3>
<p>Get/set the list (array reference) of form IDs. This method corresponds to the /ID attribute in FDF content.</p> <h3>load</h3>
<p>Load an existing FDF file named via &quot;filename&quot; and stores the information in a hashref (see also &quot;content&quot;).</p>
<p>An optional parameter can be given that contains FDF content. In that case it is not read from file &quot;filename&quot;.</p> <h3>save (optional_filename)</h3>
<p>Save the FDF content into a file, using either the directly given &quot;optional_filename&quot; parameter or (if &quot;optional_filename&quot; is not given) the filename that was set via &quot;filename&quot;.</p> <h3>as_string</h3>
<p>Returns the FDF content as scalar string, so you can work with it without the need to save into file.</p> <h3>errmsg</h3>
<p>Get/set error message. Will be set internally when an error occured. Just read it, setting it is useless.</p> <h2>Internal Methods</h2>
<p>Those methods are used internally and can be overwritten in derived classes. You shouldn't use them directly.</p> <h3>_pre_init</h3>
<p>Overwritable method for setting default values for initialization before overtaking constructor params.</p> <h3>_post_init</h3>
<p>Overwritable method for setting default values for initialization after overtaking constructor params and building Parse::RecDescent grammar.</p> <h3>init</h3>
<p>Takes over the values from the given constructor hash.</p> <h3>_fdf_header</h3>
<p>Returns a string which will be written before all field data.</p> <h3>_fdf_footer</h3>
<p>Returns a string which will be written after all field data.</p> <h3>_quote</h3>
<p>Does all quoting for field value strings.</p> <h3>_fdf_field_formatstr</h3>
<p>Returns a format string for use in sprintf that creates key/value pairs.</p> <h3>_map_parser_output</h3>
<p>Puts the Parse::RecDescent output from a nested hash into a simple hash and returns its reference.</p> <h2>PREREQUISITES</h2>
<ul> <li>Parse::RecDescent (VERSION 1.94)</li> <li>Class::Accessor</li>
</ul> <h2>A COMMENT ABOUT PARSING</h2>
<p>For whose who are interested, the grammar doesn't implement a fully PDF or FDF specification (FDF is just a subset of PDF). The approach is rather pragmatic. It only searches for /Fields and tries to ignore the surrounding rest. This &quot;works for me&quot; (TM) but it doesn't guarantee that all possible FDFs can be parsed. If you have a strange FDF that cannot be parsed please send it to me with the expected content description or extend the parser by yourself and send me a patch.</p> <h2>AUTHOR</h2>
<ul> <li>Steffen Schwigon &lt;ss5@renormalist.net&gt;,</li> <li>Tim Schreier</li>
</ul> <h2>REPOSITORY</h2>
<p>The public repository is hosted on github:</p>

<pre>  git clone git://github.com/renormalist/pdf-fdf-simple.git
</pre> <h2>LICENSE</h2>
<p>Copyright (c) 2004 .. 2008 Steffen Schwigon. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>FEEDBACK</h2>
<p>I am interested in comments/enhancements/bugreports. Drop me &lt;ss5@renormalist.net&gt; a mail if you use this module.</p>
