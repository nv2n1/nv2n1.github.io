---
title: "llvm-dwarfdump(1)"
name: "llvm-dwarfdump"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-dwarfdump/"
description: "llvm-dwarfdump – manual page for llvm-dwarfdump 22"
---

<p>llvm-dwarfdump – manual page for llvm-dwarfdump 22</p> <h2>DESCRIPTION</h2>
<p>OVERVIEW: pretty-print DWARF debug information in object files and debug info archives.</p>
<p>USAGE: llvm-dwarfdump [options] &lt;input object files or .dSYM bundles&gt;</p>
<p>OPTIONS:</p>
<p>Color Options:</p>
<p><b>--color</b> - Use colors in output (default=autodetect)</p>
<p>Generic Options:</p>
<p><b>--help</b> - Display available options (<b>--help-hidden</b> for more)</p>
<p><b>--help-list</b> - Display list of available options (<b>--help-list-hidden</b> for more)</p>
<p><b>--version</b> - Display the version of this program</p>
<p>Section-specific Dump Options: These control which sections are dumped. Where applicable these parameters take an optional =&lt;offset&gt; argument to dump only the entry at the specified offset.</p>
<p><b>-a</b> - Alias for <b>--all</b></p>
<p><b>--all</b> - Dump all debug info sections</p>
<p><b>--apple-names</b> - Dump the .apple_names section</p>
<p><b>--apple-namespaces</b> - Dump the .apple_namespaces section</p>
<p><b>--apple-objc</b> - Dump the .apple_objc section</p>
<p><b>--apple-types</b> - Dump the .apple_types section</p>
<p><b>--debug-abbrev</b> - Dump the .debug_abbrev section</p>
<p><b>--debug-addr</b> - Dump the .debug_addr section</p>
<p><b>--debug-aranges</b> - Dump the .debug_aranges section</p>
<p><b>--debug-cu-index</b> - Dump the .debug_cu_index section</p>
<p><b>--debug-frame[=</b>&lt;offset&gt;] - Dump the .debug_frame section</p>
<p><b>--debug-gnu-pubnames</b> - Dump the .debug_gnu_pubnames section</p>
<p><b>--debug-gnu-pubtypes</b> - Dump the .debug_gnu_pubtypes section</p>
<p><b>--debug-info[=</b>&lt;offset&gt;] - Dump the .debug_info section</p>
<p><b>--debug-line[=</b>&lt;offset&gt;] - Dump the .debug_line section</p>
<p><b>--debug-line-str</b> - Dump the .debug_line_str section</p>
<p><b>--debug-loc[=</b>&lt;offset&gt;] - Dump the .debug_loc section</p>
<p><b>--debug-loclists[=</b>&lt;offset&gt;] - Dump the .debug_loclists section</p>
<p><b>--debug-macro</b> - Dump the .debug_macro section</p>
<p><b>--debug-names</b> - Dump the .debug_names section</p>
<p><b>--debug-pubnames</b> - Dump the .debug_pubnames section</p>
<p><b>--debug-pubtypes</b> - Dump the .debug_pubtypes section</p>
<p><b>--debug-ranges</b> - Dump the .debug_ranges section</p>
<p><b>--debug-rnglists</b> - Dump the .debug_rnglists section</p>
<p><b>--debug-str</b> - Dump the .debug_str section</p>
<p><b>--debug-str-offsets</b> - Dump the .debug_str_offsets section</p>
<p><b>--debug-tu-index</b> - Dump the .debug_tu_index section</p>
<p><b>--debug-types[=</b>&lt;offset&gt;] - Dump the .debug_types section</p>
<p><b>--eh-frame</b> - Alias for <b>--debug-frame</b></p>
<p><b>--gdb-index</b> - Dump the .gdb_index section</p>
<p>Specific Options:</p>
<p><b>-F</b> - Alias for <b>--show-form</b>.</p>
<p><b>--arch=</b>&lt;string&gt; - Dump debug information for the specified CPU architecture only. Architectures may be specified by name or by number. This option can be specified multiple times, once for each desired architecture.</p>
<p><b>-c</b> - Alias for <b>--show-children</b>.</p>
<p><b>--diff</b> - Emit diff-friendly output by omitting offsets and addresses.</p>
<p><b>--dwo</b> - Dump the non skeleton DIE in the .dwo or .dwp file after dumping the skeleton DIE from the main executable. This allows dumping the .dwo files with resolved addresses.</p>
<p><b>--error-display=</b>&lt;value&gt; - Set the level of detail and summary to display when verifying (implies <b>--verify</b>)</p>
<dl> 
<dt>=quiet</dt> 
<dd>- Only display whether errors occurred.</dd> 
<dt>=summary</dt> 
<dd>- Display only a summary of the errors found.</dd> 
<dt>=details</dt> 
<dd>- Display each error in detail but no summary.</dd> 
<dt>=full</dt> 
<dd>- Display each error as well as a summary. [default]</dd>
</dl>
<p><b>-f</b> - Alias for <b>--find</b>.</p>
<p><b>--filter-child-tag=</b>&lt;list of DWARF tags&gt; - When <b>--show-children</b> is specified, show only DIEs with the specified DWARF tags.</p>
<p><b>--find=</b>&lt;name&gt; - Search for the exact match for &lt;name&gt; in the accelerator tables and print the matching debug information entries. When no accelerator tables are available, the slower but more complete <b>-name</b> option can be used instead.</p>
<p><b>--find-all-apple</b> - Print every debug information entry in the accelerator tables.</p>
<p><b>-i</b> - Alias for <b>--ignore-case</b>.</p>
<p><b>--ignore-case</b> - Ignore case distinctions when using <b>--name</b>.</p>
<p><b>--lookup=</b>&lt;address&gt; - Lookup &lt;address&gt; in the debug information and print out any available file, function, block and line table details.</p>
<p><b>-n</b> - Alias for <b>--name</b></p>
<dl> 
<dt><b>--name=</b>&lt;pattern&gt; - Find and print all debug info entries whose name (DW_AT_name/DW_AT_linkage_name attribute) matches the exact text in &lt;pattern&gt;.</dt> 
<dd>When used with the the <b>-regex</b> option &lt;pattern&gt; is interpreted as a regular expression.</dd>
</dl>
<p><b>-o</b> &lt;filename&gt; - Redirect output to the specified file.</p>
<p><b>-p</b> - Alias for <b>--show-parents</b>.</p>
<p><b>--parent-recurse-depth=</b>&lt;N&gt; - Only recurse to a depth of N when displaying parents of debug info entries.</p>
<p><b>--quiet</b> - Use with <b>-verify</b> to not emit to STDOUT.</p>
<p><b>-r</b> - Alias for <b>--recurse-depth</b>.</p>
<p><b>--recurse-depth=</b>&lt;N&gt; - Only recurse to a depth of N when displaying children of debug info entries.</p>
<p><b>--regex</b> - Treat any &lt;pattern&gt; strings as regular expressions when searching with <b>--name</b>. If <b>--ignore-case</b> is also specified, the regular expression becomes case-insensitive.</p>
<p><b>--show-children</b> - Show a debug info entry's children when selectively printing entries.</p>
<p><b>--show-form</b> - Show DWARF form types after the DWARF attribute types.</p>
<p><b>--show-parents</b> - Show a debug info entry's parents when selectively printing entries.</p>
<p><b>--show-section-sizes</b> - Show the sizes of all debug sections, expressed in bytes.</p>
<p><b>--show-sources</b> - Show the sources across all compilation units.</p>
<p><b>--statistics</b> - Emit JSON-formatted debug info quality metrics.</p>
<p><b>--summarize-types</b> - Abbreviate the description of type unit entries.</p>
<p><b>-t</b> - Alias for <b>--filter-child-tag</b>.</p>
<p><b>-u</b> - Alias for <b>--uuid</b>.</p>
<p><b>--uuid</b> - Show the UUID for each architecture.</p>
<p><b>-v</b> - Alias for <b>--verbose</b>.</p>
<p><b>--verbose</b> - Print more low-level encoding details.</p>
<p><b>--verify</b> - Verify the DWARF debug info.</p>
<p><b>--verify-json=</b>&lt;filename.json&gt; - Output JSON-formatted error summary to the specified file. (Implies <b>--verify</b>)</p>
<p><b>--verify-num-threads=</b>&lt;uint&gt; - Number of threads to use for <b>--verify</b>. Single threaded verification is the default unless this option is specified. If 0 is specified, maximum hardware threads will be used. This can cause the output to be non determinisitic, but can speed up verification and is useful when running with the summary only or JSON summary modes.</p>
<p><b>-x</b> - Alias for <b>--regex</b></p>
<p>Pass @FILE as argument to read options from FILE.</p>
