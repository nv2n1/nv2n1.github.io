---
title: "SVN::Fs(3)"
name: "svn-fs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-fs/"
description: "SVN::Fs – Subversion filesystem functions"
---

<p>SVN::Fs – Subversion filesystem functions</p> <h2>DESCRIPTION</h2>
<p>SVN::Fs wraps the functions in svn_fs.h. The actual namespace for filesystem objects is &quot;_p_svn_fs_t&quot;.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>SVN::Fs::berkeley_logfiles($path, $only_unused)</dt> 
 
<dt>SVN::Fs::berkeley_recover($path)</dt> 
 
<dt>SVN::Fs::check_related($id1, $id2)</dt> 
 
<dt>SVN::Fs::compare_ids($id1, $id2)</dt> 
 
<dt>SVN::Fs::contents_changed($root1, $path1, $root2, $path2)</dt> 
 
<dt>SVN::Fs::create($path, $config)</dt> 
 
<dt>SVN::Fs::delete_fs($path)</dt> 
 
<dt>SVN::Fs::deltify_revision($fs, $rev)</dt> 
 
<dt>SVN::Fs::get_file_delta_stream($source_root, $source_path, $target_root, $target_path)</dt> 
 
<dt>SVN::Fs::hotcopy($src_path, $dest_path, $clean)</dt> 
 
<dt>SVN::Fs::initialize($pool)</dt> 
 
<dt>SVN::Fs::merge($source_root, $source_path, $target_root, $target_path, $ancestor_root, $ancestor_path)</dt> 
 
<dt>SVN::Fs::open($path, $config)</dt> 
 
<dt>SVN::Fs::path($fs)</dt> 
 
<dt>SVN::Fs::print_modules($s)</dt> 
<dd>TODO - doesn't work, segfaults if $s is null, doesn't do anything if its an empty string</dd> 
<dt>SVN::Fs::props_changed($root1, $path1, $root2, $path2)</dt> 
<dd>See also &quot;SVN::Fs::contents_changed&quot;</dd> 
<dt>SVN::Fs::purge_txn($fs, $txn_id)</dt> 
<dd>Cleanup the transaction $txn_id, removing it completely from the filesystem $fs.</dd> 
<dt>SVN::Fs::set_warning_func($fs, $code, $baton)</dt> 
 
<dt>SVN::Fs::unparse_id($id)</dt> 
<dd>Return a string containing the unparsed form of the node or node revision id $id, which must be a &quot;_p_svn_fs_id_t&quot; object. <p>TODO - why isn't this a method of that object?</p> </dd> 
<dt><b>SVN::Fs::version()</b></dt> 
<dd>TODO - what can we do with the _p_svn_version_t value returned?</dd> 
<dt>SVN::Fs::create_access($username)</dt> 
<dd>Return a new &quot;_p_svn_fs_access_t&quot; object representing $username. $username is presumed to have been authenticated by the caller.</dd>
</dl> <h2>_p_svn_fs_t</h2>
<dl> 
<dt>$fs-&gt;begin_txn($rev)</dt> 
<dd>Creates a new transaction in the repository, and returns a &quot;_p_svn_fs_txn_t&quot; object representing it. The new transaction's base revision will be $rev, which should be a number.</dd> 
<dt>$fs-&gt;change_rev_prop</dt> 
 
<dt>$fs-&gt;<b>generate_lock_token()</b></dt> 
<dd>Generate a unique lock-token using $fs. <p>TODO - translate this to apply to Perl: This can be used in to populate lock-&gt;token before calling <b>svn_fs_attach_lock()</b>.</p> </dd> 
<dt>$fs-&gt;<b>get_access()</b></dt> 
<dd>The filesystem's current access context, as a &quot;_p_svn_fs_access_t&quot; object. Returns undef if no access context has been set with the set_access() method.</dd> 
<dt>$fs-&gt;get_lock</dt> 
 
<dt>$fs-&gt;get_locks</dt> 
 
<dt>$fs-&gt;<b>get_uuid()</b></dt> 
<dd>The UUID associated with $fs.</dd> 
<dt>$fs-&gt;<b>list_transactions()</b></dt> 
<dd>A reference to an array of all currently active transactions in the filesystem. Each one is a string containing the transaction's ID, suitable for passing to &quot;$fs-&gt;open_txn()&quot;.</dd> 
<dt>$fs-&gt;lock</dt> 
 
