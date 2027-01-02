---
title: "cif_filter(1)"
name: "cif_filter"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_filter/"
description: "cif_filter – parse a CIF file and print out essential data values in the CIF format, the COD CIF style. This script has also many capabilities -- it can restore space group symbols from symmetry operators (consulting..."
---

<p>cif_filter – parse a CIF file and print out essential data values in the CIF format, the COD CIF style. This script has also many capabilities -- it can restore space group symbols from symmetry operators (consulting predefined tables), parse and tidy-up _chemical_formula_sum, compute cell volume, exclude unknown or &quot;empty&quot; tags, and add specified bibliography data.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_filter --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Parse a CIF file and print out essential data values in the CIF format, the COD CIF style.</p>
<p>This script has also many capabilities -- it can restore space group symbols from symmetry operators (consulting predefined tables), parse and tidy-up _chemical_formula_sum, compute cell volume, exclude unknown or &quot;empty&quot; tags, and add specified bibliography data.</p>
 <h2>OPTIONS</h2>
<p>-a, --authors 'John Doe; Jane Doe; Joe Bloggs'</p>
<p>-j, --journal 'Acta Cryst. A'</p>
<p>-v, --volume 36</p>
<p>-i, --issue 1</p>
<p>-p, --page 123</p>
<p>--start-page 123</p>
<p>-e, --end-page 132</p>
<p>-y, --year 1999</p>
<p>-D, --doi 10.1010/xyz9999 <br/> Specify bibliographic data to be included into the output.</p>

<p>-B, --bibliography bibliography.cif</p>
<p>--bibliography bibliography.mrk <br/> Provide a bibliography file with the bibliographic <br/> information to be included into the output. The <br/> bibliography information can be provided in CIF format <br/> or in a XML-like .mrk file with data items between <br/> &lt;authors&gt;, &lt;journal&gt;, &lt;volume&gt;, &lt;issue&gt;, &lt;year&gt;, <br/> &lt;pages&gt;123-132&lt;/pages&gt; tags.</p>

<p>--leave-bibliography <br/> Combine bibliographies from various sources. Values of lower <br/> precedence are overwritten, but never deleted. List of <br/> bibliography sources in order of increasing precedence: <br/> 1) the bibliography tags of the original CIF file; <br/> 2) the optional bibliography file; <br/> 3) the user specified command line options.</p>
<p>--discard-bibliography <br/> Only retain the bibliography tags from the bibliography <br/> source of highest precedence (see '--leave-bibliography' <br/> option). Default.</p>
<p>--leave-title <br/> Do not delete the publication title obtained from the <br/> source of lower precedence, even if the <br/> '--discard-bibliography' option is enabled.</p>

<p>-g, --global-priority <br/> Assume bibliography found in 'data_global' data block <br/> has precedence over bibliographies found in all the other <br/> data blocks.</p>
<p>-g-, --no-global-priority <br/> Assume bibliography found in 'data_global' data block <br/> does not have precedence over bibliographies found in <br/> all the other data blocks. Only missing bibliographic <br/> information will be copied from the 'data_global' data <br/> block. Default.</p>

<p>--exclude-publication-details <br/> Exclude potentially copyrighted and irrelevant tags. <br/> Default.</p>
<p>--no-exclude-publication-details,</p>
<p>--dont-exclude-publication-details <br/> Do not exclude potentially copyrighted and irrelevant tags.</p>

<p>-h, --add-cif-header header_file.cif <br/> Prepend each of the output files with the comments from <br/> the beginning of the specified file.</p>

<p>-s, --estimate-space-group, --estimate-spacegroup <br/> Estimate space group symbols from the symmetry operators <br/> in the input.</p>
<p>-s-, --no-estimate-space-group, --dont-estimate-space-group,</p>
<p>--no-estimate-spacegroup, --dont-estimate-spacegroup <br/> Do not estimate space group symbols from the symmetry <br/> operators in the input. Default.</p>

<p>--keep-unrecognised-space-groups, --keep-unrecognised-spacegroups <br/> This option is a modifier for the '--estimate-space-group' <br/> option. Leave tags with unrecognised space group information <br/> as they are.</p>
<p>--no-keep-unrecognised-space-groups, --dont-keep-unrecognised-space-groups,</p>
<p>--no-keep-unrecognised-spacegroups, --dont-keep-unrecognised-spacegroups <br/> This option is a modifier for the '--estimate-space-group' <br/> option. Replace the values of tags with unrecognised space <br/> group information with unknown values (represented as '?') <br/> and store the unrecognised space group information in <br/> '_cod_original_sg_*' tags. Default.</p>

