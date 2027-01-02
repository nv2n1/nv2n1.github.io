---
title: "cif_ddlm_dic_print(1)"
name: "cif_ddlm_dic_print"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_ddlm_dic_print/"
description: "cif_ddlm_dic_print – pretty-print a DDLm dictionary file."
---

<p>cif_ddlm_dic_print – pretty-print a DDLm dictionary file.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_ddlm_dic_print --options cif_core.dic</code></pre><h2>DESCRIPTION</h2>
<p>Pretty-print a DDLm dictionary file.</p>
 <h2>OPTIONS</h2>
<p>--resolve-ddlm-imports <br/> Resolve DDLm dictionary import statements before <br/> printing out the dictionary.</p>
<p>--no-resolve-ddlm-imports <br/> Do not resolve DDLm dictionary import statements before <br/> printing out the dictionary (default).</p>

<p>-I, --add-ddlm-import-path './ddlm/cod/' <br/> Prepend an additional directory to the dictionary <br/> import path. The dictionary import path specifies <br/> a list of directories in which to look for files <br/> that are imported by DDLm-compliant CIF dictionaries. <br/> Directories provided using this option are assigned <br/> the highest priority and are searched prior to <br/> the directories listed in the COD_TOOLS_DDLM_IMPORT_PATH <br/> environment variable or the default import path <br/> (directory of the importing dictionary).</p>
<p>--clear-ddlm-import-path <br/> Remove all directories from the dictionary import path <br/> that were added using the --add-ddlm-import-path option. <br/> Neither COD_TOOLS_DDLM_IMPORT_PATH environment variable <br/> nor the default import path is affected by this option.</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>ENVIRONMENT</h2>
<p>COD_TOOLS_DDLM_IMPORT_PATH <br/> A list of directories in which to look for the <br/> DDLm-compliant CIF dictionaries that are imported <br/> by other DDLm-compliant CIF dictionaries. List <br/> elements are separated by the colon symbol (':'). <br/> Directories listed in COD_TOOLS_DDLM_IMPORT_PATH <br/> have a lower priority than those provided using <br/> the command line option (--add-dictionary-import-path), <br/> but higher than the default import path directory <br/> (directory of the importing dictionary).</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_ddlm_dic_print bugs using e-mail: cod-bugs@ibt.lt</p>
