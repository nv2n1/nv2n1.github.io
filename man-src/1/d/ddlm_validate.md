---
title: "ddlm_validate(1)"
name: "ddlm_validate"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddlm_validate/"
description: "ddlm_validate – validate CIF files against DDLm-compliant CIF dictionaries."
---

<p>ddlm_validate – validate CIF files against DDLm-compliant CIF dictionaries.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ddlm_validate --dictionaries 'cif_core.dic,cif_cod.dic' --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Validate CIF files against DDLm-compliant CIF dictionaries.</p>
 <h2>OPTIONS</h2>
<p>-d, --dictionaries 'cif_core.dic,cif_cod.dic' <br/> A list of DDLm-compliant CIF dictionary files <br/> that the CIF files should be validated against. <br/> List elements are separated either by ',' or by ' '. <br/> To include dictionaries with filenames containing <br/> these symbols, the --add-dictionary option should <br/> be used.</p>
<p>-D, --add-dictionary 'cif new dictionary.dic' <br/> Add an additional CIF dictionary to the list.</p>
<p>--clear-dictionaries <br/> Remove all CIF dictionaries from the list.</p>

<p>-I, --add-ddlm-import-path './ddlm/cod/' <br/> Prepend an additional directory to the dictionary <br/> import path. The dictionary import path specifies <br/> a list of directories in which to look for files <br/> that are imported by DDLm-compliant CIF dictionaries. <br/> Directories provided using this option are assigned <br/> the highest priority and are searched prior to <br/> the directories listed in the COD_TOOLS_DDLM_IMPORT_PATH <br/> environment variable or the default import path <br/> (directory of the importing dictionary).</p>
<p>--clear-ddlm-import-path <br/> Remove all directories from the dictionary import path <br/> that were added using the --add-ddlm-import-path option. <br/> Neither COD_TOOLS_DDLM_IMPORT_PATH environment variable <br/> nor the default import path is affected by this option.</p>

<p>--max-message-count 5 <br/> Maximum number of validation messages that are reported <br/> for each unique combination of validation criteria and <br/> validated data items. Provide a negative value (e.g. -1) <br/> to output all of the generated validation messages <br/> Default: -1.</p>

<p>--range-su-multiplier 3.5 <br/> Multiplier that should be applied to the standard <br/> uncertainty (s.u.) when determining if a numeric <br/> value resides in the specified range. For example, <br/> a multiplier of 3.5 means that the value is treated <br/> as valid if it falls in the interval of <br/> [lower bound - 3.5 * s.u.; upper bound + 3.5 * s.u.]. <br/> Default: 3.</p>

<p>--treat-as-set _atom_site_refinement_flags <br/> Treat values of given data items as a set. Due to <br/> historical reasons data values of some data items <br/> are sometimes formed by concatenating several of <br/> the available enumeration values. Any number of data <br/> items can be specified in the following way: <br/> ddlm_validate --treat-as-set _tag_1 --treat-as-set _tag_2 <br/> Default: '_atom_site_refinement_flags' and <br/> '_atom_site.refinement_flags'.</p>
<p>--no-treat-as-set <br/> Do not treat values of any data items as sets. <br/> (see --treat-as-set).</p>

<p>--report-deprecated <br/> Report the presence of data items that are marked as <br/> deprecated in the dictionaries. Data item deprecation <br/> usually means that it has been replaced with an another <br/> data item.</p>
<p>--no-report-deprecated, --ignore-deprecated <br/> Do not report the presence of data items that are marked <br/> as deprecated in the dictionaries. Default.</p>

<p>--report-local-tags <br/> Report the presence of local data items.</p>
<p>--no-report-local-tags, --ignore-local-tags <br/> Do not report the presence of local data items. Default.</p>

<p>--report-missing-su <br/> Report measurand data items that are not accompanied by <br/> standard uncertainty values. This behaviour follows the <br/> requirements imposed by the DDLm reference dictionary <br/> prior to version 4.0.1.</p>
<p>--no-report-missing-su, --ignore-missing-su <br/> Do not report measurand data items that are not <br/> accompanied by standard uncertainty values. This <br/> behaviour follows the requirements imposed by <br/> the DDLm reference dictionary since version 4.0.1. <br/> Default.</p>

<p>--follow-iucr-style-guide <br/> Do not report missing recommended attributes <br/> if they fit the criteria defined in the IUCr <br/> DDLm dictionary style guide version 1.4.0, <br/> rule 3.1.6.</p>
<p>--no-follow-iucr-style-guide <br/> Do not make any validation exceptions based <br/> on the IUCr DDLm dictionary style guide. Default.</p>

<p>--continue-on-errors <br/> Do not terminate script if errors are raised.</p>
<p>--die-on-errors <br/> Terminate script immediately if errors are raised. <br/> Default.</p>
<p>--continue-on-warnings <br/> Do not terminate script if warnings are raised. Default.</p>
<p>--die-on-warnings <br/> Terminate script immediately if warnings are raised.</p>
<p>--continue-on-notes <br/> Do not terminate script if notes are raised. Default.</p>
<p>--die-on-notes <br/> Terminate script immediately if notes are raised.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>ENVIRONMENT</h2>
<p>COD_TOOLS_DDLM_IMPORT_PATH <br/> A list of directories in which to look for the <br/> DDLm-compliant CIF dictionaries that are imported <br/> by other DDLm-compliant CIF dictionaries. List <br/> elements are separated by the colon symbol (':'). <br/> Directories listed in COD_TOOLS_DDLM_IMPORT_PATH <br/> have a lower priority than those provided using <br/> the command line option (--add-dictionary-import-path), <br/> but higher than the default import path directory <br/> (directory of the importing dictionary).</p>
 <h2>REPORTING BUGS</h2>
<p>Report ddlm_validate bugs using e-mail: cod-bugs@ibt.lt</p>
