---
title: "File::KDBX(3)"
name: "file-kdbx"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx/"
description: "File::KDBX – Encrypted database to store secret text and files"
---

<p>File::KDBX – Encrypted database to store secret text and files</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX;
    # Create a new database from scratch
    my $kdbx = File::KDBX-&gt;new;
    # Add some objects to the database
    my $group = $kdbx-&gt;add_group(
        name =&gt; 'Passwords',
    );
    my $entry = $group-&gt;add_entry(
        title    =&gt; 'My Bank',
        username =&gt; 'mreynolds',
        password =&gt; 's3cr3t',
    );
    # Save the database to the filesystem
    $kdbx-&gt;dump_file('passwords.kdbx', 'masterpw changeme');
    # Load the database from the filesystem into a new database instance
    my $kdbx2 = File::KDBX-&gt;load_file('passwords.kdbx', 'masterpw changeme');
    # Iterate over database entries, print entry titles
    $kdbx2-&gt;entries-&gt;each(sub($entry, @) {
        say 'Entry: ', $entry-&gt;title;
    });</code></pre><p>See "RECIPES" for more examples.</p><h2>DESCRIPTION</h2>
<p><b>File::KDBX</b> provides everything you need to work with KDBX databases. A KDBX database is a hierarchical object database which is commonly used to store secret information securely. It was developed for the KeePass password safe. See &quot;Introduction to KDBX&quot; for more information about KDBX.</p>
<p>This module lets you query entries, create new entries, delete entries, modify entries and more. The distribution also includes various parsers and generators for serializing and persisting databases.</p>
<p>The design of this software was influenced by the KeePassXC &lt;https://github.com/keepassxreboot/keepassxc&gt; implementation of KeePass as well as the File::KeePass module. <b>File::KeePass</b> is an alternative module that works well in most cases but has a small backlog of bugs and security issues and also does not work with newer KDBX version 4 files. If you're coming here from the <b>File::KeePass</b> world, you might be interested in File::KeePass::KDBX that is a drop-in replacement for <b>File::KeePass</b> that uses <b>File::KDBX</b> for storage.</p>
<p>This software is a <b>pre-1.0 release</b>. The interface should be considered pretty stable, but there might be minor changes up until a 1.0 release. Breaking changes will be noted in the <i>Changes</i> file.</p> <h3>Features</h3>
<ul> <li>☑ Read and write KDBX version 3 - version 4.1</li> <li>☑ Read and write KDB files (requires File::KeePass)</li> <li>☑ Unicode character strings</li> <li>☑ &quot;Simple Expression&quot; Searching</li> <li>☑ Placeholders and field references</li> <li>☑ One-time passwords</li> <li>☑ Very secure</li> <li>☑ &quot;Memory Protection&quot;</li> <li>☑ Challenge-response key components, like YubiKey</li> <li>☑ Variety of key file types: binary, hexed, hashed, XML v1 and v2</li> <li>☑ Pluggable registration of different kinds of ciphers and key derivation functions</li> <li>☑ Built-in database maintenance functions</li> <li>☑ Pretty fast, with XS optimizations available</li> <li>☒ Database synchronization / merging (not yet)</li>
</ul> <h3>Introduction to KDBX</h3>
<p>A KDBX database consists of a tree of <i>groups</i> and <i>entries</i>, with a single <i>root</i> group. Entries can contain zero or more key-value pairs of <i>strings</i> and zero or more <i>binaries</i> (i.e. octet strings). Groups, entries, strings and binaries: that's the KDBX vernacular. A small amount of metadata (timestamps, etc.) is associated with each entry, group and the database as a whole.</p>
<p>You can think of a KDBX database kind of like a file system, where groups are directories, entries are files, and strings and binaries make up a file's contents.</p>
<p>Databases are typically persisted as encrypted, compressed files. They are usually accessed directly (i.e. not over a network). The primary focus of this type of database is data security. It is ideal for storing relatively small amounts of data (strings and binaries) that must remain secret except to such individuals as have the correct <i>master key</i>. Even if the database file were to be &quot;leaked&quot; to the public Internet, it should be virtually impossible to crack with a strong key. The KDBX format is most often used by password managers to store passwords so that users can know a single strong password and not have to reuse passwords across different websites. See &quot;SECURITY&quot; for an overview of security considerations.</p> <h2>ATTRIBUTES</h2> <h3>sig1</h3> <h3>sig2</h3> <h3>version</h3> <h3>headers</h3> <h3>inner_headers</h3> <h3>meta</h3> <h3>binaries</h3> <h3>deleted_objects</h3>
<p>Hash of UUIDs for objects that have been deleted. This includes groups, entries and even custom icons.</p> <h3>raw</h3>
<p>Bytes contained within the encrypted layer of a KDBX file. This is only set when using File::KDBX::Loader::Raw.</p> <h3>comment</h3>
<p>A text string associated with the database stored unencrypted in the file header. Often unset.</p> <h3>cipher_id</h3>
<p>The UUID of a cipher used to encrypt the database when stored as a file.</p>
<p>See File::KDBX::Cipher.</p> <h3>compression_flags</h3>
<p>Configuration for whether or not and how the database gets compressed. See &quot;:compression&quot; in File::KDBX::Constants.</p> <h3>master_seed</h3>
<p>The master seed is a string of 32 random bytes that is used as salt in hashing the master key when loading and saving the database. If a challenge-response key is used in the master key, the master seed is also the challenge.</p>
<p>The master seed <i>should</i> be changed each time the database is saved to file.</p> <h3>transform_seed</h3>
<p>The transform seed is a string of 32 random bytes that is used in the key derivation function, either as the salt or the key (depending on the algorithm).</p>
<p>The transform seed <i>should</i> be changed each time the database is saved to file.</p> <h3>transform_rounds</h3>
<p>The number of rounds or iterations used in the key derivation function. Increasing this number makes loading and saving the database slower in order to make dictionary and brute force attacks more costly.</p> <h3>encryption_iv</h3>
<p>The initialization vector used by the cipher.</p>
<p>The encryption IV <i>should</i> be changed each time the database is saved to file.</p> <h3>inner_random_stream_key</h3>
<p>The encryption key (possibly including the IV, depending on the cipher) used to encrypt the protected strings within the database.</p> <h3>stream_start_bytes</h3>
<p>A string of 32 random bytes written in the header and encrypted in the body. If the bytes do not match when loading a file then the wrong master key was used or the file is corrupt. Only KDBX 2 and KDBX 3 files use this. KDBX 4 files use an improved HMAC method to verify the master key and data integrity of the header and entire file body.</p> <h3>inner_random_stream_id</h3>
<p>A number indicating the cipher algorithm used to encrypt the protected strings within the database, usually Salsa20 or ChaCha20. See &quot;:random_stream&quot; in File::KDBX::Constants.</p> <h3>kdf_parameters</h3>
<p>A hash/dict of key-value pairs used to configure the key derivation function. This is the KDBX4+ way to configure the KDF, superceding &quot;transform_seed&quot; and &quot;transform_rounds&quot;.</p> <h3>generator</h3>
<p>The name of the software used to generate the KDBX file.</p> <h3>header_hash</h3>
<p>The header hash used to verify that the file header is not corrupt. (KDBX 2 - KDBX 3.1, removed KDBX 4.0)</p> <h3>database_name</h3>
<p>Name of the database.</p> <h3>database_name_changed</h3>
<p>Timestamp indicating when the database name was last changed.</p> <h3>database_description</h3>
<p>Description of the database</p> <h3>database_description_changed</h3>
<p>Timestamp indicating when the database description was last changed.</p> <h3>default_username</h3>
<p>When a new entry is created, the <i>UserName</i> string will be populated with this value.</p> <h3>default_username_changed</h3>
<p>Timestamp indicating when the default username was last changed.</p> <h3>color</h3>
<p>A color associated with the database (in the form &quot;#ffffff&quot; where &quot;f&quot; is a hexidecimal digit). Some agents use this to help users visually distinguish between different databases.</p> <h3>master_key_changed</h3>
<p>Timestamp indicating when the master key was last changed.</p> <h3>master_key_change_rec</h3>
<p>Number of days until the agent should prompt to recommend changing the master key.</p> <h3>master_key_change_force</h3>
<p>Number of days until the agent should prompt to force changing the master key.</p>
<p>Note: This is purely advisory. It is up to the individual agent software to actually enforce it. <b>File::KDBX</b> does NOT enforce it.</p> <h3>custom_icons</h3>
<p>Array of custom icons that can be associated with groups and entries.</p>
<p>This list can be managed with the methods &quot;add_custom_icon&quot; and &quot;remove_custom_icon&quot;.</p> <h3>recycle_bin_enabled</h3>
<p>Boolean indicating whether removed groups and entries should go to a recycle bin or be immediately deleted.</p> <h3>recycle_bin_uuid</h3>
<p>The UUID of a group used to store thrown-away groups and entries.</p> <h3>recycle_bin_changed</h3>
<p>Timestamp indicating when the recycle bin group was last changed.</p> <h3>entry_templates_group</h3>
<p>The UUID of a group containing template entries used when creating new entries.</p> <h3>entry_templates_group_changed</h3>
<p>Timestamp indicating when the entry templates group was last changed.</p> <h3>last_selected_group</h3>
<p>The UUID of the previously-selected group.</p> <h3>last_top_visible_group</h3>
<p>The UUID of the group visible at the top of the list.</p> <h3>history_max_items</h3>
<p>The maximum number of historical entries that should be kept for each entry. Default is 10.</p> <h3>history_max_size</h3>
<p>The maximum total size (in bytes) that each individual entry's history is allowed to grow. Default is 6 MiB.</p> <h3>maintenance_history_days</h3>
<p>The maximum age (in days) historical entries should be kept. Default it 365.</p> <h3>settings_changed</h3>
<p>Timestamp indicating when the database settings were last updated.</p> <h3>protect_title</h3>
<p>Alias of the &quot;memory_protection&quot; setting for the <i>Title</i> string.</p> <h3>protect_username</h3>
<p>Alias of the &quot;memory_protection&quot; setting for the <i>UserName</i> string.</p> <h3>protect_password</h3>
<p>Alias of the &quot;memory_protection&quot; setting for the <i>Password</i> string.</p> <h3>protect_url</h3>
<p>Alias of the &quot;memory_protection&quot; setting for the <i>URL</i> string.</p> <h3>protect_notes</h3>
<p>Alias of the &quot;memory_protection&quot; setting for the <i>Notes</i> string.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $kdbx = File::KDBX-&gt;new(%attributes);
    $kdbx = File::KDBX-&gt;new($kdbx); # copy constructor
</pre>
<p>Construct a new File::KDBX.</p> <h3>init</h3>
<pre>    $kdbx = $kdbx-&gt;init(%attributes);
</pre>
<p>Initialize a File::KDBX with a set of attributes. Returns itself to allow method chaining.</p>
<p>This is called by &quot;new&quot;.</p> <h3>reset</h3>
<pre>    $kdbx = $kdbx-&gt;reset;
</pre>
<p>Set a File::KDBX to an empty state, ready to load a KDBX file or build a new one. Returns itself to allow method chaining.</p> <h3>clone</h3>
<pre>    $kdbx_copy = $kdbx-&gt;clone;
    $kdbx_copy = File::KDBX-&gt;new($kdbx);
</pre>
<p>Clone a File::KDBX. The clone will be an exact copy and completely independent of the original.</p> <h3>load</h3> <h3>load_string</h3> <h3>load_file</h3> <h3>load_handle</h3>
<pre>    $kdbx = KDBX::File-&gt;load(\$string, $key);
    $kdbx = KDBX::File-&gt;load(*IO, $key);
    $kdbx = KDBX::File-&gt;load($filepath, $key);
    $kdbx-&gt;load(...);           # also instance method
    $kdbx = File::KDBX-&gt;load_string($string, $key);
    $kdbx = File::KDBX-&gt;load_string(\$string, $key);
    $kdbx-&gt;load_string(...);    # also instance method
    $kdbx = File::KDBX-&gt;load_file($filepath, $key);
    $kdbx-&gt;load_file(...);      # also instance method
    $kdbx = File::KDBX-&gt;load_handle($fh, $key);
    $kdbx = File::KDBX-&gt;load_handle(*IO, $key);
    $kdbx-&gt;load_handle(...);    # also instance method
</pre>
<p>Load a KDBX file from a string buffer, IO handle or file from a filesystem.</p>
<p>File::KDBX::Loader does the heavy lifting.</p> <h3>dump</h3> <h3>dump_string</h3> <h3>dump_file</h3> <h3>dump_handle</h3>
<pre>    $kdbx-&gt;dump(\$string, $key);
    $kdbx-&gt;dump(*IO, $key);
    $kdbx-&gt;dump($filepath, $key);
    $kdbx-&gt;dump_string(\$string, $key);
    \$string = $kdbx-&gt;dump_string($key);
    $kdbx-&gt;dump_file($filepath, $key);
    $kdbx-&gt;dump_handle($fh, $key);
    $kdbx-&gt;dump_handle(*IO, $key);
</pre>
<p>Dump a KDBX file to a string buffer, IO handle or file in a filesystem.</p>
<p>File::KDBX::Dumper does the heavy lifting.</p> <h3>user_agent_string</h3>
<pre>    $string = $kdbx-&gt;user_agent_string;
</pre>
<p>Get a text string identifying the database client software.</p> <h3>memory_protection</h3>
<pre>    \%settings = $kdbx-&gt;memory_protection
    $kdbx-&gt;memory_protection(\%settings);
    $bool = $kdbx-&gt;memory_protection($string_key);
    $kdbx-&gt;memory_protection($string_key =&gt; $bool);
</pre>
<p>Get or set memory protection settings. This globally (for the whole database) configures whether and which of the standard strings should be memory-protected. The default setting is to memory-protect only <i>Password</i> strings.</p>
<p>Memory protection can be toggled individually for each entry string, and individual settings take precedence over these global settings.</p> <h3>minimum_version</h3>
<pre>    $version = $kdbx-&gt;minimum_version;
</pre>
<p>Determine the minimum file version required to save a database losslessly. Using certain databases features might increase this value. For example, setting the KDF to Argon2 will increase the minimum version to at least &quot;KDBX_VERSION_4_0&quot; (i.e. 0x00040000) because Argon2 was introduced with KDBX4.</p>
<p>This method never returns less than &quot;KDBX_VERSION_3_1&quot; (i.e. 0x00030001). That file version is so ubiquitous and well-supported, there are seldom reasons to dump in a lesser format nowadays.</p>
<p><b>WARNING:</b> If you dump a database with a minimum version higher than the current &quot;version&quot;, the dumper will typically issue a warning and automatically upgrade the database. This seems like the safest behavior in order to avoid data loss, but lower versions have the benefit of being compatible with more software. It is possible to prevent auto-upgrades by explicitly telling the dumper which version to use, but you do run the risk of data loss. A database will never be automatically downgraded.</p> <h3>root</h3>
<pre>    $group = $kdbx-&gt;root;
    $kdbx-&gt;root($group);
</pre>
<p>Get or set a database's root group. You don't necessarily need to explicitly create or set a root group because it autovivifies when adding entries and groups to the database.</p>
<p>Every database has only a single root group at a time. Some old KDB files might have multiple root groups. When reading such files, a single implicit root group is created to contain the actual root groups. When writing to such a format, if the root group looks like it was implicitly created then it won't be written and the resulting file might have multiple root groups, as it was before loading. This allows working with older files without changing their written internal structure while still adhering to modern semantics while the database is opened.</p>
<p>The root group of a KDBX database contains all of the database's entries and other groups. If you replace the root group, you are essentially replacing the entire database contents with something else.</p> <h3>trace_lineage</h3>
<pre>    \@lineage = $kdbx-&gt;trace_lineage($group);
    \@lineage = $kdbx-&gt;trace_lineage($group, $base_group);
    \@lineage = $kdbx-&gt;trace_lineage($entry);
    \@lineage = $kdbx-&gt;trace_lineage($entry, $base_group);
</pre>
<p>Get the direct line of ancestors from $base_group (default: the root group) to a group or entry. The lineage includes the base group but <i>not</i> the target group or entry. Returns &quot;undef&quot; if the target is not in the database structure.</p> <h3>recycle_bin</h3>
<pre>    $group = $kdbx-&gt;recycle_bin;
    $kdbx-&gt;recycle_bin($group);
</pre>
<p>Get or set the recycle bin group. Returns &quot;undef&quot; if there is no recycle bin and &quot;recycle_bin_enabled&quot; is false, otherwise the current recycle bin or an autovivified recycle bin group is returned.</p> <h3>entry_templates</h3>
<pre>    $group = $kdbx-&gt;entry_templates;
    $kdbx-&gt;entry_templates($group);
</pre>
<p>Get or set the entry templates group. May return &quot;undef&quot; if unset.</p> <h3>last_selected</h3>
<pre>    $group = $kdbx-&gt;last_selected;
    $kdbx-&gt;last_selected($group);
</pre>
<p>Get or set the last selected group. May return &quot;undef&quot; if unset.</p> <h3>last_top_visible</h3>
<pre>    $group = $kdbx-&gt;last_top_visible;
    $kdbx-&gt;last_top_visible($group);
</pre>
<p>Get or set the last top visible group. May return &quot;undef&quot; if unset.</p> <h3>add_group</h3>
<pre>    $kdbx-&gt;add_group($group);
    $kdbx-&gt;add_group(%group_attributes, %options);
</pre>
<p>Add a group to a database. This is equivalent to identifying a parent group and calling &quot;add_group&quot; in File::KDBX::Group on the parent group, forwarding the arguments. Available options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;group&quot; - Group object or group UUID to add the group to (default: root group)</dd>
</dl> <h3>groups</h3>
<pre>    \&amp;iterator = $kdbx-&gt;groups(%options);
    \&amp;iterator = $kdbx-&gt;groups($base_group, %options);
</pre>
<p>Get an File::KDBX::Iterator over <i>groups</i> within a database. Options:</p>
<ul> <li>&quot;base&quot; - Only include groups within a base group (same as $base_group) (default: &quot;root&quot;)</li> <li>&quot;inclusive&quot; - Include the base group in the results (default: true)</li> <li>&quot;algorithm&quot; - Search algorithm, one of &quot;ids&quot;, &quot;bfs&quot; or &quot;dfs&quot; (default: &quot;ids&quot;)</li>
</ul> <h3>add_entry</h3>
<pre>    $kdbx-&gt;add_entry($entry, %options);
    $kdbx-&gt;add_entry(%entry_attributes, %options);
</pre>
<p>Add an entry to a database. This is equivalent to identifying a parent group and calling &quot;add_entry&quot; in File::KDBX::Group on the parent group, forwarding the arguments. Available options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;group&quot; - Group object or group UUID to add the entry to (default: root group)</dd>
</dl> <h3>entries</h3>
<pre>    \&amp;iterator = $kdbx-&gt;entries(%options);
    \&amp;iterator = $kdbx-&gt;entries($base_group, %options);
</pre>
<p>Get an File::KDBX::Iterator over <i>entries</i> within a database. Supports the same options as &quot;groups&quot;, plus some new ones:</p>
<ul> <li>&quot;auto_type&quot; - Only include entries with auto-type enabled (default: false, include all)</li> <li>&quot;searching&quot; - Only include entries within groups with searching enabled (default: false, include all)</li> <li>&quot;history&quot; - Also include historical entries (default: false, include only current entries)</li>
</ul> <h3>objects</h3>
<pre>    \&amp;iterator = $kdbx-&gt;objects(%options);
    \&amp;iterator = $kdbx-&gt;objects($base_group, %options);
</pre>
<p>Get an File::KDBX::Iterator over <i>objects</i> within a database. Groups and entries are considered objects, so this is essentially a combination of &quot;groups&quot; and &quot;entries&quot;. This won't often be useful, but it can be convenient for maintenance tasks. This method takes the same options as &quot;groups&quot; and &quot;entries&quot;.</p> <h3>custom_icon</h3>
<pre>    \%icon = $kdbx-&gt;custom_icon($uuid);
    $kdbx-&gt;custom_icon($uuid =&gt; \%icon);
    $kdbx-&gt;custom_icon(%icon);
    $kdbx-&gt;custom_icon(uuid =&gt; $value, %icon);
</pre>
<p>Get or set custom icons.</p> <h3>custom_icon_data</h3>
<pre>    $image_data = $kdbx-&gt;custom_icon_data($uuid);
</pre>
<p>Get a custom icon image data.</p> <h3>add_custom_icon</h3>
<pre>    $uuid = $kdbx-&gt;add_custom_icon($image_data, %attributes);
    $uuid = $kdbx-&gt;add_custom_icon(%attributes);
</pre>
<p>Add a custom icon and get its UUID. If not provided, a random UUID will be generated. Possible attributes:</p>
<ul> <li>&quot;uuid&quot; - Icon UUID (default: autogenerated)</li> <li>&quot;data&quot; - Image data (same as $image_data)</li> <li>&quot;name&quot; - Name of the icon (text, KDBX4.1+)</li> <li>&quot;last_modification_time&quot; - Just what it says (datetime, KDBX4.1+)</li>
</ul> <h3>remove_custom_icon</h3>
<pre>    $kdbx-&gt;remove_custom_icon($uuid);
</pre>
<p>Remove a custom icon.</p> <h3>custom_data</h3>
<pre>    \%all_data = $kdbx-&gt;custom_data;
    $kdbx-&gt;custom_data(\%all_data);
    \%data = $kdbx-&gt;custom_data($key);
    $kdbx-&gt;custom_data($key =&gt; \%data);
    $kdbx-&gt;custom_data(%data);
    $kdbx-&gt;custom_data(key =&gt; $value, %data);
</pre>
<p>Get and set custom data. Custom data is metadata associated with a database.</p>
<p>Each data item can have a few attributes associated with it.</p>
<ul> <li>&quot;key&quot; - A unique text string identifier used to look up the data item (required)</li> <li>&quot;value&quot; - A text string value (required)</li> <li>&quot;last_modification_time&quot; (optional, KDBX4.1+)</li>
</ul> <h3>custom_data_value</h3>
<pre>    $value = $kdbx-&gt;custom_data_value($key);
</pre>
<p>Exactly the same as &quot;custom_data&quot; except returns just the custom data's value rather than a structure of attributes. This is a shortcut for:</p>

<pre>    my $data = $kdbx-&gt;custom_data($key);
    my $value = defined $data ? $data-&gt;{value} : undef;
</pre> <h3>public_custom_data</h3>
<pre>    \%all_data = $kdbx-&gt;public_custom_data;
    $kdbx-&gt;public_custom_data(\%all_data);
    $value = $kdbx-&gt;public_custom_data($key);
    $kdbx-&gt;public_custom_data($key =&gt; $value);
</pre>
<p>Get and set public custom data. Public custom data is similar to custom data but different in some important ways. Public custom data:</p>
<ul> <li>can store strings, booleans and up to 64-bit integer values (custom data can only store text values)</li> <li>is NOT encrypted within a KDBX file (hence the &quot;public&quot; part of the name)</li> <li>is a plain hash/dict of key-value pairs with no other associated fields (like modification times)</li>
</ul> <h3>add_deleted_object</h3>
<pre>    $kdbx-&gt;add_deleted_object($uuid);
</pre>
<p>Add a UUID to the deleted objects list. This list is used to support automatic database merging.</p>
<p>You typically do not need to call this yourself because the list will be populated automatically as objects are removed.</p> <h3>remove_deleted_object</h3>
<pre>    $kdbx-&gt;remove_deleted_object($uuid);
</pre>
<p>Remove a UUID from the deleted objects list. This list is used to support automatic database merging.</p>
<p>You typically do not need to call this yourself because the list will be maintained automatically as objects are added.</p> <h3>clear_deleted_objects</h3>
<p>Remove all UUIDs from the deleted objects list. This list is used to support automatic database merging, but if you don't need merging then you can clear deleted objects to reduce the database file size.</p> <h3>resolve_reference</h3>
<pre>    $string = $kdbx-&gt;resolve_reference($reference);
    $string = $kdbx-&gt;resolve_reference($wanted, $search_in, $expression);
</pre>
<p>Resolve a field reference &lt;https://keepass.info/help/base/fieldrefs.html&gt;. A field reference is a kind of string placeholder. You can use a field reference to refer directly to a standard field within an entry. Field references are resolved automatically while expanding entry strings (i.e. replacing placeholders), but you can use this method to resolve on-the-fly references that aren't part of any actual string in the database.</p>
<p>If the reference does not resolve to any field, &quot;undef&quot; is returned. If the reference resolves to multiple fields, only the first one is returned (in the same order as iterated by &quot;entries&quot;). To avoid ambiguity, you can refer to a specific entry by its UUID.</p>
<p>The syntax of a reference is: &quot;{REF:&lt;WantedField&gt;@&lt;SearchIn&gt;:&lt;Text&gt;}&quot;. &quot;Text&quot; is a &quot;Simple Expression&quot;. &quot;WantedField&quot; and &quot;SearchIn&quot; are both single character codes representing a field:</p>
<ul> <li>&quot;T&quot; - Title</li> <li>&quot;U&quot; - UserName</li> <li>&quot;P&quot; - Password</li> <li>&quot;A&quot; - URL</li> <li>&quot;N&quot; - Notes</li> <li>&quot;I&quot; - UUID</li> <li>&quot;O&quot; - Other custom strings</li>
</ul>
<p>Since &quot;O&quot; does not represent any specific field, it cannot be used as the &quot;WantedField&quot;.</p>
<p>Examples:</p>
<p>To get the value of the <i>UserName</i> string of the first entry with &quot;My Bank&quot; in the title:</p>

<pre>    my $username = $kdbx-&gt;resolve_reference('{REF:U@T:&quot;My Bank&quot;}');
    # OR the {REF:...} wrapper is optional
    my $username = $kdbx-&gt;resolve_reference('U@T:&quot;My Bank&quot;');
    # OR separate the arguments
    my $username = $kdbx-&gt;resolve_reference(U =&gt; T =&gt; '&quot;My Bank&quot;');
</pre>
<p>Note how the text is a &quot;Simple Expression&quot;, so search terms with spaces must be surrounded in double quotes.</p>
<p>To get the <i>Password</i> string of a specific entry (identified by its UUID):</p>

<pre>    my $password = $kdbx-&gt;resolve_reference('{REF:P@I:46C9B1FFBD4ABC4BBB260C6190BAD20C}');
</pre> <h3>lock</h3>
<pre>    $kdbx-&gt;lock;
</pre>
<p>Encrypt all protected strings and binaries in a database. The encrypted data is stored in a File::KDBX::Safe associated with the database and the actual values will be replaced with &quot;undef&quot; to indicate their protected state. Returns itself to allow method chaining.</p>
<p>You can call &quot;lock&quot; on an already-locked database to memory-protect any unprotected strings and binaries added after the last time the database was locked.</p> <h3>unlock</h3>
<pre>    $kdbx-&gt;unlock;
</pre>
<p>Decrypt all protected strings and binaries in a database, replacing &quot;undef&quot; value placeholders with their actual, unprotected values. Returns itself to allow method chaining.</p> <h3>unlock_scoped</h3>
<pre>    $guard = $kdbx-&gt;unlock_scoped;
</pre>
<p>Unlock a database temporarily, relocking when the guard is released (typically at the end of a scope). Returns &quot;undef&quot; if the database is already unlocked.</p>
<p>See &quot;lock&quot; and &quot;unlock&quot;.</p>
<p>Example:</p>

<pre>    {
        my $guard = $kdbx-&gt;unlock_scoped;
        ...;
    }
    # $kdbx is now memory-locked
</pre> <h3>peek</h3>
<pre>    $string = $kdbx-&gt;peek(\%string);
    $string = $kdbx-&gt;peek(\%binary);
</pre>
<p>Peek at the value of a protected string or binary without unlocking the whole database. The argument can be a string or binary hashref as returned by &quot;string&quot; in File::KDBX::Entry or &quot;binary&quot; in File::KDBX::Entry.</p> <h3>is_locked</h3>
<pre>    $bool = $kdbx-&gt;is_locked;
</pre>
<p>Get whether or not a database's contents are in a locked (i.e. memory-protected) state. If this is true, then some or all of the protected strings and binaries within the database will be unavailable (literally have &quot;undef&quot; values) until &quot;unlock&quot; is called.</p> <h3>remove_empty_groups</h3>
<pre>    $kdbx-&gt;remove_empty_groups;
</pre>
<p>Remove groups with no subgroups and no entries.</p> <h3>remove_unused_icons</h3>
<pre>    $kdbx-&gt;remove_unused_icons;
</pre>
<p>Remove icons that are not associated with any entry or group in the database.</p> <h3>remove_duplicate_icons</h3>
<pre>    $kdbx-&gt;remove_duplicate_icons;
</pre>
<p>Remove duplicate icons as determined by hashing the icon data.</p> <h3>prune_history</h3>
<pre>    $kdbx-&gt;prune_history(%options);
</pre>
<p>Remove just as many older historical entries as necessary to get under certain limits.</p>
<ul> <li>&quot;max_items&quot; - Maximum number of historical entries to keep (default: value of &quot;history_max_items&quot;, no limit: -1)</li> <li>&quot;max_size&quot; - Maximum total size (in bytes) of historical entries to keep (default: value of &quot;history_max_size&quot;, no limit: -1)</li> <li>&quot;max_age&quot; - Maximum age (in days) of historical entries to keep (default: value of &quot;maintenance_history_days&quot;, no limit: -1)</li>
</ul> <h3>randomize_seeds</h3>
<pre>    $kdbx-&gt;randomize_seeds;
</pre>
<p>Set various keys, seeds and IVs to random values. These values are used by the cryptographic functions that secure the database when dumped. The attributes that will be randomized are:</p>
<ul> <li>&quot;encryption_iv&quot;</li> <li>&quot;inner_random_stream_key&quot;</li> <li>&quot;master_seed&quot;</li> <li>&quot;stream_start_bytes&quot;</li> <li>&quot;transform_seed&quot;</li>
</ul>
<p>Randomizing these values has no effect on a loaded database. These are only used when a database is dumped. You normally do not need to call this method explicitly because the dumper does it for you by default.</p> <h3>key</h3>
<pre>    $key = $kdbx-&gt;key;
    $key = $kdbx-&gt;key($key);
    $key = $kdbx-&gt;key($primitive);
</pre>
<p>Get or set a File::KDBX::Key. This is the master key (e.g. a password or a key file that can decrypt a database). You can also pass a primitive castable to a <b>Key</b>. See &quot;new&quot; in File::KDBX::Key for an explanation of what the primitive can be.</p>
<p>You generally don't need to call this directly because you can provide the key directly to the loader or dumper when loading or dumping a KDBX file.</p> <h3>composite_key</h3>
<pre>    $key = $kdbx-&gt;composite_key($key);
    $key = $kdbx-&gt;composite_key($primitive);
</pre>
<p>Construct a File::KDBX::Key::Composite from a <b>Key</b> or primitive. See &quot;new&quot; in File::KDBX::Key for an explanation of what the primitive can be. If the primitive does not represent a composite key, it will be wrapped.</p>
<p>You generally don't need to call this directly. The loader and dumper use it to transform a master key into a raw encryption key.</p> <h3>kdf</h3>
<pre>    $kdf = $kdbx-&gt;kdf(%options);
    $kdf = $kdbx-&gt;kdf(\%parameters, %options);
</pre>
<p>Get a File::KDBX::KDF (key derivation function).</p>
<p>Options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;params&quot; - KDF parameters, same as &quot;\%parameters&quot; (default: value of &quot;kdf_parameters&quot;)</dd>
</dl> <h3>cipher</h3>
<pre>    $cipher = $kdbx-&gt;cipher(key =&gt; $key);
    $cipher = $kdbx-&gt;cipher(key =&gt; $key, iv =&gt; $iv, uuid =&gt; $uuid);
</pre>
<p>Get a File::KDBX::Cipher capable of encrypting and decrypting the body of a database file.</p>
<p>A key is required. This should be a raw encryption key made up of a fixed number of octets (depending on the cipher), not a File::KDBX::Key or primitive.</p>
<p>If not passed, the UUID comes from &quot;$kdbx-&gt;headers-&gt;{cipher_id}&quot; and the encryption IV comes from &quot;$kdbx-&gt;headers-&gt;{encryption_iv}&quot;.</p>
<p>You generally don't need to call this directly. The loader and dumper use it to decrypt and encrypt KDBX files.</p> <h3>random_stream</h3>
<pre>    $cipher = $kdbx-&gt;random_stream;
    $cipher = $kdbx-&gt;random_stream(id =&gt; $stream_id, key =&gt; $key);
</pre>
<p>Get a File::KDBX::Cipher::Stream for decrypting and encrypting protected values.</p>
<p>If not passed, the ID and encryption key comes from &quot;$kdbx-&gt;headers-&gt;{inner_random_stream_id}&quot; and &quot;$kdbx-&gt;headers-&gt;{inner_random_stream_key}&quot; (respectively) for KDBX3 files and from &quot;$kdbx-&gt;inner_headers-&gt;{inner_random_stream_key}&quot; and &quot;$kdbx-&gt;inner_headers-&gt;{inner_random_stream_id}&quot; (respectively) for KDBX4 files.</p>
<p>You generally don't need to call this directly. The loader and dumper use it to scramble protected strings.</p> <h2>RECIPES</h2> <h3>Create a new database</h3>
<pre>    my $kdbx = File::KDBX-&gt;new;
    my $group = $kdbx-&gt;add_group(name =&gt; 'Passwords);
    my $entry = $group-&gt;add_entry(
        title    =&gt; 'WayneCorp',
        username =&gt; 'bwayne',
        password =&gt; 'iambatman',
        url      =&gt; 'https://example.com/login'
    );
    $entry-&gt;add_auto_type_window_association('WayneCorp - Mozilla Firefox', '{PASSWORD}{ENTER}');
    $kdbx-&gt;dump_file('mypasswords.kdbx', 'master password CHANGEME');
</pre> <h3>Read an existing database</h3>
<pre>    my $kdbx = File::KDBX-&gt;load_file('mypasswords.kdbx', 'master password CHANGEME');
    $kdbx-&gt;unlock;  # cause $entry-&gt;password below to be defined
    $kdbx-&gt;entries-&gt;each(sub($entry, @) {
        say 'Found password for: ', $entry-&gt;title;
        say '  Username: ', $entry-&gt;username;
        say '  Password: ', $entry-&gt;password;
    });
</pre> <h3>Search for entries</h3>
<pre>    my @entries = $kdbx-&gt;entries(searching =&gt; 1)
        -&gt;grep(title =&gt; 'WayneCorp')
        -&gt;each;     # return all matches
</pre>
<p>The &quot;searching&quot; option limits results to only entries within groups with searching enabled. Other options are also available. See &quot;entries&quot;.</p>
<p>See &quot;QUERY&quot; for many more query examples.</p> <h3>Search for entries by auto-type window association</h3>
<pre>    my $window_title = 'WayneCorp - Mozilla Firefox';
    my $entries = $kdbx-&gt;entries(auto_type =&gt; 1)
        -&gt;filter(sub {
            my ($ata) = grep { $_-&gt;{window} =~ /\Q$window_title\E/i } @{$_-&gt;auto_type_associations};
            return [$_, $ata-&gt;{keystroke_sequence}] if $ata;
        })
        -&gt;each(sub {
            my ($entry, $keys) = @$_;
            say 'Entry title: ', $entry-&gt;title, ', key sequence: ', $keys;
        });
</pre>
<p>Example output:</p>

<pre>    Entry title: WayneCorp, key sequence: {PASSWORD}{ENTER}
</pre> <h3>Remove entries from a database</h3>
<pre>    $kdbx-&gt;entries
        -&gt;grep(notes =&gt; {'=~' =&gt; qr/too old/i})
        -&gt;each(sub { $_-&gt;recycle });
</pre>
<p>Recycle all entries with the string &quot;too old&quot; appearing in the <b>Notes</b> string.</p> <h3>Remove empty groups</h3>
<pre>    $kdbx-&gt;groups(algorithm =&gt; 'dfs')
        -&gt;where(-true =&gt; 'is_empty')
        -&gt;each('remove');
</pre>
<p>With the search/iteration &quot;algorithm&quot; set to &quot;dfs&quot;, groups will be ordered deepest first and the root group will be last. This allows removing groups that only contain empty groups.</p>
<p>This can also be done with one call to &quot;remove_empty_groups&quot;.</p> <h2>SECURITY</h2>
<p>One of the biggest threats to your database security is how easily the encryption key can be brute-forced. Strong brute-force protection depends on:</p>
<ul> <li>Using unguessable passwords, passphrases and key files.</li> <li>Using a brute-force resistent key derivation function.</li>
</ul>
<p>The first factor is up to you. This module does not enforce strong master keys. It is up to you to pick or generate strong keys.</p>
<p>The KDBX format allows for the key derivation function to be tuned. The idea is that you want each single brute-force attempt to be expensive (in terms of time, CPU usage or memory usage), so that making a lot of attempts (which would be required if you have a strong master key) gets <i>really</i> expensive.</p>
<p>How expensive you want to make each attempt is up to you and can depend on the application.</p>
<p>This and other KDBX-related security issues are covered here more in depth: &lt;https://keepass.info/help/base/security.html&gt;</p>
<p>Here are other security risks you should be thinking about:</p> <h3>Cryptography</h3>
<p>This distribution uses the excellent CryptX and Crypt::Argon2 packages to handle all crypto-related functions. As such, a lot of the security depends on the quality of these dependencies. Fortunately these modules are maintained and appear to have good track records.</p>
<p>The KDBX format has evolved over time to incorporate improved security practices and cryptographic functions. This package uses the following functions for authentication, hashing, encryption and random number generation:</p>
<ul> <li>AES-128 (legacy)</li> <li>AES-256</li> <li>Argon2d &amp; Argon2id</li> <li>CBC block mode</li> <li>HMAC-SHA256</li> <li>SHA256</li> <li>SHA512</li> <li>Salsa20 &amp; ChaCha20</li> <li>Twofish</li>
</ul>
<p>At the time of this writing, I am not aware of any successful attacks against any of these functions. These are among the most-analyzed and widely-adopted crypto functions available.</p>
<p>The KDBX format allows the body cipher and key derivation function to be configured. If a flaw is discovered in one of these functions, you can hopefully just switch to a better function without needing to update this software. A later software release may phase out the use of any functions which are no longer secure.</p> <h3>Memory Protection</h3>
<p>It is not a good idea to keep secret information unencrypted in system memory for longer than is needed. The address space of your program can generally be read by a user with elevated privileges on the system. If your system is memory-constrained or goes into a hibernation mode, the contents of your address space could be written to a disk where it might be persisted for long time.</p>
<p>There might be system-level things you can do to reduce your risk, like using swap encryption and limiting system access to your program's address space while your program is running.</p>
<p><b>File::KDBX</b> helps minimize (but not eliminate) risk by keeping secrets encrypted in memory until accessed and zeroing out memory that holds secrets after they're no longer needed, but it's not a silver bullet.</p>
<p>For one thing, the encryption key is stored in the same address space. If core is dumped, the encryption key is available to be found out. But at least there is the chance that the encryption key and the encrypted secrets won't both be paged out together while memory-constrained.</p>
<p>Another problem is that some perls (somewhat notoriously) copy around memory behind the scenes willy nilly, and it's difficult know when perl makes a copy of a secret in order to be able to zero it out later. It might be impossible. The good news is that perls with SvPV copy-on-write (enabled by default beginning with perl 5.20) are much better in this regard. With COW, it's mostly possible to know what operations will cause perl to copy the memory of a scalar string, and the number of copies will be significantly reduced. There is a unit test named <i>t/memory-protection.t</i> in this distribution that can be run on POSIX systems to determine how well <b>File::KDBX</b> memory protection is working.</p>
<p>Memory protection also depends on how your application handles secrets. If your app code is handling scalar strings with secret information, it's up to you to make sure its memory is zeroed out when no longer needed. &quot;erase&quot; in File::KDBX::Util et al. provide some tools to help accomplish this. Or if you're not too concerned about the risks memory protection is meant to mitigate, then maybe don't worry about it. The security policy of <b>File::KDBX</b> is to try hard to keep secrets protected while in memory so that your app might claim a high level of security, in case you care about that.</p>
<p>There are some memory protection strategies that <b>File::KDBX</b> does NOT use today but could in the future:</p>
<p>Many systems allow programs to mark unswappable pages. Secret information should ideally be stored in such pages. You could potentially use <b><a href="/docs/linux/man/2-mlockall/">mlockall</a></b>(2) (or equivalent for your system) in your own application to prevent the entire address space from being swapped.</p>
<p>Some systems provide special syscalls for storing secrets in memory while keeping the encryption key outside of the program's address space, like &quot;CryptProtectMemory&quot; for Windows. This could be a good option, though unfortunately not portable.</p> <h2>QUERY</h2>
<p>To find things in a KDBX database, you should use a filtered iterator. If you have an iterator, such as returned by &quot;entries&quot;, &quot;groups&quot; or even &quot;objects&quot; you can filter it using &quot;where&quot; in File::KDBX::Iterator.</p>

<pre>    my $filtered_entries = $kdbx-&gt;entries-&gt;where(\&amp;query);
</pre>
<p>A &quot;\&amp;query&quot; is just a subroutine that you can either write yourself or have generated for you from either a &quot;Simple Expression&quot; or &quot;Declarative Syntax&quot;. It's easier to have your query generated, so I'll cover that first.</p> <h3>Simple Expression</h3>
<p>A simple expression is mostly compatible with the KeePass 2 implementation described here &lt;https://keepass.info/help/base/search.html#mode_se&gt;.</p>
<p>An expression is a string with one or more space-separated terms. Terms with spaces can be enclosed in double quotes. Terms are negated if they are prefixed with a minus sign. A record must match every term on at least one of the given fields.</p>
<p>So a simple expression is something like what you might type into a search engine. You can generate a simple expression query using &quot;simple_expression_query&quot; in File::KDBX::Util or by passing the simple expression as a <b>scalar reference</b> to &quot;where&quot;.</p>
<p>To search for all entries in a database with the word &quot;canyon&quot; appearing anywhere in the title:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where(\'canyon', qw[title]);
</pre>
<p>Notice the first argument is a <b>scalarref</b>. This disambiguates a simple expression from other types of queries covered below.</p>
<p>As mentioned, a simple expression can have multiple terms. This simple expression query matches any entry that has the words &quot;red&quot; <b>and</b> &quot;canyon&quot; anywhere in the title:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where(\'red canyon', qw[title]);
</pre>
<p>Each term in the simple expression must be found for an entry to match.</p>
<p>To search for entries with &quot;red&quot; in the title but <b>not</b> &quot;canyon&quot;, just prepend &quot;canyon&quot; with a minus sign:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where(\'red -canyon', qw[title]);
</pre>
<p>To search over multiple fields simultaneously, just list them all. To search for entries with &quot;grocery&quot; (but not &quot;Foodland&quot;) in the title or notes:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where(\'grocery -Foodland', qw[title notes]);
</pre>
<p>The default operator is a case-insensitive regexp match, which is fine for searching text loosely. You can use just about any binary comparison operator that perl supports. To specify an operator, list it after the simple expression. For example, to search for any entry that has been used at least five times:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where(\5, '&gt;=', qw[usage_count]);
</pre>
<p>It helps to read it right-to-left, like &quot;usage_count is greater than or equal to 5&quot;.</p>
<p>If you find the disambiguating structures to be distracting or confusing, you can also use the &quot;simple_expression_query&quot; in File::KDBX::Util function as a more intuitive alternative. The following example is equivalent to the previous:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where(simple_expression_query(5, '&gt;=', qw[usage_count]));
</pre> <h3>Declarative Syntax</h3>
<p>Structuring a declarative query is similar to &quot;WHERE CLAUSES&quot; in SQL::Abstract, but you don't have to be familiar with that module. Just learn by examples here.</p>
<p>To search for all entries in a database titled &quot;My Bank&quot;:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where({ title =&gt; 'My Bank' });
</pre>
<p>The query here is &quot;{ title =&gt; 'My Bank' }&quot;. A hashref can contain key-value pairs where the key is an attribute of the thing being searched for (in this case an entry) and the value is what you want the thing's attribute to be to consider it a match. In this case, the attribute we're using as our match criteria is &quot;title&quot; in File::KDBX::Entry, a text field. If an entry has its title attribute equal to &quot;My Bank&quot;, it's a match.</p>
<p>A hashref can contain multiple attributes. The search candidate will be a match if <i>all</i> of the specified attributes are equal to their respective values. For example, to search for all entries with a particular URL <b>AND</b> username:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where({
        url      =&gt; 'https://example.com',
        username =&gt; 'neo',
    });
</pre>
<p>To search for entries matching <i>any</i> criteria, just change the hashref to an arrayref. To search for entries with a particular URL <b>OR</b> username:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where([ # &lt;-- Notice the square bracket
        url      =&gt; 'https://example.com',
        username =&gt; 'neo',
    ]);
</pre>
<p>You can use different operators to test different types of attributes. The &quot;icon_id&quot; in File::KDBX::Entry attribute is a number, so we should use a number comparison operator. To find entries using the smartphone icon:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where({
        icon_id =&gt; { '==', ICON_SMARTPHONE },
    });
</pre>
<p>Note: &quot;ICON_SMARTPHONE&quot; in File::KDBX::Constants is just a constant from File::KDBX::Constants. It isn't special to this example or to queries generally. We could have just used a literal number.</p>
<p>The important thing to notice here is how we wrapped the condition in another hashref with a single key-value pair where the key is the name of an operator and the value is the thing to match against. The supported operators are:</p>
<ul> <li>&quot;eq&quot; - String equal</li> <li>&quot;ne&quot; - String not equal</li> <li>&quot;lt&quot; - String less than</li> <li>&quot;gt&quot; - String greater than</li> <li>&quot;le&quot; - String less than or equal</li> <li>&quot;ge&quot; - String greater than or equal</li> <li>&quot;==&quot; - Number equal</li> <li>&quot;!=&quot; - Number not equal</li> <li>&quot;&lt;&quot; - Number less than</li> <li>&quot;&gt;&quot; - Number greater than</li> <li>&quot;&lt;=&quot; - Number less than or equal</li> <li>&quot;&gt;=&quot; - Number less than or equal</li> <li>&quot;=~&quot; - String match regular expression</li> <li>&quot;!~&quot; - String does not match regular expression</li> <li>&quot;!&quot; - Boolean false</li> <li>&quot;!!&quot; - Boolean true</li>
</ul>
<p>Other special operators:</p>
<ul> <li>&quot;-true&quot; - Boolean true</li> <li>&quot;-false&quot; - Boolean false</li> <li>&quot;-not&quot; - Boolean false (alias for &quot;-false&quot;)</li> <li>&quot;-defined&quot; - Is defined</li> <li>&quot;-undef&quot; - Is not defined</li> <li>&quot;-empty&quot; - Is empty</li> <li>&quot;-nonempty&quot; - Is not empty</li> <li>&quot;-or&quot; - Logical or</li> <li>&quot;-and&quot; - Logical and</li>
</ul>
<p>Let's see another example using an explicit operator. To find all groups except one in particular (identified by its &quot;uuid&quot; in File::KDBX::Group), we can use the &quot;ne&quot; (string not equal) operator:</p>

<pre>    my $groups = $kdbx-&gt;groups-&gt;where(
        uuid =&gt; {
            'ne' =&gt; uuid('596f7520-6172-6520-7370-656369616c2e'),
        },
    );
</pre>
<p>Note: &quot;uuid&quot; in File::KDBX::Util is a little utility function to convert a UUID in its pretty form into bytes. This utility function isn't special to this example or to queries generally. It could have been written with a literal such as &quot;\x59\x6f\x75\x20\x61...&quot;, but that's harder to read.</p>
<p>Notice we searched for groups this time. Finding groups works exactly the same as it does for entries.</p>
<p>Notice also that we didn't wrap the query in hashref curly-braces or arrayref square-braces. Those are optional. By default it will only match ALL attributes (as if there were curly-braces).</p>
<p>Testing the truthiness of an attribute is a little bit different because it isn't a binary operation. To find all entries with the password quality check disabled:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where('!' =&gt; 'quality_check');
</pre>
<p>This time the string after the operator is the attribute name rather than a value to compare the attribute against. To test that a boolean value is true, use the &quot;!!&quot; operator (or &quot;-true&quot; if &quot;!!&quot; seems a little too weird for your taste):</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where('!!'  =&gt; 'quality_check');
    my $entries = $kdbx-&gt;entries-&gt;where(-true =&gt; 'quality_check');  # same thing
</pre>
<p>Yes, there is also a &quot;-false&quot; and a &quot;-not&quot; if you prefer one of those over &quot;!&quot;. &quot;-false&quot; and &quot;-not&quot; (along with &quot;-true&quot;) are also special in that you can use them to invert the logic of a subquery. These are logically equivalent:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where(-not =&gt; { title =&gt; 'My Bank' });
    my $entries = $kdbx-&gt;entries-&gt;where(title =&gt; { 'ne' =&gt; 'My Bank' });
</pre>
<p>These special operators become more useful when combined with two more special operators: &quot;-and&quot; and &quot;-or&quot;. With these, it is possible to construct more interesting queries with groups of logic. For example:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where({
        title   =&gt; { '=~', qr/bank/ },
        -not    =&gt; {
            -or     =&gt; {
                notes   =&gt; { '=~', qr/business/ },
                icon_id =&gt; { '==', ICON_TRASHCAN_FULL },
            },
        },
    });
</pre>
<p>In English, find entries where the word &quot;bank&quot; appears anywhere in the title but also do not have either the word &quot;business&quot; in the notes or are using the full trashcan icon.</p> <h3>Subroutine Query</h3>
<p>Lastly, as mentioned at the top, you can ignore all this and write your own subroutine. Your subroutine will be called once for each object being searched over. The subroutine should match the candidate against whatever criteria you want and return true if it matches or false to skip. To do this, just pass your subroutine coderef to &quot;where&quot;.</p>
<p>To review the different types of queries, these are all equivalent to find all entries in the database titled &quot;My Bank&quot;:</p>

<pre>    my $entries = $kdbx-&gt;entries-&gt;where(\'&quot;My Bank&quot;', 'eq', qw[title]);     # simple expression
    my $entries = $kdbx-&gt;entries-&gt;where(title =&gt; 'My Bank');                # declarative syntax
    my $entries = $kdbx-&gt;entries-&gt;where(sub { $_-&gt;title eq 'My Bank' });    # subroutine query
</pre>
<p>This is a trivial example, but of course your subroutine can be arbitrarily complex.</p>
<p>All of these query mechanisms described in this section are just tools, each with its own set of limitations. If the tools are getting in your way, you can of course iterate over the contents of a database and implement your own query logic, like this:</p>

<pre>    my $entries = $kdbx-&gt;entries;
    while (my $entry = $entries-&gt;next) {
        if (wanted($entry)) {
            do_something($entry);
        }
        else {
            ...
        }
    }
</pre> <h3>Iteration</h3>
<p>Iterators are the built-in way to navigate or walk the database tree. You get an iterator from &quot;entries&quot;, &quot;groups&quot; and &quot;objects&quot;. You can specify the search algorithm to iterate over objects in different orders using the &quot;algorithm&quot; option, which can be one of these constants:</p>
<ul> <li>&quot;ITERATION_IDS&quot; - Iterative deepening search (default)</li> <li>&quot;ITERATION_DFS&quot; - Depth-first search</li> <li>&quot;ITERATION_BFS&quot; - Breadth-first search</li>
</ul>
<p>When iterating over objects generically, groups always precede their direct entries (if any). When the &quot;history&quot; option is used, current entries always precede historical entries.</p>
<p>If you have a database tree like this:</p>

<pre>    Database
    - Root
        - Group1
            - EntryA
            - Group2
                - EntryB
        - Group3
            - EntryC
</pre>
<ul> <li>IDS order of groups is: Root, Group1, Group2, Group3</li> <li>IDS order of entries is: EntryA, EntryB, EntryC</li> <li>IDS order of objects is: Root, Group1, EntryA, Group2, EntryB, Group3, EntryC</li> <li>DFS order of groups is: Group2, Group1, Group3, Root</li> <li>DFS order of entries is: EntryB, EntryA, EntryC</li> <li>DFS order of objects is: Group2, EntryB, Group1, EntryA, Group3, EntryC, Root</li> <li>BFS order of groups is: Root, Group1, Group3, Group2</li> <li>BFS order of entries is: EntryA, EntryC, EntryB</li> <li>BFS order of objects is: Root, Group1, EntryA, Group3, EntryC, Group2, EntryB</li>
</ul> <h2>SYNCHRONIZING</h2>
<p><b>TODO</b> - This is a planned feature, not yet implemented.</p> <h2>ERRORS</h2>
<p>Errors in this package are constructed as File::KDBX::Error objects and propagated using perl's built-in mechanisms. Fatal errors are propagated using &quot;die LIST&quot; in perlfunc and non-fatal errors (a.k.a. warnings) are propagated using &quot;warn LIST&quot; in perlfunc while adhering to perl's warnings system. If you're already familiar with these mechanisms, you can skip this section.</p>
<p>You can catch fatal errors using &quot;eval BLOCK&quot; in perlfunc (or something like Try::Tiny) and non-fatal errors using $SIG{__WARN__} (see &quot;%SIG&quot; in perlvar). Examples:</p>

<pre>    use File::KDBX::Error qw(error);
    my $key = '';   # uh oh
    eval {
        $kdbx-&gt;load_file('whatever.kdbx', $key);
    };
    if (my $error = error($@)) {
        handle_missing_key($error) if $error-&gt;type eq 'key.missing';
        $error-&gt;throw;
    }
</pre>
<p>or using &quot;Try::Tiny&quot;:</p>

<pre>    try {
        $kdbx-&gt;load_file('whatever.kdbx', $key);
    }
    catch {
        handle_error($_);
    };
</pre>
<p>Catching non-fatal errors:</p>

<pre>    my @warnings;
    local $SIG{__WARN__} = sub { push @warnings, $_[0] };
    $kdbx-&gt;load_file('whatever.kdbx', $key);
    handle_warnings(@warnings) if @warnings;
</pre>
<p>By default perl prints warnings to &quot;STDERR&quot; if you don't catch them. If you don't want to catch them and also don't want them printed to &quot;STDERR&quot;, you can suppress them lexically (perl v5.28 or higher required):</p>

<pre>    {
        no warnings 'File::KDBX';
        ...
    }
</pre>
<p>or locally:</p>

<pre>    {
        local $File::KDBX::WARNINGS = 0;
        ...
    }
</pre>
<p>or globally in your program:</p>

<pre>    $File::KDBX::WARNINGS = 0;
</pre>
<p>You cannot suppress fatal errors, and if you don't catch them your program will exit.</p> <h2>ENVIRONMENT</h2>
<p>This software will alter its behavior depending on the value of certain environment variables:</p>
<ul> <li>&quot;PERL_FILE_KDBX_XS&quot; - Do not use File::KDBX::XS if false (default: true)</li> <li>&quot;PERL_ONLY&quot; - Do not use File::KDBX::XS if true (default: false)</li> <li>&quot;NO_FORK&quot; - Do not fork if true (default: false)</li>
</ul> <h2>SEE ALSO</h2>
<ul> <li>KeePass Password Safe &lt;https://keepass.info/&gt; - The original KeePass</li> <li>KeePassXC &lt;https://keepassxc.org/&gt; - Cross-Platform Password Manager written in C++</li> <li>File::KeePass has overlapping functionality. It's good but has a backlog of some pretty critical bugs and lacks support for newer KDBX features.</li>
</ul> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
