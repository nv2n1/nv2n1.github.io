---
title: "cif_validate(1)"
name: "cif_validate"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_validate/"
description: "cif_validate – validate CIF files against CIF dictionaries (DDL1 or DDLm)."
---

<p>cif_validate – validate CIF files against CIF dictionaries (DDL1 or DDLm).</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_validate --dictionaries 'cif_core.dic,cif_cod.dic' --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Validate CIF files against CIF dictionaries (DDL1 or DDLm).</p>
 <h2>OPTIONS</h2>
<p>-d, --dictionaries 'cif_core.dic,cif_cod.dic' <br/> A list of CIF dictionaries that the CIF files should <br/> be validated against. May include DDL1 and DDLm <br/> dictionaries. The order of DDL1 dictionaries <br/> in the list is important (see --ddl1-dictionaries). <br/> List elements are separated either by ',' or by ' '. <br/> To include dictionaries with filenames containing <br/> these symbols, the --add-dictionary option should <br/> be used.</p>
<p>-D, --add-dictionary 'cif new dictionary.dic' <br/> Add an additional CIF dictionary to the end of the list.</p>
<p>--clear-dictionaries <br/> Remove all CIF dictionaries from the list.</p>

<p>--ddl1-dictionaries 'cif_core.dic,cif_cod.dic' <br/> A list of DDL1 dictionaries that the CIF files should <br/> be validated against. The order of dictionaries in <br/> the list is important as it determines the dictionary <br/> merge order. The first DDL1 dictionary serves as the <br/> base while the remaining ones are merged sequentially <br/> using the OVERLAY mode. DDL1 dictionaries provided in <br/> the generic dictionary list (see --dictionaries) are <br/> appended to the end of this list. <br/> List elements are separated either by ',' or by ' '. <br/> To include dictionaries with filenames containing <br/> these symbols, the --ddl1-add-dictionary option <br/> should be used.</p>
<p>--ddl1-add-dictionary <br/> Add an additional dictionary to the end of DDL1 <br/> dictionary list.</p>
<p>--ddl1-clear-dictionaries <br/> Remove all dictionaries from the DDL1 dictionary list.</p>

<p>--merge-ddl1-dictionaries <br/> Merge all DDL1 dictionaries into a single virtual <br/> dictionary prior to validation. Default.</p>
<p>--no-merge-ddl1-dictionaries <br/> Do not merge DDL1 dictionaries into a single virtual <br/> dictionary prior to validation. Using this option <br/> may result in incorrect validation results.</p>

<p>--ddlm-dictionaries <br/> A list of DDLm dictionaries that the CIF files should <br/> be validated against. DDLm dictionaries provided in <br/> the generic dictionary list (see --dictionaries) are <br/> appended to the end of this list. <br/> List elements are separated either by ',' or by ' '. <br/> To include dictionaries with filenames containing <br/> these symbols, the --ddlm-add-dictionary option <br/> should be used.</p>
<p>--ddlm-add-dictionary <br/> Add an additional dictionary to the end of DDLm <br/> dictionary list.</p>
<p>--ddlm-clear-dictionaries <br/> Remove all dictionaries from the DDLm dictionary list.</p>

<p>-I, --add-ddlm-import-path './ddlm/cod/' <br/> Prepend an additional directory to the dictionary <br/> import path. The dictionary import path specifies <br/> a list of directories in which to look for files <br/> that are imported by DDLm-compliant CIF dictionaries. <br/> Directories provided using this option are assigned <br/> the highest priority and are searched prior to <br/> the directories listed in the COD_TOOLS_DDLM_IMPORT_PATH <br/> environment variable or the default import path <br/> (directory of the importing dictionary).</p>

<p>--clear-ddlm-import-path <br/> Remove all directories from the dictionary import path <br/> that were added using the --add-ddlm-import-path option. <br/> Neither COD_TOOLS_DDLM_IMPORT_PATH environment variable <br/> nor the default import path is affected by this option.</p>
<p>--max-message-count 5 <br/> Maximum number of validation messages that are reported <br/> for each unique combination of validation criteria and <br/> validated data items. Provide a negative value (e.g. -1) <br/> to output all of the generated validation messages. <br/> Default: -1.</p>

<p>--range-su-multiplier 3.5 <br/> Multiplier that should be applied to the standard <br/> uncertainty (s.u.) when determining if a numeric <br/> value resides in the specified range. For example, <br/> a multiplier of 3.5 means that the value is treated <br/> as valid if it falls in the interval of <br/> [lower bound - 3.5 * s.u.; upper bound + 3.5 * s.u.]. <br/> Default: 3.</p>

