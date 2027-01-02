---
title: "r_flag(3)"
name: "r_flag"
section: "3"
letter: "r"
url: "/docs/linux/man/3-r_flag/"
description: "r_flag – Radare2 Flag Management Library API"
---

<p><code>r_flag</code> – Radare2 Flag Management Library API</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;r_flag.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p><code>r_flag</code> is the library that implements radare2's named-address management (&quot;flags&quot;). A flag is a lightweight label attached to an address (or an address range) and carries optional metadata such as comment, alias, color and type. Flags are used throughout radare2 to name functions, variables, user labels and any other addressable symbol used during analysis and debugging.</p>
<p>Terminology and core concepts:</p>
<ul> <li>A Flag (represented by the C structure `RFlagItem`) is a named address descriptor: it has a `name`, a target `addr`, a `size` (length in bytes, 0 for no size), an internal numeric `id`, an optional `realname` (original/demangled name) and a `space` pointer referencing the namespace it belongs to. Flags can also have metadata entries (comment, alias expression, color, type) stored separately by id.</li> <li>A Flag Space (type `RSpace`) is a namespace for flags. Spaces let you maintain multiple independent sets of flag names (for example `functions`, `locals`, `vars`). The library supports a current space and a stack of spaces so callers can push/pop contexts. When multiple flags exist at the same address, spaces can be used to prioritize which flag is considered first.</li> <li>Zones (managed as `RFlagZoneItem`) are named address ranges (`from`..`to`) intended to group related regions of the binary (for example a section, module, or logical region). Zones are independent from flag spaces and are frequently used for UI/visualization (bar lists, context lookups).</li> <li>Tags are simple keyword lists associated to a flag name and stored in a key-value database (`sdb`). Tags allow fast grouping and searching of flags by words; internally tags are stored as `tag.&lt;flagname&gt; = &quot;word1 word2 ...&quot;` and matched with glob-like patterns.</li> <li>Flags are indexed both by name (hash table) and by address using a skiplist (`RFlagsAtOffset`) that holds a list of flags for each normalized address. The `RFlag` context may use an address `mask` to normalize addresses (e.g. page-level grouping).</li>
</ul> <h2>INITIALIZATION</h2>
<p>Flag management starts with creating a new context to hold all flags. These functions allocate the necessary structures at the beginning of a session and clean them up at the end, ensuring proper resource management in radare2.</p>
<p><var>RFlag *</var> <code>r_flag_new</code>(<var>void</var>)</p>
<p>Creates a new flag context.</p>
<p><var>void</var> <code>r_flag_free</code>(<var>RFlag *f</var>)</p>
<p>Frees a flag context and all associated flags.</p> <h2>FLAG MANAGEMENT</h2>
<p>These functions provide core operations for creating, retrieving, and removing flags, forming the foundation of flag manipulation in radare2's analysis and debugging workflows.</p>
<p><var>RFlagItem *</var> <code>r_flag_set</code>(<var>RFlag *f</var>, <var>const char *name</var>, <var>ut64 addr</var>, <var>ut32 size</var>)</p>
<p>Sets a flag with the given name at the specified address and size.</p>
<p><var>RFlagItem *</var> <code>r_flag_get</code>(<var>RFlag *f</var>, <var>const char *name</var>)</p>
<p>Retrieves a flag by name. <var>RFlagItem *</var> <code>r_flag_get_at</code>(<var>RFlag *f</var>, <var>ut64 addr</var>, <var>bool closest</var>)</p>
<p>Gets the flag at the specified address, or the closest if closest is true.</p>
<p><var>bool</var> <code>r_flag_unset</code>(<var>RFlag *f</var>, <var>RFlagItem *item</var>)</p>
<p>Removes the specified flag item.</p>
<p><var>bool</var> <code>r_flag_unset_name</code>(<var>RFlag *f</var>, <var>const char *name</var>)</p>
<p>Removes the flag with the given name.</p>
<p><var>bool</var> <code>r_flag_unset_addr</code>(<var>RFlag *f</var>, <var>ut64 addr</var>)</p>
<p>Removes all flags at the specified address.</p>
<p><var>void</var> <code>r_flag_unset_all</code>(<var>RFlag *f</var>)</p>
<p>Removes all flags.</p> <h2>FLAG SPACES</h2>
<p>Flag spaces provide isolated namespaces for flags. Use them to separate different kinds of symbols (for example `functions`, `locals`, `vars`) or to maintain per-analysis labeling without collisions. Important behaviors implemented in the code:</p>
<ul> <li>Getting/creating a space: `r_flag_space_get` returns the `RSpace` for a given name (creates it when requested by other helpers).</li> <li>The current space: `r_flag_space_cur` returns the active space used by operations that do not explicitly specify one.</li> <li>Switching context: `r_flag_space_set` sets the current space; `r_flag_space_push` pushes the current space onto an internal stack and activates another; `r_flag_space_pop` restores the previous space.</li> <li>Priority and lookup: when multiple flags exist at the same address, functions like `r_flag_get_by_spaces` accept an ordered list of space names to resolve which flag should be chosen first. There is also support for a &quot;no space&quot; priority so flags without a space can be preferred.</li>
</ul> <h2>METADATA</h2>
<p>Flag metadata is stored separately from the `RFlagItem` structure and keyed by the flag numeric id. Metadata allows attaching optional properties to flags without changing the main item structure. Typical metadata fields and behavior:</p>
<ul> <li>Set or get a human readable comment with `r_flag_item_set_comment`. Empty string removes the comment. Comments are used when exporting flags or printing in the UI; some output formats encode comments as Base64 to preserve arbitrary bytes.</li> <li>An alias is an expression (e.g. arithmetic or symbol expression) associated with a flag using `r_flag_item_set_alias`. When present the library will evaluate the alias using the numeric evaluator (`RNum`) and present the computed address as the flag's address in some queries; alias values are stored in metadata and do not replace the flag's canonical `addr` unless explicitly applied in code.</li> <li>Set with `r_flag_item_set_color`, colors are stored in metadata to aid UI rendering and export. Removing the color is supported by passing an empty string.</li> <li>Set with `r_flag_item_set_type`, stores a textual type classification for the flag.</li>
</ul>
<p>Internally metadata is held in a hash table (`ht_up`) indexed by the numeric id and freed when flags are removed.</p>
<p>Iterates over flags with the given prefix.</p> <h2>ZONES</h2>
<p>Zones are named ranges intended to provide a coarse grouping of addresses. Each zone has a `name`, `from` and `to` bounds. Typical uses include section-like grouping, bar-list visualizations, and providing contextual names for UI elements.</p>
<p>API behavior implemented in the source:</p>
<ul> <li>`r_flag_zone_add` extends an existing zone or creates a new one. Adding addresses expands zone bounds to cover the new address.</li> <li>`r_flag_zone_del` removes a zone by name; `r_flag_zone_reset` clears all zones.</li> <li>`r_flag_zone_around` returns the nearest zone names located before and after a given address, useful for contextual lookups.</li> <li>`r_flag_zone_list` and `r_flag_zone_barlist` help produce textual or bar-list representations of zones for display.</li>
</ul> <h2>TAGS</h2>
<p>Tags are simple word lists attached to a flag name and stored in an `sdb` key-value database. They let callers assign keywords to flags and later retrieve all flags that match one or more words. Implementation notes:</p>
<ul> <li>`r_flag_tags_set(f, name, words)` stores the space-separated words under the key `tag.&lt;name&gt;`.</li> <li>`r_flag_tags_get(f, name)` returns a list of flags that match the words associated to `name`. The implementation splits the stored words and performs glob-like matching against existing flag names.</li> <li>`r_flag_tags_list` lists all tags present and `r_flag_tags_reset` clears tags for a name or for all flags.</li>
</ul> <h2>UTILITIES</h2>
<p>These utility functions support common maintenance and interaction tasks, such as listing flags, counting matches, and renaming, aiding in user workflows and automation.</p>
<p><var>char *</var> <code>r_flag_list</code>(<var>RFlag *f</var>, <var>int rad</var>, <var>const char *pfx</var>)</p>
<p>Lists flags in radare2 format with optional prefix.</p>
<p><var>int</var> <code>r_flag_count</code>(<var>RFlag *f</var>, <var>const char *glob</var>)</p>
<p>Counts flags matching the glob pattern.</p>
<p><var>int</var> <code>r_flag_rename</code>(<var>RFlag *f</var>, <var>RFlagItem *item</var>, <var>const char *name</var>)</p>
<p><var>void</var> <code>r_flag_foreach</code>(<var>RFlag *f</var>, <var>RFlagItemCb cb</var>, <var>void *user</var>)</p>
<p>Iterates over all flags, calling the callback for each.</p>
<p><var>void</var> <code>r_flag_foreach_prefix</code>(<var>RFlag *f</var>, <var>const char *pfx</var>, <var>int pfx_len</var>, <var>RFlagItemCb cb</var>, <var>void *user</var>) Renames a flag item.</p> <h2>EXAMPLES</h2>
<p>Here there are some practical code examples demonstrating the usage of the r_flag API functions in typical radare2 workflows, including flag creation, space management, and iteration. Creating and managing flags:</p> <pre>RFlag *f = r_flag_new();
RFlagItem *item = r_flag_set(f, &quot;main&quot;, 0x1000, 4);
if (item) {
    r_flag_item_set_comment(f, item, &quot;Entry point&quot;);
}
RFlagItem *got = r_flag_get(f, &quot;main&quot;);
if (got) {
    printf(&quot;Address: 0x%&quot;PFMT64x&quot;\n&quot;, got-&gt;addr);
}
r_flag_free(f);</pre> <p>Using flag spaces:</p> <pre>RFlag *f = r_flag_new();
r_flag_space_push(f, &quot;functions&quot;);
r_flag_set(f, &quot;func1&quot;, 0x2000, 0);
r_flag_space_push(f, &quot;variables&quot;);
r_flag_set(f, &quot;var1&quot;, 0x3000, 4);
r_flag_space_pop(f); // back to functions
r_flag_set(f, &quot;func2&quot;, 0x2100, 0);
r_flag_free(f);</pre> <p>Iterating over flags:</p> <pre>void print_flag(RFlagItem *fi, void *user) {
    printf(&quot;%s @ 0x%&quot;PFMT64x&quot;\n&quot;, fi-&gt;name, fi-&gt;addr);
}
RFlag *f = r_flag_new();
// ... set some flags ...
r_flag_foreach(f, print_flag, NULL);
r_flag_free(f);</pre> <h2>SEE ALSO</h2>
<p>r_core(3), r_anal(3), r_bin(3)</p> <h2>AUTHORS</h2>
<p>The radare2 project team.</p>