<dt>$fs-&gt;open_txn($name)</dt> 
<dd>Get a transaction in the repository by name. Returns a &quot;_p_svn_fs_txn_t&quot; object.</dd> 
<dt>$fs-&gt;revision_prop($rev, $propname)</dt> 
<dd>The value of revision property $propname in revision $rev.</dd> 
<dt>$fs-&gt;revision_proplist($rev)</dt> 
<dd>A hashref containing the names and values of all revision properties from revision $rev.</dd> 
<dt>$fs-&gt;revision_root</dt> 
 
<dt>$fs-&gt;set_access($access)</dt> 
<dd>Associate an access context with an open filesystem. <p>This method can be run multiple times on the same open filesystem, in order to change the filesystem access context for different filesystem operations. $access should be a &quot;_p_svn_fs_access_t&quot; object, or undef to disassociate the current access context from the filesystem.</p> </dd> 
<dt>$fs-&gt;set_uuid($uuid)</dt> 
<dd>Associate $uuid with $fs.</dd> 
<dt>$fs-&gt;unlock</dt> 
 
<dt>$fs-&gt;<b>youngest_rev()</b></dt> 
<dd>Return the number of the youngest revision in the filesystem. The oldest revision in any filesystem is numbered zero.</dd>
</dl> <h2>_p_svn_fs_root_t</h2>
<dl> 
<dt>$root-&gt;apply_text</dt> 
 
<dt>$root-&gt;apply_textdelta</dt> 
 
<dt>$root-&gt;change_node_prop($path, $propname, $value)</dt> 
 
<dt>$root-&gt;check_path($path)</dt> 
<dd>Kind of node at $path. A number which matches one of these constants: $SVN::Node::none, $SVN::Node::file, $SVN::Node::dir, $SVN::Node::unknown.</dd> 
<dt>$root-&gt;close_root</dt> 
 
<dt>$root-&gt;closest_copy</dt> 
 
<dt>$root-&gt;copied_from</dt> 
 
<dt>$root-&gt;copy</dt> 
 
<dt>$root-&gt;delete</dt> 
 
<dt>$root-&gt;dir_entries</dt> 
 
<dt>$root-&gt;file_contents</dt> 
 
<dt>$root-&gt;file_length</dt> 
 
<dt>$root-&gt;file_md5_checksum</dt> 
 
<dt>$root-&gt;<b>fs()</b></dt> 
<dd>The filesystem to which $root belongs, as a &quot;_p_svn_fs_t&quot; object.</dd> 
<dt>$root-&gt;is_dir($path)</dt> 
<dd>True if there is a node at $path which is a directory.</dd> 
<dt>$root-&gt;is_file($path)</dt> 
<dd>True if there is a node at $path which is a file.</dd> 
<dt>$root-&gt;<b>is_revision_root()</b></dt> 
<dd>True if the root comes from a revision (i.e., the contents has already been committed).</dd> 
<dt>$root-&gt;<b>is_txn_root()</b></dt> 
<dd>True if the root comes from a transaction.</dd> 
<dt>$root-&gt;make_dir</dt> 
 
<dt>$root-&gt;make_file</dt> 
 
<dt>$root-&gt;node_created_path($path)</dt> 
 
<dt>$root-&gt;node_created_rev($path)</dt> 
 
<dt>$root-&gt;node_history($path)</dt> 
<dd>TODO - _p_svn_fs_history_t</dd> 
<dt>$root-&gt;node_id($path)</dt> 
 
<dt>$root-&gt;node_prop($path, $propname)</dt> 
 
<dt>$root-&gt;node_proplist($path)</dt> 
 
<dt>$root-&gt;<b>paths_changed()</b></dt> 
<dd>A reference to a hash indicating what changes are made in the root. The keys are the paths of the files changed, starting with &quot;/&quot; to indicate the top-level directory of the repository. The values are &quot;_p_svn_fs_path_change_t&quot; objects which contain information about what kind of changes are made.</dd> 
<dt>$root-&gt;revision_link</dt> 
 
<dt>$root-&gt;revision_root_revision</dt> 
<dd>Revision number of the revision the root comes from. For transaction roots, returns $SVN::Core::INVALID_REVNUM.</dd>
</dl> <h2>_p_svn_fs_history_t</h2>
<dl> 
<dt>$history-&gt;<b>location()</b></dt> 
<dd>In list context, a list of two items: the path to the node whose history this is, and the revision number in which it exists. In scalar context returns only the revision number.</dd> 
<dt>$history-&gt;prev($cross_copies)</dt> 

