---
title: "rte_cfgfile_section_num_entries_by_index(3)"
name: "rte_cfgfile_section_num_entries_by_index"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_cfgfile_section_num_entries_by_index/"
description: "rte_cfgfile.h"
---

<p>rte_cfgfile.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stddef.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_cfgfile_entry struct rte_cfgfile_parameters</p><h3>Macros</h3><pre><code>#define CFG_DEFAULT_COMMENT_CHARACTER ';'</code></pre><h3>Enumerations</h3><p>enum { CFG_FLAG_GLOBAL_SECTION = 1, CFG_FLAG_EMPTY_VALUES = 2 }</p><h3>Functions</h3><pre><code>struct rte_cfgfile * rte_cfgfile_load (const char *filename, int flags)
struct rte_cfgfile * rte_cfgfile_load_with_params (const char *filename, int flags, const struct rte_cfgfile_parameters *params)
struct rte_cfgfile * rte_cfgfile_create (int flags)
int rte_cfgfile_add_section (struct rte_cfgfile *cfg, const char *sectionname)
int rte_cfgfile_add_entry (struct rte_cfgfile *cfg, const char *sectionname, const char *entryname, const char *entryvalue)
int rte_cfgfile_set_entry (struct rte_cfgfile *cfg, const char *sectionname, const char *entryname, const char *entryvalue)
int rte_cfgfile_save (struct rte_cfgfile *cfg, const char *filename)
int rte_cfgfile_num_sections (struct rte_cfgfile *cfg, const char *sec_name, size_t length)
int rte_cfgfile_sections (struct rte_cfgfile *cfg, char *sections[], int max_sections)
int rte_cfgfile_has_section (struct rte_cfgfile *cfg, const char *sectionname)
int rte_cfgfile_section_num_entries (struct rte_cfgfile *cfg, const char *sectionname)
int rte_cfgfile_section_num_entries_by_index (struct rte_cfgfile *cfg, char *sectionname, int index)
int rte_cfgfile_section_entries (struct rte_cfgfile *cfg, const char *sectionname, struct rte_cfgfile_entry *entries, int max_entries)
int rte_cfgfile_section_entries_by_index (struct rte_cfgfile *cfg, int index, char *sectionname, struct rte_cfgfile_entry *entries, int max_entries)
const char * rte_cfgfile_get_entry (struct rte_cfgfile *cfg, const char *sectionname, const char *entryname)
int rte_cfgfile_has_entry (struct rte_cfgfile *cfg, const char *sectionname, const char *entryname)
int rte_cfgfile_close (struct rte_cfgfile *cfg)</code></pre><h2>Detailed Description</h2>
<p>Configuration File management.</p>

<p>This library allows reading application defined parameters from standard format configuration file.</p>
<p>Definition in file <b>rte_cfgfile.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define CFG_DEFAULT_COMMENT_CHARACTER ';'</h3>
<p>Defines the default comment character used for parsing config files.</p>
<p>Definition at line <b>63</b> of file <b>rte_cfgfile.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>anonymous enum</h3>
<p>cfgfile load operation flags</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>CFG_FLAG_GLOBAL_SECTION </i></b></dt> 
<dd>Indicates that the file supports key value entries before the first defined section. These entries can be accessed in the &quot;GLOBAL&quot; section.</dd> 
<dt><b><i>CFG_FLAG_EMPTY_VALUES </i></b></dt> 
<dd>Indicates that file supports key value entries where the value can be zero length (e.g., &quot;key=&quot;).</dd>
</dl>
<p>Definition at line <b>46</b> of file <b>rte_cfgfile.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_cfgfile * rte_cfgfile_load (const char * filename, int flags)</h3>
<p>Open config file.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> Config file name.
<br/>
<i>flags</i> Config file flags.</p>
<p><b>Returns</b></p>
<p>Handle to configuration file on success, NULL otherwise.</p> <h3>struct rte_cfgfile * rte_cfgfile_load_with_params (const char * filename, int flags, const struct <b>rte_cfgfile_parameters</b> * params)</h3>
<p>Open config file with specified optional parameters.</p>

