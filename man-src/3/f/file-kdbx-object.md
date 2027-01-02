---
title: "File::KDBX::Object(3)"
name: "file-kdbx-object"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-object/"
description: "File::KDBX::Object – A KDBX database object"
---

<p>File::KDBX::Object – A KDBX database object</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>DESCRIPTION</h2>
<p>KDBX is an object database. This abstract class represents an object. You should not use this class directly but instead use its subclasses:</p>
<ul> <li>File::KDBX::Entry</li> <li>File::KDBX::Group</li>
</ul>
<p>There is some functionality shared by both types of objects, and that's what this class provides.</p>
<p>Each object can be connected with a File::KDBX database or be disconnected. A disconnected object exists in memory but will not be persisted when dumping a database. It is also possible for an object to be connected with a database but not be part of the object tree (i.e. is not the root group or any subroup or entry). A disconnected object or an object not part of the object tree of a database can be added to a database using one of:</p>
<ul> <li>&quot;add_entry&quot; in File::KDBX</li> <li>&quot;add_group&quot; in File::KDBX</li> <li>&quot;add_entry&quot; in File::KDBX::Group</li> <li>&quot;add_group&quot; in File::KDBX::Group</li> <li>&quot;add_historical_entry&quot; in File::KDBX::Entry</li>
</ul>
<p>It is possible to copy or move objects between databases, but <b>DO NOT</b> include the same object in more than one database at once or there could be some strange aliasing effects (i.e. changes in one database might effect another in unexpected ways). This could lead to difficult-to-debug problems. It is similarly not safe or valid to add the same object multiple times to the same database. For example:</p>

<pre>    my $entry = File::KDBX::Entry-&gt;(title =&gt; 'Whatever');
    # DO NOT DO THIS:
    $kdbx-&gt;add_entry($entry);
    $another_kdbx-&gt;add_entry($entry);
    # DO NOT DO THIS:
    $kdbx-&gt;add_entry($entry);
    $kdbx-&gt;add_entry($entry); # again
</pre>
<p>Instead, do this:</p>

<pre>    # Copy an entry to multiple databases:
    $kdbx-&gt;add_entry($entry);
    $another_kdbx-&gt;add_entry($entry-&gt;clone);
    # OR move an existing entry from one database to another:
    $another_kdbx-&gt;add_entry($entry-&gt;remove);
</pre> <h2>ATTRIBUTES</h2> <h3>kdbx</h3>
<pre>    $kdbx = $object-&gt;kdbx;
    $object-&gt;kdbx($kdbx);
</pre>
<p>Get or set the File::KDBX instance connected with this object. Throws if the object is disconnected. Other object methods might only work if the object is connected to a database and so they might also throw if the object is disconnected. If you're not sure if an object is connected, try &quot;is_connected&quot;.</p> <h3>uuid</h3>
<p>128-bit UUID identifying the object within the connected database.</p> <h3>icon_id</h3>
<p>Integer representing a default icon. See &quot;:icon&quot; in File::KDBX::Constants for valid values.</p> <h3>custom_icon_uuid</h3>
<p>128-bit UUID identifying a custom icon within the connected database.</p> <h3>tags</h3>
<p>Text string with arbitrary tags which can be used to build a taxonomy.</p> <h3>previous_parent_group</h3>
<p>128-bit UUID identifying a group within the connected database the previously contained the object.</p> <h3>last_modification_time</h3>
<p>Date and time when the entry was last modified.</p> <h3>creation_time</h3>
<p>Date and time when the entry was created.</p> <h3>last_access_time</h3>
<p>Date and time when the entry was last accessed.</p> <h3>expiry_time</h3>
<p>Date and time when the entry expired or will expire.</p> <h3>expires</h3>
<p>Boolean value indicating whether or not an entry is expired.</p> <h3>usage_count</h3>
<p>The number of times an entry has been used, which typically means how many times the <b>Password</b> string has been accessed.</p> <h3>location_changed</h3>
<p>Date and time when the entry was last moved to a different parent group.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $object = File::KDBX::Object-&gt;new;
    $object = File::KDBX::Object-&gt;new(%attributes);
    $object = File::KDBX::Object-&gt;new(\%data);
    $object = File::KDBX::Object-&gt;new(\%data, $kdbx);
</pre>
<p>Construct a new KDBX object.</p>
<p>There is a subtlety to take note of. There is a significant difference between:</p>

<pre>    File::KDBX::Entry-&gt;new(username =&gt; 'iambatman');
</pre>
<p>and:</p>