<p>--treat-as-set _atom_site_refinement_flags <br/> Treat values of given data items as a set. Due to <br/> historical reasons data values of some data items <br/> are sometimes formed by concatenating several of <br/> the available enumeration values. Any number of data <br/> items can be provided in the following way: <br/> cif_validate --treat-as-set _tag_1 --treat-as-set _tag_2 <br/> Default: '_atom_site_refinement_flags'.</p>
<p>--no-treat-as-set <br/> Do not treat values of any data items as sets. <br/> (see --treat-as-set).</p>

<p>--report-deprecated <br/> Report the presence of data items that are marked as <br/> deprecated in the dictionaries. Data item deprecation <br/> usually means that it has been replaced with other <br/> data items.</p>
<p>--no-report-deprecated, --ignore-deprecated <br/> Do not report presence of data items that are marked <br/> as deprecated in the dictionaries. Default.</p>

<p>--report-local-tags <br/> Report the presence of local data items.</p>
<p>--no-report-local-tags, --ignore-local-tags <br/> Do not report the presence of local data items. Default.</p>

<p>--ignore-case <br/> Ignore letter case while validating enumeration values. <br/> For example, even though '_atom_site_adp_type' is <br/> restricted to values ('Uani', 'Uiso', 'Uovl', ...), <br/> value 'UANI' would still be treated as valid. <br/> Applies only to DDL1 dictionaries.</p>
<p>--respect-case, --case-sensitive, --dont-ignore-case <br/> Respect letter case while validating enumeration <br/> values. Default. <br/> Applies only to DDL1 dictionaries.</p>

<p>--allow-double-precision-notation <br/> Treat numbers expressed using the double precision <br/> notation (e.g. 0.42D+7) as proper numbers in a way <br/> that is compatible with DDL1, but not the CIF_1.1 <br/> syntax. <br/> Applies only to DDL1 dictionaries.</p>
<p>--no-allow-double-precision-notation <br/> Treat numbers expressed using the double precision <br/> notation (e.g. 0.42D+7) as character strings in a <br/> way compatible with the CIF_1.1 syntax, but does not <br/> cover the full extent of the DDL1 numbers variations. <br/> Default. <br/> Applies only to DDL1 dictionaries.</p>

<p>--report-missing-su <br/> Report measurand data items that are not accompanied by <br/> standard uncertainty values. This behaviour follows the <br/> requirements imposed by the DDLm reference dictionary <br/> prior to version 4.0.1. <br/> Applies only to DDLm dictionaries.</p>
<p>--no-report-missing-su, --ignore-missing-su <br/> Do not report measurand data items that are not <br/> accompanied by standard uncertainty values. This <br/> behaviour follows the requirements imposed by <br/> the DDLm reference dictionary since version 4.0.1. <br/> Default. <br/> Applies only to DDLm dictionaries.</p>

<p>--use-perl-parser <br/> Use Perl parser to parse CIF files.</p>
<p>--use-c-parser <br/> Use C parser to parse CIF files. Default.</p>

<p>-c, --always-continue <br/> Continue processing and return successful return status <br/> even if errors are diagnosed.</p>
<p>-c-, --always-die <br/> Stop and return error status if errors are diagnosed.</p>
<p>--continue-on-errors <br/> Do not terminate script if errors are raised.</p>
<p>--die-on-errors <br/> Terminate script immediately if errors are raised. <br/> Default.</p>
<p>--continue-on-warnings <br/> Do not terminate script if warnings are raised. Default.</p>
<p>--die-on-warnings <br/> Terminate script immediately if warnings are raised.</p>
<p>--continue-on-notes <br/> Do not terminate script if notes are raised. Default.</p>
<p>--die-on-notes <br/> Terminate script immediately if notes are raised.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>-v, --version <br/> Output version information and exit.</p>
 <h2>ENVIRONMENT</h2>
<p>COD_TOOLS_DDLM_IMPORT_PATH <br/> A list of directories in which to look for the <br/> DDLm-compliant CIF dictionaries that are imported <br/> by other DDLm-compliant CIF dictionaries. List <br/> elements are separated by the colon symbol (':'). <br/> Directories listed in COD_TOOLS_DDLM_IMPORT_PATH <br/> have a lower priority than those provided using <br/> the command line option (--add-dictionary-import-path), <br/> but higher than the default import path directory <br/> (directory of the importing dictionary).</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_validate bugs using e-mail: cod-bugs@ibt.lt</p>