<p><b>Parameters</b></p>
<p><i>filename</i> Config file name
<br/>
<i>flags</i> Config file flags
<br/>
<i>params</i> Additional configuration attributes. Must be configured with desired values prior to invoking this API.</p>
<p><b>Returns</b></p>
<p>Handle to configuration file on success, NULL otherwise</p> <h3>struct rte_cfgfile * rte_cfgfile_create (int flags)</h3>
<p>Create new cfgfile instance with empty sections and entries</p>

<p><b>Parameters</b></p>
<p><i>flags</i></p><ul> <li>CFG_FLAG_GLOBAL_SECTION Indicates that the file supports key value entries before the first defined section. These entries can be accessed in the &quot;GLOBAL&quot; section.</li> <li>CFG_FLAG_EMPTY_VALUES Indicates that file supports key value entries where the value can be zero length (e.g., &quot;key=&quot;).</li>
</ul> <p><b>Returns</b></p>
<p>Handle to cfgfile instance on success, NULL otherwise</p> <h3>int rte_cfgfile_add_section (struct rte_cfgfile * cfg, const char * sectionname)</h3>
<p>Add section in cfgfile instance.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Pointer to the cfgfile structure.
<br/>
<i>sectionname</i> Section name which will be add to cfgfile.</p>
<p><b>Returns</b></p>
<p>0 on success, -ENOMEM if can't add section</p> <h3>int rte_cfgfile_add_entry (struct rte_cfgfile * cfg, const char * sectionname, const char * entryname, const char * entryvalue)</h3>
<p>Add entry to specified section in cfgfile instance.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Pointer to the cfgfile structure.
<br/>
<i>sectionname</i> Given section name to add an entry.
<br/>
<i>entryname</i> Entry name to add.
<br/>
<i>entryvalue</i> Entry value to add.</p>
<p><b>Returns</b></p>
<p>0 on success, -EEXIST if entry already exist, -EINVAL if bad argument</p> <h3>int rte_cfgfile_set_entry (struct rte_cfgfile * cfg, const char * sectionname, const char * entryname, const char * entryvalue)</h3>
<p>Update value of specified entry name in given section in config file</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file
<br/>
<i>sectionname</i> Section name
<br/>
<i>entryname</i> Entry name to look for the value change
<br/>
<i>entryvalue</i> New entry value. Can be also an empty string if CFG_FLAG_EMPTY_VALUES = 1</p>
<p><b>Returns</b></p>
<p>0 on success, -EINVAL if bad argument</p> <h3>int rte_cfgfile_save (struct rte_cfgfile * cfg, const char * filename)</h3>
<p>Save object cfgfile to file on disc</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file structure
<br/>
<i>filename</i> File name to save data</p>
<p><b>Returns</b></p>
<p>0 on success, errno otherwise</p> <h3>int rte_cfgfile_num_sections (struct rte_cfgfile * cfg, const char * sec_name, size_t length)</h3>
<p>Get number of sections in config file.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.
<br/>
<i>sec_name</i> Section name.
<br/>
<i>length</i> Maximum section name length.</p>
<p><b>Returns</b></p>
<p>Number of sections.</p> <h3>int rte_cfgfile_sections (struct rte_cfgfile * cfg, char * sections[], int max_sections)</h3>
<p>Get name of all config file sections.</p>

<p>Fills in the array sections with the name of all the sections in the file (up to the number of max_sections sections).</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.
<br/>
<i>sections</i> Array containing section names after successful invocation. Each element of this array should be preallocated by the user with at least CFG_NAME_LEN characters.
<br/>
<i>max_sections</i> Maximum number of section names to be stored in sections array.</p>
<p><b>Returns</b></p>
<p>Number of populated sections names.</p> <h3>int rte_cfgfile_has_section (struct rte_cfgfile * cfg, const char * sectionname)</h3>
<p>Check if given section exists in config file.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.
<br/>
<i>sectionname</i> Section name.</p>
<p><b>Returns</b></p>
<p>TRUE (value different than 0) if section exists, FALSE (value 0) otherwise.</p> <h3>int rte_cfgfile_section_num_entries (struct rte_cfgfile * cfg, const char * sectionname)</h3>
<p>Get number of entries in given config file section.</p>

