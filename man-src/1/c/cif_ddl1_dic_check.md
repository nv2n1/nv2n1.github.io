---
title: "cif_ddl1_dic_check(1)"
name: "cif_ddl1_dic_check"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_ddl1_dic_check/"
description: "cif_ddl1_dic_check – check DDL1 dictionaries against a set of best practice rules."
---

<p>cif_ddl1_dic_check – check DDL1 dictionaries against a set of best practice rules.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_ddl1_dic_check --options cif_core.dic</code></pre><h2>DESCRIPTION</h2>
<p>Check DDL1 dictionaries against a set of best practice rules.</p>
 <h2>OPTIONS</h2>
<p>-d, --dictionaries 'cif_core.dic,cif_cod.dic' <br/> A list of CIF dictionary files that conform to the DDL1. <br/> Dictionaries in this list are only used to resolve <br/> category and data item references provided in main <br/> checked dictionary. List elements are separated <br/> by the comma (',') symbol. In case the file path <br/> of the included dictionary contains the comma symbol, <br/> the --add-dictionary option should be used.</p>
<p>-D, --add-dictionary 'additional DDL1 dictionary.dic' <br/> Add an additional DDL1 dictionary to the list.</p>
<p>--clear-dictionaries <br/> Remove all DDL1 dictionaries from the list.</p>

<p>--check-references-in-descriptions <br/> Check if the data names referenced in the free-text <br/> descriptions of other data items are defined in the <br/> dictionary. This check use ad hoc code to recognise <br/> data names and thus might produce false-negatives.</p>
<p>--no-check-references-in-descriptions <br/> Do not check if the data names referenced in the <br/> free-text descriptions of other data items are defined <br/> in the dictionary (default).</p>

<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_ddl1_dic_check bugs using e-mail: cod-bugs@ibt.lt</p>
