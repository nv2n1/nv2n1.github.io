---
title: "File::KDBX::Group(3)"
name: "file-kdbx-group"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-group/"
description: "File::KDBX::Group – A KDBX database group"
---

<p>File::KDBX::Group – A KDBX database group</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>A group in a KDBX database is a type of object that can contain entries and other groups.</p>
<p>There is also some metadata associated with a group. Each group in a database is identified uniquely by a UUID. An entry can also have an icon associated with it, and there are various timestamps. Take a look at the attributes to see what's available.</p>
<p>A <b>File::KDBX::Group</b> is a subclass of File::KDBX::Object. View its documentation to see other attributes and methods available on groups.</p> <h2>ATTRIBUTES</h2> <h3>name</h3>
<p>The human-readable name of the group.</p> <h3>notes</h3>
<p>Free form text string associated with the group.</p> <h3>is_expanded</h3>
<p>Whether or not subgroups are visible when listed for user selection.</p> <h3>default_auto_type_sequence</h3>
<p>The default auto-type keystroke sequence, inheritable by entries and subgroups.</p> <h3>enable_auto_type</h3>
<p>Whether or not the entry is eligible to be matched for auto-typing, inheritable by entries and subgroups.</p> <h3>enable_searching</h3>
<p>Whether or not entries within the group can show up in search results, inheritable by subgroups.</p> <h3>last_top_visible_entry</h3>
<p>The UUID of the entry visible at the top of the list.</p> <h3>entries</h3>
<p>Array of entries contained within the group.</p> <h3>groups</h3>
<p>Array of subgroups contained within the group.</p> <h2>METHODS</h2> <h3>entries</h3>
<pre>    \@entries = $group-&gt;entries;
</pre>
<p>Get an array of direct child entries within a group.</p> <h3>all_entries</h3>
<pre>    \&amp;iterator = $kdbx-&gt;all_entries(%options);
</pre>
<p>Get an File::KDBX::Iterator over <i>entries</i> within a group. Supports the same options as &quot;groups&quot;, plus some new ones:</p>
<ul> <li>&quot;auto_type&quot; - Only include entries with auto-type enabled (default: false, include all)</li> <li>&quot;searching&quot; - Only include entries within groups with searching enabled (default: false, include all)</li> <li>&quot;history&quot; - Also include historical entries (default: false, include only current entries)</li>
</ul> <h3>add_entry</h3>
<pre>    $entry = $group-&gt;add_entry($entry);
    $entry = $group-&gt;add_entry(%entry_attributes);
</pre>
<p>Add an entry to a group. If $entry already has a parent group, it will be removed from that group before being added to $group.</p> <h3>remove_entry</h3>
<pre>    $entry = $group-&gt;remove_entry($entry);
    $entry = $group-&gt;remove_entry($entry_uuid);
</pre>
<p>Remove an entry from a group's array of entries. Returns the entry removed or &quot;undef&quot; if nothing removed.</p> <h3>groups</h3>
<pre>    \@groups = $group-&gt;groups;
</pre>
<p>Get an array of direct subgroups within a group.</p> <h3>all_groups</h3>
<pre>    \&amp;iterator = $group-&gt;all_groups(%options);
</pre>
<p>Get an File::KDBX::Iterator over <i>groups</i> within a groups, deeply. Options:</p>
<ul> <li>&quot;inclusive&quot; - Include $group itself in the results (default: true)</li> <li>&quot;algorithm&quot; - Search algorithm, one of &quot;ids&quot;, &quot;bfs&quot; or &quot;dfs&quot; (default: &quot;ids&quot;)</li>
</ul> <h3>add_group</h3>
<pre>    $new_group = $group-&gt;add_group($new_group);
    $new_group = $group-&gt;add_group(%group_attributes);
</pre>
<p>Add a group to a group. If $new_group already has a parent group, it will be removed from that group before being added to $group.</p> <h3>remove_group</h3>
<pre>    $removed_group = $group-&gt;remove_group($group);
    $removed_group = $group-&gt;remove_group($group_uuid);
