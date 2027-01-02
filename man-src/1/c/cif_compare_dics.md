---
title: "cif_compare_dics(1)"
name: "cif_compare_dics"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_compare_dics/"
description: "cif_compare_dics – checks a pair of DDL1/DDLm dictionaries for compatibility breaking differences. Discrepancies between corresponding enumeration sets, default values, permitted ranges as well as data items unique..."
---

<p>cif_compare_dics – checks a pair of DDL1/DDLm dictionaries for compatibility breaking differences. Discrepancies between corresponding enumeration sets, default values, permitted ranges as well as data items unique to one of the dictionaries are reported.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_compare_dics --ddl1 cif_core_ddl1.dic --ddlm cif_core_ddlm.dic --options</code></pre><h2>DESCRIPTION</h2>
<p>Checks a pair of DDL1/DDLm dictionaries for compatibility breaking differences. Discrepancies between corresponding enumeration sets, default values, permitted ranges as well as data items unique to one of the dictionaries are reported.</p>
 <h2>OPTIONS</h2>
<p>-1, --ddl1 <br/> The name of the DDL1 conforming dictionary that should <br/> be used in the comparison.</p>
<p>-m, --ddlm <br/> The name of the DDLm conforming dictionary that should <br/> be used in the comparison.</p>

<p>-I, --add-ddlm-import-path './ddlm/cod/' <br/> Prepend an additional directory to the dictionary <br/> import path. The dictionary import path specifies <br/> a list of directories in which to look for files <br/> that are imported by DDLm-compliant CIF dictionaries. <br/> Directories provided using this option are assigned <br/> the highest priority and are searched prior to <br/> the directories listed in the COD_TOOLS_DDLM_IMPORT_PATH <br/> environment variable or the default import path <br/> (directory of the importing dictionary).</p>
<p>--clear-ddlm-import-path <br/> Remove all directories from the dictionary import path <br/> that were added using the --add-ddlm-import-path option. <br/> Neither COD_TOOLS_DDLM_IMPORT_PATH environment variable <br/> nor the default import path is affected by this option.</p>

<p>--legacy-dic-type ddl1 <br/> The type of the dictionary that should treated as the <br/> legacy one. Accepted values: 'ddl1' (default), 'ddlm'.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>ENVIRONMENT</h2>
<p>COD_TOOLS_DDLM_IMPORT_PATH <br/> A list of directories in which to look for the <br/> DDLm-compliant CIF dictionaries that are imported <br/> by other DDLm-compliant CIF dictionaries. List <br/> elements are separated by the colon symbol (':'). <br/> Directories listed in COD_TOOLS_DDLM_IMPORT_PATH <br/> have a lower priority than those provided using <br/> the command line option (--add-dictionary-import-path), <br/> but higher than the default import path directory <br/> (directory of the importing dictionary).</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_compare_dics bugs using e-mail: cod-bugs@ibt.lt</p>