<pre>    File::KDBX::Entry-&gt;new({username =&gt; 'iambatman'}); # WRONG
</pre>
<p>In the first, an empty object is first created and then initialized with whatever <i>attributes</i> are given. In the second, a hashref is blessed and essentially becomes the object. The significance is that the hashref key-value pairs will remain as-is so the structure is expected to adhere to the shape of a raw <b>Object</b> (which varies based on the type of object), whereas with the first the attributes will set the structure in the correct way (just like using the object accessors / getters / setters).</p>
<p>The second example isn't <i>generally</i> wrong -- this type of construction is supported for a reason, to allow for working with KDBX objects at a low level -- but it is wrong in this specific case only because &quot;{username =&gt; $str}&quot; isn't a valid raw KDBX entry object. The &quot;username&quot; attribute is really a proxy for the &quot;UserName&quot; string, so the equivalent raw entry object should be &quot;{strings =&gt; {UserName =&gt; {value =&gt; $str}}}&quot;. These are roughly equivalent:</p>

<pre>    File::KDBX::Entry-&gt;new(username =&gt; 'iambatman');
    File::KDBX::Entry-&gt;new({strings =&gt; {UserName =&gt; {value =&gt; 'iambatman'}}});
</pre>
<p>If this explanation went over your head, that's fine. Just stick with the attributes since they are typically easier to use correctly and provide the most convenience. If in the future you think of some kind of KDBX object manipulation you want to do that isn't supported by the accessors and methods, just know you <i>can</i> access an object's data directly.</p> <h3>init</h3>
<pre>    $object = $object-&gt;init(%attributes);
</pre>
<p>Called by the constructor to set attributes. You normally should not call this.</p> <h3>wrap</h3>
<pre>    $object = File::KDBX::Object-&gt;wrap($object);
</pre>
<p>Ensure that a KDBX object is blessed.</p> <h3>label</h3>
<pre>    $label = $object-&gt;label;
    $object-&gt;label($label);
</pre>
<p>Get or set the object's label, a text string that can act as a non-unique identifier. For an entry, the label is its title string. For a group, the label is its name.</p> <h3>clone</h3>
<pre>    $object_copy = $object-&gt;clone(%options);
    $object_copy = File::KDBX::Object-&gt;new($object);
</pre>
<p>Make a clone of an object. By default the clone is indeed an exact copy that is connected to the same database but not actually included in the object tree (i.e. it has no parent group). Some options are allowed to get different effects:</p>
<ul> <li>&quot;new_uuid&quot; - If set, generate a new UUID for the copy (default: false)</li> <li>&quot;parent&quot; - If set, add the copy to the same parent group, if any (default: false)</li> <li>&quot;relabel&quot; - If set, append &quot; - Copy&quot; to the object's title or name (default: false)</li> <li>&quot;entries&quot; - If set, copy child entries, if any (default: true)</li> <li>&quot;groups&quot; - If set, copy child groups, if any (default: true)</li> <li>&quot;history&quot; - If set, copy entry history, if any (default: true)</li> <li>&quot;reference_password&quot; - Toggle whether or not cloned entry's Password string should be set as a field reference to the original entry's Password string (default: false)</li> <li>&quot;reference_username&quot; - Toggle whether or not cloned entry's UserName string should be set as a field reference to the original entry's UserName string (default: false)</li>
</ul> <h3>is_connected</h3>
<pre>    $bool = $object-&gt;is_connected;
</pre>
<p>Determine whether or not an object is connected to a database.</p> <h3>id</h3>
<pre>    $string_uuid = $object-&gt;id;
    $string_uuid = $object-&gt;id($delimiter);
</pre>
<p>Get the unique identifier for this object as a <b>formatted</b> UUID string, typically for display purposes. You could use this to compare with other identifiers formatted with the same delimiter, but it is more efficient to use the raw UUID for that purpose (see &quot;uuid&quot;).</p>
<p>A delimiter can optionally be provided to break up the UUID string visually. See &quot;format_uuid&quot; in File::KDBX::Util.</p> <h3>group</h3>
<pre>    $parent_group = $object-&gt;group;
    $object-&gt;group($parent_group);
</pre>
<p>Get or set the parent group to which an object belongs or &quot;undef&quot; if it belongs to no group.</p> <h3>lineage</h3>
<pre>    \@lineage = $object-&gt;lineage;
    \@lineage = $object-&gt;lineage($base_group);
</pre>
<p>Get the direct line of ancestors from $base_group (default: the root group) to an object. The lineage includes the base group but <i>not</i> the target object. Returns &quot;undef&quot; if the target is not in the database structure. Returns an empty arrayref is the object itself is a root group.</p> <h3>remove</h3>
<pre>    $object = $object-&gt;remove(%options);
</pre>
<p>Remove an object from its parent. If the object is a group, all contained objects stay with the object and so are removed as well, just like cutting off a branch takes the leafs as well. Options:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;signal&quot; Whether or not to signal the removal to the connected database (default: true)</dd>
</dl> <h3>recycle</h3>
<pre>    $object = $object-&gt;recycle;
</pre>
<p>Remove an object from its parent and add it to the connected database's recycle bin group.</p> <h3>recycle_or_remove</h3>
<pre>    $object = $object-&gt;recycle_or_remove;
</pre>
<p>Recycle or remove an object, depending on the connected database's &quot;recycle_bin_enabled&quot; in File::KDBX. If the object is not connected to a database or is already in the recycle bin, remove it.</p> <h3>is_recycled</h3>
<pre>    $bool = $object-&gt;is_recycled;
</pre>
<p>Get whether or not an object is in a recycle bin.</p> <h3>tag_list</h3>
<pre>    @tags = $entry-&gt;tag_list;
</pre>
<p>Get a list of tags, split from &quot;tag&quot; using delimiters &quot;,&quot;, &quot;.&quot;, &quot;:&quot;, &quot;;&quot; and whitespace.</p> <h3>custom_icon</h3>
<pre>    $image_data = $object-&gt;custom_icon;
    $image_data = $object-&gt;custom_icon($image_data, %attributes);