</pre>
<p>Remove a group from a group's array of subgroups. Returns the group removed or &quot;undef&quot; if nothing removed.</p> <h3>all_objects</h3>
<pre>    \&amp;iterator = $groups-&gt;all_objects(%options);
</pre>
<p>Get an File::KDBX::Iterator over <i>objects</i> within a group, deeply. Groups and entries are considered objects, so this is essentially a combination of &quot;groups&quot; and &quot;entries&quot;. This won't often be useful, but it can be convenient for maintenance tasks. This method takes the same options as &quot;groups&quot; and &quot;entries&quot;.</p> <h3>add_object</h3>
<pre>    $new_entry = $group-&gt;add_object($new_entry);
    $new_group = $group-&gt;add_object($new_group);
</pre>
<p>Add an object (either a File::KDBX::Entry or a File::KDBX::Group) to a group. This is the generic equivalent of the object forms of &quot;add_entry&quot; and &quot;add_group&quot;.</p> <h3>remove_object</h3>
<pre>    $group-&gt;remove_object($entry);
    $group-&gt;remove_object($group);
</pre>
<p>Remove an object (either a File::KDBX::Entry or a File::KDBX::Group) from a group. This is the generic equivalent of the object forms of &quot;remove_entry&quot; and &quot;remove_group&quot;.</p> <h3>effective_default_auto_type_sequence</h3>
<pre>    $text = $group-&gt;effective_default_auto_type_sequence;
</pre>
<p>Get the value of &quot;default_auto_type_sequence&quot;, if set, or get the inherited effective default auto-type sequence of the parent.</p> <h3>effective_enable_auto_type</h3>
<pre>    $text = $group-&gt;effective_enable_auto_type;
</pre>
<p>Get the value of &quot;enable_auto_type&quot;, if set, or get the inherited effective auto-type enabled value of the parent.</p> <h3>effective_enable_searching</h3>
<pre>    $text = $group-&gt;effective_enable_searching;
</pre>
<p>Get the value of &quot;enable_searching&quot;, if set, or get the inherited effective searching enabled value of the parent.</p> <h3>is_empty</h3>
<pre>    $bool = $group-&gt;is_empty;
</pre>
<p>Get whether or not the group is empty (has no subgroups or entries).</p> <h3>is_root</h3>
<pre>    $bool = $group-&gt;is_root;
</pre>
<p>Determine if a group is the root group of its connected database.</p> <h3>is_recycle_bin</h3>
<pre>    $bool = $group-&gt;is_recycle_bin;
</pre>
<p>Get whether or not a group is the recycle bin of its connected database.</p> <h3>is_entry_templates</h3>
<pre>    $bool = $group-&gt;is_entry_templates;
</pre>
<p>Get whether or not a group is the group containing entry template in its connected database.</p> <h3>is_last_selected</h3>
<pre>    $bool = $group-&gt;is_last_selected;
</pre>
<p>Get whether or not a group is the prior selected group of its connected database.</p> <h3>is_last_top_visible</h3>
<pre>    $bool = $group-&gt;is_last_top_visible;
</pre>
<p>Get whether or not a group is the latest top visible group of its connected database.</p> <h3>path</h3>
<pre>    $string = $group-&gt;path;
</pre>
<p>Get a string representation of a group's lineage. This is used as the substitution value for the &quot;{GROUP_PATH}&quot; placeholder. See &quot;Placeholders&quot; in File::KDBX::Entry.</p>
<p>For a root group, the path is simply the name of the group. For deeper groups, the path is a period-separated sequence of group names between the root group and $group, including $group but <i>not</i> the root group. In other words, paths of deeper groups leave the root group name out.</p>

<pre>    Database
    -&gt; Root         # path is &quot;Root&quot;
       -&gt; Foo       # path is &quot;Foo&quot;
          -&gt; Bar    # path is &quot;Foo.Bar&quot;
</pre>
<p>Yeah, it doesn't make much sense to me, either, but this matches the behavior of KeePass.</p> <h3>size</h3>
<pre>    $size = $group-&gt;size;
</pre>
<p>Get the size (in bytes) of a group, including the size of all subroups and entries, if any.</p> <h3>depth</h3>
<pre>    $depth = $group-&gt;depth;
</pre>
<p>Get the depth of a group within a database. The root group is at depth 0, its direct children are at depth 1, etc. A group not in a database tree structure returns a depth of -1.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