<p>If multiple sections have the given name, this function operates on the first one.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.
<br/>
<i>sectionname</i> Section name.</p>
<p><b>Returns</b></p>
<p>Number of entries in section on success, -1 otherwise.</p> <h3>int rte_cfgfile_section_num_entries_by_index (struct rte_cfgfile * cfg, char * sectionname, int index)</h3>
<p>Get number of entries in given config file section.</p>

<p>The index of a section is the same as the index of its name in the result of rte_cfgfile_sections. This API can be used when there are multiple sections with the same name.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.
<br/>
<i>sectionname</i> Section name.
<br/>
<i>index</i> Section index.</p>
<p><b>Returns</b></p>
<p>Number of entries in section on success, -1 otherwise.</p> <h3>int rte_cfgfile_section_entries (struct rte_cfgfile * cfg, const char * sectionname, struct <b>rte_cfgfile_entry</b> * entries, int max_entries)</h3>
<p>Get section entries as key-value pairs.</p>

<p>If multiple sections have the given name, this function operates on the first one.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.
<br/>
<i>sectionname</i> Section name.
<br/>
<i>entries</i> Pre-allocated array of at least max_entries entries where the section entries are stored as key-value pair after successful invocation.
<br/>
<i>max_entries</i> Maximum number of section entries to be stored in entries array.</p>
<p><b>Returns</b></p>
<p>Number of entries populated on success, -1 otherwise.</p> <h3>int rte_cfgfile_section_entries_by_index (struct rte_cfgfile * cfg, int index, char * sectionname, struct <b>rte_cfgfile_entry</b> * entries, int max_entries)</h3>
<p>Get section entries as key-value pairs.</p>

<p>The index of a section is the same as the index of its name in the result of rte_cfgfile_sections. This API can be used when there are multiple sections with the same name.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.
<br/>
<i>index</i> Section index.
<br/>
<i>sectionname</i> Pre-allocated string of at least CFG_NAME_LEN characters where the section name is stored after successful invocation.
<br/>
<i>entries</i> Pre-allocated array of at least max_entries entries where the section entries are stored as key-value pair after successful invocation.
<br/>
<i>max_entries</i> Maximum number of section entries to be stored in entries array.</p>
<p><b>Returns</b></p>
<p>Number of entries populated on success, -1 otherwise.</p> <h3>const char * rte_cfgfile_get_entry (struct rte_cfgfile * cfg, const char * sectionname, const char * entryname)</h3>
<p>Get value of the named entry in named config file section.</p>

<p>If multiple sections have the given name, this function operates on the first one.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.
<br/>
<i>sectionname</i> Section name.
<br/>
<i>entryname</i> Entry name.</p>
<p><b>Returns</b></p>
<p>Entry value on success, NULL otherwise.</p> <h3>int rte_cfgfile_has_entry (struct rte_cfgfile * cfg, const char * sectionname, const char * entryname)</h3>
<p>Check if given entry exists in named config file section.</p>

<p>If multiple sections have the given name, this function operates on the first one.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.
<br/>
<i>sectionname</i> Section name.
<br/>
<i>entryname</i> Entry name.</p>
<p><b>Returns</b></p>
<p>TRUE (value different than 0) if entry exists, FALSE (value 0) otherwise.</p> <h3>int rte_cfgfile_close (struct rte_cfgfile * cfg)</h3>
<p>Close config file.</p>

<p><b>Parameters</b></p>
<p><i>cfg</i> Config file.</p>
<p><b>Returns</b></p>
<p>0 on success, -1 otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