<p>--reformat-space-group, --reformat-spacegroup <br/> Correct the formatting of Hermann-Mauguin symmetry <br/> space group symbol.</p>
<p>--dont-reformat-space-group, --leave-space-group</p>
<p>--dont-reformat-spacegroup, --leave-spacegroup <br/> Leave the Hermann-Mauguin symmetry space group symbol <br/> as is. Default.</p>

<p>--exclude-empty-tags <br/> Remove data items that contain only empty values. <br/> A value is considered empty if it is equal to a <br/> single question mark ('?') or a single period ('.').</p>
<p>--no-exclude-empty-tags, --dont-exclude-empty-tags <br/> Disable the '--exclude-empty-tags' option. Default.</p>

<p>--placeholder-tag-list '_chemical_name_common,_chemical_name_systematic' <br/> A comma-separated list of data items that should be <br/> checked for placeholder values. Default: <br/> '_chemical_name_common,_chemical_name_systematic'.</p>
<p>--exclude-placeholder-tags <br/> Remove data items that contain common placeholder values <br/> (i.e. multiline value consisting only of white spaces <br/> and question marks. Only data items specified using <br/> the --placeholder-tag-list are affected by this option.</p>
<p>--no-exclude-placeholder-tags, --dont-exclude-placeholder-tags <br/> Disable the '--exclude-placeholder-tags' option. Default.</p>

<p>--exclude-redundant-chemical-names <br/> Remove data items related to various chemical names <br/> (systematic, common, mineral) if the stored values <br/> match the chemical formula.</p>
<p>--no-exclude-redundant-chemical-names,</p>
<p>--dont-exclude-redundant-chemical-names <br/> Disable the '--exclude-redundant-chemical-names' option. <br/> Default.</p>

<p>--exclude-empty-non-loop-tags <br/> Remove tags that contain empty values and are not <br/> contained within the CIF loop_ structure. For the <br/> definition of empty values, see '--exclude-empty-tags' <br/> option. This option does not override the <br/> '--exclude-empty-tags' option.</p>
<p>--no-exclude-non-loop-empty-tags,</p>
<p>--dont-exclude-non-loop-empty-tags <br/> Disable the '--exclude-empty-non-loop-tags' option. <br/> Default.</p>

<p>--exclude-unknown-tags <br/> Remove tags that contain only unknown values. A value is <br/> considered unknown if it is equal to a single question <br/> mark ('?').</p>
<p>--no-exclude-unknown-tags, --dont-exclude-unknown-tags <br/> Disable the '--exclude-unknown-tags' option. Default.</p>

<p>--exclude-unknown-non-loop-tags <br/> Remove tags that contain unknown values and are not <br/> contained within the CIF loop_ structure. For the <br/> definition of unknown values, see '--exclude-unknown-tags' <br/> option. This option does not override the <br/> '--exclude-unknown-tags' option.</p>
<p>--no-exclude-non-loop-unknown-tags,</p>
<p>--dont-exclude-non-loop-unknown-tags <br/> Disable the '--exclude-unknown-non-loop-tags' option. <br/> Default.</p>

<p>-x, --extra-tag-list tag-list.lst <br/> Add additional tags to the list of recognised CIF tags. <br/> These extra tags are presented in a separate file, one <br/> tag per line.</p>

<p>--exclude-misspelled-tags <br/> Remove tags that were not present in the recognised tag list.</p>
<p>--no-exclude-misspelled-tags,</p>
<p>--dont-exclude-misspelled-tags <br/> Disable the '--exclude-misspelled-tags' option. Default.</p>

<p>--parse-formula-sum <br/> Parse '_chemical_formula_sum' tag value and reformat it <br/> according to the Hill system ordering. If the original and <br/> reformatted formulae differ, replace the original value <br/> with the reformatted one and store the original value as <br/> the '_cod_original_formula_sum' tag value.</p>
<p>--no-parse-formula-sum, --dont-parse-formula-sum <br/> Do not parse '_chemical_formula_sum' tag value. <br/> Default.</p>

<p>--fix-syntax-errors <br/> Try to fix syntax errors in the input CIF files that can <br/> be corrected unambiguously.</p>
<p>--no-fix-syntax-errors, --dont-fix-syntax-errors <br/> Do not try to fix syntax errors in input CIF files. Default.</p>

<p>--retain-tag-order <br/> Print tags in the same order they appeared in the <br/> original file.</p>
<p>--dont-retain-tag-order <br/> Disregard original tag order while printing the tags. <br/> Default.</p>

<p>--preserve-loop-order <br/> Print loops in the same order they appeared in the original <br/> file.</p>
<p>--use-internal-loop-order <br/> Disregard original loop order while printing the tags. <br/> Default.</p>

<p>--calculate-cell-volume <br/> Calculate the unit cell volume from the cell constants. <br/> If the calculated value differs from the one already <br/> present in the CIF, replace the original value with <br/> the calculated one and store the original value as <br/> the '_cod_original_cell_volume' tag value.</p>
<p>--dont-calculate-cell-volume <br/> Do not calculate unit cell volume from the cell constants. <br/> Default.</p>

<p>--original-filename data_source.cif <br/> Use the provided string as the name of the original file. <br/> (see --record-original-filename).</p>
<p>--clear-original-filename <br/> Do not use any previously provided strings as the name of <br/> the original file.</p>
<p>--record-original-filename <br/> Record the original filename and the original data block <br/> name for each data block as the '_cod_data_source_*' tag <br/> values.</p>
<p>--dont-record-original-filename <br/> Do not record the original filename and the original data <br/> block name. Default.</p>

<p>-S, --start-data-block-number 1234567 <br/> Use the provided number as the start number when renaming <br/> data blocks. Default: '7000001'. Setting this option <br/> enables the '-R' option.</p>
<p>-d, --datablock-format '%07d' <br/> Use the provided format to determine new data block names <br/> from the provided data block numbers. Default: '%07d'.</p>
<p>-R, --renumber-data-blocks <br/> Rename all data blocks. The new names are constructed by <br/> taking a start number (specified by the '-S' option), <br/> applying the string format (specified by the '-d' option) <br/> and then incrementing the start number for each sequential <br/> data block.</p>
<p>-R-, --dont-renumber-data-blocks <br/> Do not rename data blocks. Default. Enabling this option <br/> sets the '-S' option to default value.</p>

<p>--original-filename-tag _cod_data_source_file</p>
<p>--original-data-block-tag _cod_data_source_block <br/> Use the provided tags to record original filename/data <br/> block name. Default: '_cod_data_source_file' and <br/> '_cod_data_source_block'.</p>

<p>--database-code-tag _cod_database_code <br/> Use the provided tag while adding or updating <br/> the database code upon renaming the data blocks. <br/> Default: '_cod_database_code'.</p>
<p>--update-database-code <br/> Update the database code tag value upon renaming <br/> the data blocks. Default.</p>
<p>--dont-update-database-code <br/> Do not update the database code tag value upon renaming <br/> the data blocks.</p>

<p>--use-datablocks-without-coordinates,</p>
<p>--use-all-datablocks <br/> Do not remove data blocks without coordinates.</p>
<p>--no-use-datablocks-without-coordinates,</p>
<p>--do-not-use-datablocks-without-coordinates,</p>
<p>--dont-use-datablocks-without-coordinates,</p>
<p>--skip-datablocks-without-coordinates <br/> Remove data blocks without coordinates. Default.</p>

<p>--use-datablocks-with-structure-factors <br/> Do not remove data blocks with structure factors (Fobs). <br/> Default.</p>
<p>--no-use-datablocks-with-structure-factors,</p>
<p>--dont-use-datablocks-with-structure-factors,</p>
<p>--skip-datablocks-with-structure-factors <br/> Filter out data blocks with structure factors (Fobs).</p>

<p>--folding-width 78 <br/> Specify the length of the longest unfolded line. <br/> Default: 76.</p>

<p>--fold-title <br/> Folds the title, if longer than folding width.</p>
<p>--dont-fold-title <br/> Do not fold the title. Default.</p>

<p>--fold-long-fields <br/> Fold fields, longer than folding width.</p>
<p>--dont-fold-long-fields <br/> Do not fold fields. Default.</p>

<p>--use-perl-parser <br/> Use Perl parser for CIF parsing.</p>
<p>--use-c-parser <br/> Use Perl &amp; C parser for CIF parsing. Default.</p>

<p>--cif-input <br/> Use CIF format for input. Default.</p>
<p>--json-input <br/> Use JSON format for input.</p>
<p>--cif-output <br/> Use CIF format for output. Default.</p>
<p>--json-output <br/> Use JSON format for output.</p>
<p>--cif <br/> Use CIF format for both input and output. Default.</p>
<p>--json <br/> Use JSON format for both input and output.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_filter bugs using e-mail: cod-bugs@ibt.lt</p>