</dl> <h2>_p_svn_fs_txn_t</h2>
<dl> 
<dt>$txn-&gt;<b>abort()</b></dt> 
<dd>Abort the transaction. Any changes made in $txn are discarded, and the filesystem is left unchanged. <p>Note: This function first sets the state of $txn to 'dead', and then attempts to purge it and any related data from the filesystem. If some part of the cleanup process fails, $txn and some portion of its data may remain in the database after this function returns. Use &quot;$fs-&gt;purge_txn()&quot; to retry the transaction cleanup.</p> </dd> 
<dt>$txn-&gt;<b>base_revision()</b></dt> 
<dd>The transaction's base revision number.</dd> 
<dt>$txn-&gt;change_prop($name, $value)</dt> 
<dd>Add, change, or remove a property from the transaction. If $value is &quot;undef&quot; then the property $name is removed, if it exists. Otherwise the property $name is set to the new value.</dd> 
<dt>$txn-&gt;commit</dt> 
 
<dt>$txn-&gt;<b>name()</b></dt> 
<dd>Full name of the revision, in the same format as can be passed to &quot;$fs-&gt;open_txn()&quot;.</dd> 
<dt>$txn-&gt;prop($name)</dt> 
<dd>The value of the transaction's $name property.</dd> 
<dt>$txn-&gt;<b>proplist()</b></dt> 
<dd>A reference to a hash containing all the transaction's properties, keyed by name.</dd> 
<dt>$txn-&gt;<b>root()</b></dt> 
<dd>The root directory of the transaction, as a &quot;_p_svn_fs_root_t&quot; object.</dd>
</dl> <h2>_p_svn_fs_access_t</h2> <h3>SYNOPSIS</h3>
<pre>    my $access = SVN::Fs::create_access($username);
    my $access = $fs-&gt;get_access;
    $fs-&gt;set_access($access);
    my $username = $access-&gt;get_username;
    $access-&gt;add_lock_token($token);
</pre> <h3>METHODS</h3>
<dl> 
<dt>$access-&gt;add_lock_token($token)</dt> 
<dd>Push a lock-token into the access context. The context remembers all tokens it receives, and makes them available to fs functions.</dd> 
<dt>$access-&gt;get_username</dt> 
<dd>The username represented by the access context.</dd>
</dl> <h2>svn_fs_dirent_t</h2>
<p>An object representing a directory entry. Values of this type are returned as the values in the hash returned by &quot;$root-&gt;dir_entries()&quot;. They are like svn_dirent_t objects, but have less information.</p>
<dl> 
<dt>$dirent-&gt;<b>id()</b></dt> 
<dd>TODO</dd> 
<dt>$dirent-&gt;<b>kind()</b></dt> 
<dd>Node kind. A number which matches one of these constants: $SVN::Node::none, $SVN::Node::file, $SVN::Node::dir, $SVN::Node::unknown.</dd> 
<dt>$dirent-&gt;<b>name()</b></dt> 
<dd>The filename of the directory entry.</dd>
</dl> <h2>_p_svn_fs_path_change_t</h2>
<dl> 
<dt>$change-&gt;<b>change_kind()</b></dt> 
<dd>The type of change made. A number which matches one of the following:</dd>
</dl> <dl> 
<dt>$SVN::Fs::PathChange::modify</dt> 
<dd>Content at path modified.</dd> 
<dt>$SVN::Fs::PathChange::add</dt> 
<dd>Path added in transaction.</dd> 
<dt>$SVN::Fs::PathChange::delete</dt> 
<dd>Path removed in transaction.</dd> 
<dt>$SVN::Fs::PathChange::replace</dt> 
<dd>Path removed and re-added in transaction.</dd> 
<dt>$SVN::Fs::PathChange::reset</dt> 
<dd>Ignore all previous change items for path (internal-use only).</dd>
</dl> 
<dl> 
<dt>$change-&gt;<b>node_rev_id()</b></dt> 
<dd>Node revision id of changed path. A &quot;_p_svn_fs_id_t&quot; object.</dd> 
<dt>$change-&gt;<b>prop_mod()</b></dt> 
<dd>True if the properties were modified.</dd> 
<dt>$change-&gt;<b>text_mod()</b></dt> 
<dd>True if the text (content) was modified.</dd>
</dl> <h2>COPYRIGHT</h2>
<pre>    Licensed to the Apache Software Foundation (ASF) under one
    or more contributor license agreements.  See the NOTICE file
    distributed with this work for additional information
    regarding copyright ownership.  The ASF licenses this file
    to you under the Apache License, Version 2.0 (the
    &quot;License&quot;); you may not use this file except in compliance
    with the License.  You may obtain a copy of the License at
      http://www.apache.org/licenses/LICENSE-2.0
    Unless required by applicable law or agreed to in writing,
    software distributed under the License is distributed on an
    &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
    KIND, either express or implied.  See the License for the
    specific language governing permissions and limitations
    under the License.
</pre>
