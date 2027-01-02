---
title: "cif_ddlm_dic_check(1)"
name: "cif_ddlm_dic_check"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_ddlm_dic_check/"
description: "cif_ddlm_dic_check – check DDLm dictionaries against a set of best practice rules."
---

<p>cif_ddlm_dic_check – check DDLm dictionaries against a set of best practice rules.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_ddlm_dic_check --options cif_core.dic</code></pre><h2>DESCRIPTION</h2>
<p>Check DDLm dictionaries against a set of best practice rules.</p>
 <h2>OPTIONS</h2>
<p>--report-redundant-range-limits <br/> Report explicit range limits that match implicit <br/> range limits imposed by the content type.</p>
<p>--no-report-redundant-range-limits <br/> Do not report explicit range limits that match implicit <br/> range limits imposed by the content type. Default.</p>

<p>--check-references-in-descriptions <br/> Check if the data names referenced in the free-text <br/> descriptions and usage examples of data items and <br/> categories are defined in the dictionary. This check <br/> uses ad hoc code to recognise data names and therefore <br/> might produce false-positive validation messages.</p>
<p>--no-check-references-in-descriptions <br/> Do not check if the data names referenced in the <br/> free-text descriptions and usage examples of data <br/> items and categories are defined in the dictionary. <br/> Default.</p>

<p>-I, --add-ddlm-import-path './ddlm/cod/' <br/> Prepend an additional directory to the dictionary <br/> import path. The dictionary import path specifies <br/> a list of directories in which to look for files <br/> that are imported by DDLm-compliant CIF dictionaries. <br/> Directories provided using this option are assigned <br/> the highest priority and are searched prior to <br/> the directories listed in the COD_TOOLS_DDLM_IMPORT_PATH <br/> environment variable or the default import path <br/> (directory of the importing dictionary).</p>
<p>--clear-ddlm-import-path <br/> Remove all directories from the dictionary import path <br/> that were added using the --add-ddlm-import-path option. <br/> Neither COD_TOOLS_DDLM_IMPORT_PATH environment variable <br/> nor the default import path is affected by this option.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>ENVIRONMENT</h2>
<p>COD_TOOLS_DDLM_IMPORT_PATH <br/> A list of directories in which to look for the <br/> DDLm-compliant CIF dictionaries that are imported <br/> by other DDLm-compliant CIF dictionaries. List <br/> elements are separated by the colon symbol (':'). <br/> Directories listed in COD_TOOLS_DDLM_IMPORT_PATH <br/> have a lower priority than those provided using <br/> the command line option (--add-dictionary-import-path), <br/> but higher than the default import path directory <br/> (directory of the importing dictionary).</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_ddlm_dic_check bugs using e-mail: cod-bugs@ibt.lt</p>
