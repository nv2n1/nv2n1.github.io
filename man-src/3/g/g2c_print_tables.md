---
title: "g2c_print_tables(3)"
name: "g2c_print_tables"
section: "3"
letter: "g"
url: "/docs/linux/man/3-g2c_print_tables/"
description: "g2ccsv.c – This file reads the GRIB2 CSV files."
---

<p>g2ccsv.c – This file reads the GRIB2 CSV files.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'grib2_int.h'
#include &lt;stdio.h&gt;
#include &lt;stdlib.h&gt;
#include &lt;string.h&gt;</code></pre><h3>Functions</h3><p>int g2c_csv_init () Initialize tables from CodeFlag.txt". static char * g2c_csv_strsep (char **stringp, const char *delim) Implementation of strsep for code portability. int g2c_find_desc (char *title, int code, char *desc) Given a table title and an integer code, find a description. int g2c_find_desc_str (char *title, char *code, char *desc) Given a table title and a code, find a description. G2C_CODE_ENTRY_T * g2c_find_entry (char *desc, G2C_CODE_TABLE_T *table) Find an entry in a table given a description. G2C_CODE_TABLE_T * g2c_find_table (char *key) Find a table given a key. void g2c_free_tables () Free table memory. void g2c_print_tables () Print the table data.</p><h3>Variables</h3><p>FILE * doc Contains the parsed CSV document. G2C_CODE_TABLE_T * g2c_table = NULL Pointer to the list of code tables.</p><h2>Detailed Description</h2>
<p>This file reads the GRIB2 CSV files.</p>

<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/25/22</p>
<p>Definition in file <b>g2ccsv.c</b>.</p> <h2>Function Documentation</h2> <h3>int g2c_csv_init ()</h3>
<p>Initialize tables from &quot;CodeFlag.txt&quot;.</p>
<p><b>Returns</b></p> 
<dl> 
<dt>•</dt> 
<dd><b>G2C_NOERROR</b> No error.</dd>
</dl> <p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>8/2/24</p>
<p>Definition at line <b>215</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>doc</b>, <b>g2c_csv_strsep()</b>, <b>G2C_ECSV</b>, <b>G2C_ENAMETOOLONG</b>, <b>G2C_ENOMEM</b>, <b>g2c_find_table()</b>, <b>G2C_MAX_GRIB_CODE_LEN</b>, <b>G2C_MAX_GRIB_DESC_LEN</b>, <b>G2C_MAX_GRIB_LEVEL_DESC_LEN</b>, <b>G2C_MAX_GRIB_STATUS_LEN</b>, <b>G2C_MAX_GRIB_TITLE_LEN</b>, <b>G2C_NOERROR</b>, and <b>g2c_table</b>.</p>
<p>Referenced by <b>g2c_log_file()</b>, and <b>g2c_log_section1()</b>.</p> <h3>char * g2c_csv_strsep (char ** stringp, const char * delim) [static]</h3>
<p>Implementation of strsep for code portability. Extracts first token in string given a delimiter.</p>

<p><b>Parameters</b></p>
<p><i>stringp</i> The address of a pointer to string to be separated. This value is overwritten with the value past the delimiter.
<br/>
<i>delim</i> Characters that delimit the tokens.</p>
<p><b>Author</b></p>
<p>Alyson Stahl</p>
<p><b>Date</b></p>
<p>11/6/24</p>
<p><b>Returns</b></p>
<p>a pointer to the original value of stringp</p>
<p>Definition at line <b>192</b> of file <b>g2ccsv.c</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>.</p> <h3>int g2c_find_desc (char * title, int code, char * desc)</h3>
<p>Given a table title and an integer code, find a description.</p>
<p><b>Parameters</b></p>
<p><i>title</i> Title of table.
<br/>
<i>code</i> Code to search for as an int.
<br/>
<i>desc</i> Pointer that gets a copy of the description. Must be allocated to <b>G2C_MAX_GRIB_DESC_LEN</b> + 1.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/28/22</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p>Definition at line <b>131</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>g2c_find_desc_str()</b>, and <b>G2C_MAX_GRIB_CODE_LEN</b>.</p>
<p>Referenced by <b>g2c_log_section1()</b>.</p> <h3>int g2c_find_desc_str (char * title, char * code, char * desc)</h3>
<p>Given a table title and a code, find a description.</p>
<p><b>Parameters</b></p>
<p><i>title</i> Title of table.
<br/>
<i>code</i> Code to search for.
<br/>
<i>desc</i> Pointer that gets a copy of the description. Must be allocated to <b>G2C_MAX_GRIB_DESC_LEN</b> + 1.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/28/22</p>
<p><b>Returns</b></p>
<p>0 for success, error code otherwise.</p>
<p>Definition at line <b>84</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>G2C_EINVAL</b>, <b>G2C_ENOTFOUND</b>, <b>G2C_MAX_GRIB_CODE_LEN</b>, <b>G2C_MAX_GRIB_TITLE_LEN</b>, <b>G2C_NOERROR</b>, and <b>g2c_table</b>.</p>
<p>Referenced by <b>g2c_find_desc()</b>.</p> <h3><b>G2C_CODE_ENTRY_T</b> * g2c_find_entry (char * desc, <b>G2C_CODE_TABLE_T</b> * table)</h3>
<p>Find an entry in a table given a description.</p>
<p><b>Parameters</b></p>
<p><i>desc</i> The description of the entry to find.
<br/>
<i>table</i> A pointer to the table to search.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/29/22</p>
<p><b>Returns</b></p>
<p>a pointer to the matching entry, or NULL if not found.</p>
<p>Definition at line <b>169</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>G2C_MAX_GRIB_DESC_LEN</b>.</p> <h3><b>G2C_CODE_TABLE_T</b> * g2c_find_table (char * key)</h3>
<p>Find a table given a key.</p>
<p><b>Parameters</b></p>
<p><i>key</i> The table title to find.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/28/22</p>
<p><b>Returns</b></p>
<p>a pointer to the matching code table, or NULL if not found.</p>
<p>Definition at line <b>148</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>G2C_MAX_GRIB_TITLE_LEN</b>, and <b>g2c_table</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>.</p> <h3>void g2c_free_tables ()</h3>
<p>Free table memory.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/28/22</p>
<p>Definition at line <b>42</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>g2c_table</b>.</p>
<p>Referenced by <b>g2c_log_file()</b>.</p> <h3>void g2c_print_tables ()</h3>
<p>Print the table data.</p>
<p><b>Author</b></p>
<p>Ed Hartnett</p>
<p><b>Date</b></p>
<p>8/28/22</p>
<p>Definition at line <b>23</b> of file <b>g2ccsv.c</b>.</p>
<p>References <b>g2c_table</b>.</p> <h2>Variable Documentation</h2> <h3>FILE* doc</h3>
<p>Contains the parsed CSV document.</p>
<p>Definition at line <b>13</b> of file <b>g2ccsv.c</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>.</p> <h3><b>G2C_CODE_TABLE_T</b>* g2c_table = NULL</h3>
<p>Pointer to the list of code tables.</p>
<p>Definition at line <b>16</b> of file <b>g2ccsv.c</b>.</p>
<p>Referenced by <b>g2c_csv_init()</b>, <b>g2c_find_desc_str()</b>, <b>g2c_find_table()</b>, <b>g2c_free_tables()</b>, <b>g2c_log_file()</b>, and <b>g2c_print_tables()</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for NCEPLIBS-g2c from the source code.</p>
