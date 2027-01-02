---
title: "cif_hkl_COD_number(1)"
name: "cif_hkl_cod_number"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_hkl_cod_number/"
description: "cif_hkl_COD_number – parse a CIF file and print out the essential information in the COD CIF format"
---

<p>cif_hkl_COD_number – parse a CIF file and print out the essential information in the COD CIF format</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_hkl_COD_number --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Parse a CIF file and print out the essential information in the COD CIF format</p>
 <h2>OPTIONS</h2>
<p>-h, --add-cif-header header_file.cif <br/> Prepend each of the output files with the comments <br/> from the beginning of the specified file.</p>

<p>--exclude-empty-tags <br/> Remove tags that contain only empty values. A value is <br/> considered empty if it equal to a single question mark ('?') <br/> or a single period ('.').</p>
<p>--dont-exclude-empty-tags, --no-exclude-empty-tags <br/> Disable the '--exclude-empty-tags' option (default).</p>

<p>-x, --extra-tag-list tag-list.lst <br/> Add additional tags to the list of recognised CIF tags. <br/> These extra tags are presented in a separate file, one <br/> tag per line.</p>
<p>--exclude-misspelled-tags <br/> Remove tags that were not present in the recognised <br/> tag list.</p>
<p>--dont-exclude-misspelled-tags,</p>
<p>--no-exclude-misspelled-tags <br/> Disable the '--exclude-misspelled-tags' option.</p>

<p>--preserve-loop-order <br/> Print loops in the same order they appeared in the <br/> original file.</p>
<p>--use-internal-loop-order <br/> Disregard original loop order while printing the tags <br/> (default).</p>

<p>--original-filename data_source.cif <br/> Use the provided string as the name of the original file. <br/> (see --record-original-filename).</p>
<p>--clear-original-filename <br/> Do not use any previously provided strings as the name <br/> of the original file.</p>
<p>--record-original-filename <br/> Record the original filename and the original data <br/> block name for each data block as the '_cod_data_source_*' <br/> tag values.</p>
<p>--dont-record-original-filename <br/> Do not record the original filename and the original <br/> data block name (default).</p>

<p>-S, --start-data-block-number 1234567 <br/> Use the provided number as the start number when <br/> renaming data blocks (default: '7000001'). Setting <br/> this option enables the '-R' option.</p>
<p>-d, --data-block-format '%07d' <br/> Use the provided format to determine new data block <br/> names from the provided data block numbers <br/> (default: '%07d').</p>
<p>-R, --renumber-data-blocks <br/> Rename all data blocks. The new names are constructed <br/> by taking a start number (specified by the '-S' option), <br/> applying the string format (specified by the '-d' option) <br/> and then incrementing the start number for each <br/> sequential data block.</p>
<p>-R-, --dont-renumber-data-blocks <br/> Do not rename data blocks (default). Enabling this <br/> option sets the '-S' option to default value.</p>

<p>--folding-width 76 <br/> Specify the length of the longest unfolded line.</p>

<p>--fold-title</p>
<p>--dont-fold-title <br/> Folds the title, if longer than folding width. <br/> Default: off.</p>

<p>--fold-long-fields</p>
<p>--dont-fold-long-fields <br/> Fold fields, longer than folding width. Default: off.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_hkl_COD_number bugs using e-mail: cod-bugs@ibt.lt</p>