</pre>
<p>Get or set an icon image. Returns &quot;undef&quot; if there is no custom icon set. Setting a custom icon will change the &quot;custom_icon_uuid&quot; attribute.</p>
<p>Custom icon attributes (supported in KDBX4.1 and greater):</p>
<ul> <li>&quot;name&quot; - Name of the icon (text)</li> <li>&quot;last_modification_time&quot; - Just what it says (datetime)</li>
</ul> <h3>custom_data</h3>
<pre>    \%all_data = $object-&gt;custom_data;
    $object-&gt;custom_data(\%all_data);
    \%data = $object-&gt;custom_data($key);
    $object-&gt;custom_data($key =&gt; \%data);
    $object-&gt;custom_data(%data);
    $object-&gt;custom_data(key =&gt; $value, %data);
</pre>
<p>Get and set custom data. Custom data is metadata associated with an object. It is a set of key-value pairs used to store arbitrary data, usually used by software like plug-ins to keep track of state rather than by end users.</p>
<p>Each data item can have a few attributes associated with it.</p>
<ul> <li>&quot;key&quot; - A unique text string identifier used to look up the data item (required)</li> <li>&quot;value&quot; - A text string value (required)</li> <li>&quot;last_modification_time&quot; (optional, KDBX4.1+)</li>
</ul> <h3>custom_data_value</h3>
<pre>    $value = $object-&gt;custom_data_value($key);
</pre>
<p>Exactly the same as &quot;custom_data&quot; except returns just the custom data's value rather than a structure of attributes. This is a shortcut for:</p>

<pre>    my $data = $object-&gt;custom_data($key);
    my $value = defined $data ? $data-&gt;{value} : undef;
</pre> <h3>begin_work</h3>
<pre>    $txn = $object-&gt;begin_work(%options);
    $object-&gt;begin_work(%options);
</pre>
<p>Begin a new transaction. Returns a File::KDBX::Transaction object that can be scoped to ensure a rollback occurs if exceptions are thrown. Alternatively, if called in void context, there will be no <b>File::KDBX::Transaction</b> and it is instead your responsibility to call &quot;commit&quot; or &quot;rollback&quot; as appropriate. It is undefined behavior to call these if a <b>File::KDBX::Transaction</b> exists. Recursive transactions are allowed.</p>
<p>Signals created during a transaction are delayed until all transactions are resolved. If the outermost transaction is committed, then the signals are de-duplicated and delivered. Otherwise the signals are dropped. This means that the KDBX database will not fix broken references or mark itself dirty until after the transaction is committed.</p>
<p>How it works: With the beginning of a transaction, a snapshot of the object is created. In the event of a rollback, the object's data is replaced with data from the snapshot.</p>
<p>By default, the snapshot is shallow (i.e. does not include subroups, entries or historical entries). This means that only modifications to the object itself (its data, fields, strings, etc.) are atomic; modifications to subroups etc., including adding or removing items, are auto-committed instantly and will persist regardless of the result of the pending transaction. You can override this for groups, entries and history independently using options:</p>
<ul> <li>&quot;entries&quot; - If set, snapshot entries within a group, deeply (default: false)</li> <li>&quot;groups&quot; - If set, snapshot subroups within a group, deeply (default: false)</li> <li>&quot;history&quot; - If set, snapshot historical entries within an entry (default: false)</li>
</ul>
<p>For example, if you begin a transaction on a group object using the &quot;entries&quot; option, like this:</p>

<pre>    $group-&gt;begin_work(entries =&gt; 1);
</pre>
<p>Then if you modify any of the group's entries OR add new entries OR delete entries, all of that will be undone if the transaction is rolled back. With a default-configured transaction, however, changes to entries are kept even if the transaction is rolled back.</p> <h3>commit</h3>
<pre>    $object-&gt;commit;
</pre>
<p>Commit a transaction, making updates to $object permanent. Returns itself to allow method chaining.</p> <h3>rollback</h3>
<pre>    $object-&gt;rollback;
</pre>
<p>Roll back the most recent transaction, throwing away any updates to the &quot;object&quot; made since the transaction began. Returns itself to allow method chaining.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
