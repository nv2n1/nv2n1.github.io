---
title: "SVN::Wc(3)"
name: "svn-wc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-wc/"
description: "SVN::Wc – Subversion working copy functions"
---

<p>SVN::Wc – Subversion working copy functions</p> <h2>SYNOPSIS</h2>
<pre><code>Incomplete</code></pre><h2>FUNCTIONS</h2>
<dl> 
<dt>SVN::Wc::parse_externals_description3($parent_directory, $desc, $canonicalize_url, $pool);</dt> 
<dd>Parse the string $desc as an &quot;svn:externals&quot; value and return a reference to an array of _p_svn_wc_external_item2_t objects. If $canonicalize_url is true, canonicalize the &quot;url&quot; member of those objects. $parent_directory is only used in constructing error strings.</dd>
</dl> <h2>OBJECTS</h2> <h3>svn_wc_status2_t</h3>
<dl> 
<dt>$wcstat-&gt;<b>entry()</b></dt> 
<dd>A svn_wc_entry_t object for the item. Can be undef if not under version control.</dd> 
<dt>$wcstat-&gt;<b>text_status()</b></dt> 
<dd>An integer representing the status of the item's text. Can be one of the $SVN::Wc::Status::* constants.</dd> 
<dt>$wcstat-&gt;<b>prop_status()</b></dt> 
<dd>An integer representing the status of the item's properties. Can be one of the $SVN::Wc::Status::* constants.</dd> 
<dt>$wcstat-&gt;<b>locked()</b></dt> 
<dd>A boolean telling if the item is locked. A directory can be locked if a working copy update was interrupted.</dd> 
<dt>$wcstat-&gt;<b>copied()</b></dt> 
<dd>A boolean telling if the item was copied. A file or directory can be copied if it's scheduled for addition-with-history (or part of a subtree that is scheduled as such).</dd> 
<dt>$wcstat-&gt;<b>switched()</b></dt> 
<dd>A boolean telling if the item was switched. A file or directory can be switched if the switch command has been used.</dd> 
<dt>$wcstat-&gt;<b>repos_text_status()</b></dt> 
<dd>An integer representing the status of the item's text in the repository. Can be one of the $SVN::Wc::Status::* constants.</dd> 
<dt>$wcstat-&gt;<b>repos_prop_status()</b></dt> 
<dd>An integer representing the status of the item's properties in the repository. Can be one of the $SVN::Wc::Status::* constants.</dd> 
<dt>$wcstat-&gt;<b>repos_lock()</b></dt> 
<dd>A svn_lock_t object representing the entry's lock in the repository, if any.</dd> 
<dt>$wcstat-&gt;<b>url()</b></dt> 
<dd>The url (actual or expected) of the item.</dd> 
<dt>$wcstat-&gt;<b>ood_last_cmt_rev()</b></dt> 
<dd>An integer representing the youngest committed revision or $SVN::Core::INVALID_REVNUM is not out of date.</dd> 
<dt>$wcstat-&gt;<b>ood_last_cmt_date()</b></dt> 
<dd>The date of the most recent commit as microseconds since 00:00:00 January 1, 1970 UTC or 0 if not out of date.</dd> 
<dt>$wcstat-&gt;<b>ood_kind()</b></dt> 
<dd>An integer representing the kind of the youngest commit. Can be any of the $SVN::Node::* constants. Will be $SVN::Node::none if not out of date.</dd> 
<dt>$wcstat-&gt;<b>tree_conflict()</b></dt> 
<dd>A svn_wc_conflict_description_t object if the entry is the victim of a tree conflict or undef.</dd> 
<dt>$wcstat-&gt;<b>file_external()</b></dt> 
<dd>A boolean telling if the item is a file that was added to the working copy as an svn:externals. If file_external is TRUE, then switched is always FALSE.</dd> 
<dt>$wcstat-&gt;<b>pristine_text_status()</b></dt> 
<dd>An integer representing the status of the item's text as compared to the pristine base of the file. Can be one of the $SVN::Wc::Status::* constants.</dd> 
<dt>$wcstat-&gt;<b>pristine_prop_status()</b></dt> 
<dd>An integer representing the status of the item's properties as compared to the pristine base of the node. Can be one of the $SVN::Wc::Status::* constants.</dd>
</dl> <h3>svn_wc_status_t</h3>
<p>Same as svn_wc_status2_t, but without the repos_lock, url, ood_last_cmt_rev, ood_last_cmt_date, ood_kind, ood_last_cmt_author, tree_conflict, file_external, pristine_text_status, pristine_prop_status fields.</p> <h3>svn_wc_entry_t</h3>
<dl> 
<dt>$wcent-&gt;<b>name()</b></dt> 
<dd>Entry's name.</dd> 
<dt>$wcent-&gt;<b>revision()</b></dt> 
<dd>Base revision.</dd> 
<dt>$wcent-&gt;<b>url()</b></dt> 
<dd>URL in repository.</dd> 
<dt>$wcent-&gt;<b>repos()</b></dt> 
<dd>Canonical repository URL.</dd> 
<dt>$wcent-&gt;<b>uuid()</b></dt> 
<dd>Repository uuid.</dd> 
<dt>$wcent-&gt;<b>kind()</b></dt> 
<dd>The kind of node. One of the following constants: $SVN::Node::none, $SVN::Node::file, $SVN::Node::dir, $SVN::Node::unknown.</dd> 
<dt>$wcent-&gt;<b>schedule()</b></dt> 
<dd>Scheduling. One of the SVN::Wc::Schedule::* constants.</dd> 
<dt>$wcent-&gt;<b>copied()</b></dt> 
<dd>In a copied state.</dd> 
<dt>$wcent-&gt;<b>deleted()</b></dt> 
<dd>Deleted, but parent rev lags behind.</dd> 
<dt>$wcent-&gt;<b>absent()</b></dt> 
<dd>Absent -- we know an entry of this name exists, but that's all (usually this happens because of authz restrictions)</dd> 
<dt>$wcent-&gt;<b>incomplete()</b></dt> 
<dd>For THIS_DIR entry, implies whole entries file is incomplete.</dd> 
<dt>$wcent-&gt;<b>copyfrom_url()</b></dt> 
<dd>Copyfrom location.</dd> 
<dt>$wcent-&gt;<b>copyfrom_rev()</b></dt> 
<dd>Copyfrom revision.</dd> 
<dt>$wcent-&gt;<b>conflict_old()</b></dt> 
<dd>Old version of conflicted file.</dd> 
<dt>$wcent-&gt;<b>conflict_new()</b></dt> 
<dd>New version of conflicted file.</dd> 
<dt>$wcent-&gt;<b>conflict_wrk()</b></dt> 
<dd>Working version of conflicted file.</dd> 
<dt>$wcent-&gt;<b>prejfile()</b></dt> 
<dd>Property reject file.</dd> 
<dt>$wcent-&gt;<b>text_time()</b></dt> 
<dd>Last up-to-date time for text contents (0 means no information available).</dd> 
<dt>$wcent-&gt;<b>prop_time()</b></dt> 
<dd>Last up-to-date time for properties (0 means no information available).</dd> 
<dt>$wcent-&gt;<b>checksum()</b></dt> 
<dd>Base-64 encoded checksum for the untranslated text base file, can be undef for backwards compatibility.</dd> 
<dt>$wcent-&gt;<b>cmt_rev()</b></dt> 
<dd>Last revision this was changed.</dd> 
<dt>$wcent-&gt;<b>cmt_date()</b></dt> 
<dd>Last date this was changed.</dd> 
<dt>$wcent-&gt;<b>cmt_author()</b></dt> 
<dd>Last commit author of this item.</dd>
</dl> <h3>svn_wc_external_item2_t</h3>
<dl> 
<dt>$ext-&gt;<b>target_dir()</b></dt> 
<dd>The name of the subdirectory into which this external should be checked out. This is relative to the parent directory that holds this external item.</dd> 
<dt>$ext-&gt;<b>url()</b></dt> 
<dd>Where to check out from. This is possibly a relative external URL, as allowed in externals definitions, but without the peg revision.</dd> 
<dt>$ext-&gt;<b>revision()</b></dt> 
<dd>What revision to check out, a svn_opt_revision_t object. The only valid <b>kind()</b>s for this are $SVN::Core::opt_revision_number, $SVN::Core::opt_revision_date, and $SVN::Core::opt_revision_head.</dd> 
<dt>$ext-&gt;<b>peg_revision()</b></dt> 
<dd>The peg revision to use when checking out, a svn_opt_revision_t object. The only valid <b>kind()</b>s for this are $SVN::Core::opt_revision_number, $SVN::Core::opt_revision_date, and $SVN::Core::opt_revision_head.</dd>
</dl> <h2>CONSTANTS</h2> <h3>SVN::Wc::Notify::Action</h3>
<dl> 
<dt>$SVN::Wc::Notify::Action::add</dt> 
<dd>Adding a path to revision control.</dd> 
<dt>$SVN::Wc::Notify::Action::copy</dt> 
<dd>Copying a versioned path.</dd> 
<dt>$SVN::Wc::Notify::Action::delete</dt> 
<dd>Deleting a versioned path.</dd> 
<dt>$SVN::Wc::Notify::Action::restore</dt> 
<dd>Restoring a missing path from the pristine text-base.</dd> 
<dt>$SVN::Wc::Notify::Action::revert</dt> 
<dd>Reverting a modified path.</dd> 
<dt>$SVN::Wc::Notify::Action::failed_revert</dt> 
<dd>A revert operation has failed.</dd> 
<dt>$SVN::Wc::Notify::Action::resolved</dt> 
<dd>Resolving a conflict.</dd> 
<dt>$SVN::Wc::Notify::Action::skip</dt> 
<dd>Skipping a path.</dd> 
<dt>$SVN::Wc::Notify::Action::update_delete</dt> 
<dd>Got a delete in an update.</dd> 
<dt>$SVN::Wc::Notify::Action::update_add</dt> 
<dd>Got an add in an update.</dd> 
<dt>$SVN::Wc::Notify::Action::update_update</dt> 
<dd>Got any other action in an update.</dd> 
<dt>$SVN::Wc::Notify::Action::update_completed</dt> 
<dd>The last notification in an update (including updates of externals).</dd> 
<dt>$SVN::Wc::Notify::Action::update_external</dt> 
<dd>Updating an external module.</dd> 
<dt>$SVN::Wc::Notify::Action::status_completed</dt> 
<dd>The last notification in a status (including status on externals).</dd> 
<dt>$SVN::Wc::Notify::Action::status_external</dt> 
<dd>Running status on an external module.</dd> 
<dt>$SVN::Wc::Notify::Action::commit_modified</dt> 
<dd>Committing a modification.</dd> 
<dt>$SVN::Wc::Notify::Action::commit_added</dt> 
<dd>Committing an addition.</dd> 
<dt>$SVN::Wc::Notify::Action::commit_deleted</dt> 
<dd>Committing a deletion.</dd> 
<dt>$SVN::Wc::Notify::Action::commit_replaced</dt> 
<dd>Committing a replacement.</dd> 
<dt>$SVN::Wc::Notify::Action::commit_postfix_txdelta</dt> 
<dd>Transmitting post-fix text-delta data for a file.</dd> 
<dt>$SVN::Wc::Notify::Action::blame_revision</dt> 
<dd>Processed a single revision's blame.</dd>
</dl> <h3>SVN::Wc::Notify::State</h3>
<dl> 
<dt>$SVN::Wc::Notify::State::unknown</dt> 
<dd>Notifier doesn't know or isn't saying.</dd> 
<dt>$SVN::Wc::Notify::State::unchanged</dt> 
<dd>The state did not change.</dd> 
<dt>$SVN::Wc::Notify::State::missing</dt> 
<dd>The item wasn't present.</dd> 
<dt>$SVN::Wc::Notify::State::obstructed</dt> 
<dd>An unversioned item obstructed work.</dd> 
<dt>$SVN::Wc::Notify::State::changed</dt> 
<dd>Pristine state was modified.</dd> 
<dt>$SVN::Wc::Notify::State::merged</dt> 
<dd>Modified state had mods merged in.</dd> 
<dt>$SVN::Wc::Notify::State::conflicted</dt> 
<dd>Modified state got conflicting mods.</dd>
</dl> <h3>SVN::Wc::Schedule</h3>
<dl> 
<dt>$SVN::Wc::Schedule::normal</dt> 
<dd>Nothing special here.</dd> 
<dt>$SVN::Wc::Schedule::add</dt> 
<dd>Slated for addition.</dd> 
<dt>$SVN::Wc::Schedule::delete</dt> 
<dd>Slated for deletion.</dd> 
<dt>$SVN::Wc::Schedule::replace</dt> 
<dd>Slated for replacement (delete + add)</dd>
</dl> <h3>SVN::Wc::Status</h3>
<dl> 
<dt>$SVN::Wc::Status::none</dt> 
<dd>Does not exist.</dd> 
<dt>$SVN::Wc::Status::unversioned</dt> 
<dd>Is not a versioned node in this working copy.</dd> 
<dt>$SVN::Wc::Status::normal</dt> 
<dd>Exists, but uninteresting.</dd> 
<dt>$SVN::Wc::Status::added</dt> 
<dd>Is scheduled for addition.</dd> 
<dt>$SVN::Wc::Status::missing</dt> 
<dd>Under version control but missing.</dd> 
<dt>$SVN::Wc::Status::deleted</dt> 
<dd>Scheduled for deletion.</dd> 
<dt>$SVN::Wc::Status::replaced</dt> 
<dd>Was deleted and then re-added.</dd> 
<dt>$SVN::Wc::Status::modified</dt> 
<dd>Text or props have been modified.</dd> 
<dt>$SVN::Wc::Status::merged</dt> 
<dd>Local mods received repos mods.</dd> 
<dt>$SVN::Wc::Status::conflicted</dt> 
<dd>Local mods received conflicting mods.</dd> 
<dt>$SVN::Wc::Status::ignored</dt> 
<dd>A node marked as ignored.</dd> 
<dt>$SVN::Wc::Status::obstructed</dt> 
<dd>An unversioned resource is in the way of the versioned resource.</dd> 
<dt>$SVN::Wc::Status::external</dt> 
<dd>An unversioned path populated by an svn:externals property.</dd> 
<dt>$SVN::Wc::Status::incomplete</dt> 
<dd>A directory doesn't contain a complete entries list.</dd>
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
