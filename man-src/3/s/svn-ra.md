---
title: "SVN::Ra(3)"
name: "svn-ra"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-ra/"
description: "SVN::Ra – Subversion remote access functions"
---

<p>SVN::Ra – Subversion remote access functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use SVN::Core;
    use SVN::Ra;
    my $ra = SVN::Ra-&gt;new('file:///tmp/svntest');
    print $ra-&gt;get_latest_revnum;</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Ra wraps the object-oriented &quot;svn_ra_plugin_t&quot; functions, providing access to a Subversion repository though a URL, using whichever repository access module is appropriate.</p> <h2>SVN::Ra</h2> <h3>SVN::Ra-&gt;new(...)</h3>
<p>The constructor creates an RA object and calls &quot;open&quot; for it. Its parameters are either a hash of options or a single value containing the URL of the repository. Valid options are:</p>
<dl> 
<dt>url</dt> 
<dd>The URL of the repository.</dd> 
<dt>auth</dt> 
<dd>An &quot;auth_baton&quot; could be given to the SVN::RA object. Defaults to an &quot;auth_provider&quot; with a &quot;username_provider&quot;. See SVN::Client for how to create &quot;auth_baton&quot;.</dd> 
<dt>pool</dt> 
<dd>The pool for the RA session to use. Member functions will also be called with this pool. Defaults to a newly created root pool.</dd> 
<dt>config</dt> 
<dd>The config hash that could be obtained by calling SVN::Core::config_get_config(undef).</dd> 
<dt>callback</dt> 
<dd>The &quot;ra_callback&quot; namespace to use. Defaults to SVN::Ra::Callbacks.</dd>
</dl>
<p>The following examples will both do the same thing, with all the optional arguments taking their defaults:</p>

<pre>    my $ra = SVN::Ra-&gt;new('file:///tmp/repos');
    my $ra = SVN::Ra-&gt;new(url =&gt; 'file:///tmp/repos');
</pre> <h3>METHODS</h3>
<p>Please consult the svn_ra.h section in the Subversion API. Member functions of &quot;svn_ra_plugin_t&quot; can be called as methods of SVN::Ra objects, with the &quot;session_baton&quot; and &quot;pool&quot; arguments omitted.</p>
<dl> 
<dt>$ra-&gt;change_rev_prop($revnum, $name, $value)</dt> 
<dd>Sets the revision (unversioned) property $name to $value on revision $revnum, or removes the property if $value is undef.  <pre>    $ra-&gt;change_rev_prop(123, 'svn:log', 'New log message.');
    </pre> <p>Of course this will only work if there is a &quot;pre-revprop-change&quot; hook available.</p> </dd> 
<dt>$ra-&gt;check_path($path, $revnum)</dt> 
<dd>Kind of node at $path in revision $revnum. A number which matches one of these constants: $SVN::Node::none, $SVN::Node::file, $SVN::Node::dir, $SVN::Node::unknown.</dd> 
<dt>$ra-&gt;do_diff($revision, $target, $recurse, $ignore_ancestry, $versus_url, $editor)</dt> 
 
<dt>$ra-&gt;do_diff2($revision, $target, $recurse, $ignore_ancestry, $text_deltas, $versus_url, $editor)</dt> 
<dd>Both of these return a SVN::Ra::Reporter with which you can describe a working copy. It will then call methods on $editor to indicates the differences between the repository and the working copy. <p>The &quot;do_diff2&quot; method was added in Subversion 1.4. It adds the $text_deltas option, which if false disables the generation of text deltas on the editor. With &quot;do_diff&quot; text deltas are always generated.</p>  <pre>    my $reporter = $ra-&gt;do_diff(1, '', 1, 0, $repos_url,
                                MyEditor-&gt;new);
    $reporter-&gt;set_path(...);
    $reporter-&gt;finish_report;
    </pre> </dd> 
<dt>$ra-&gt;do_status($target, $revision, $recurse, $editor)</dt> 
<dd>Returns a SVN::Ra::Reporter to which you can describe the status of a working copy. It will then call methods on $editor to describe the current status of the working copy compared to the repository.</dd> 
<dt>$ra-&gt;do_switch($revnum, $target, $recurse, $repos_url, $editor)</dt> 
<dd>Returns a SVN::Ra::Reporter with which you can describe a working copy. It will then call methods on $editor to indicate how to adjust the working copy to switch it to revision $revnum of $repos_url.</dd> 
<dt>$ra-&gt;do_update($revision_to_update_to, $target, $recurse, $editor)</dt> 
<dd>Returns a SVN::Ra::Reporter object. Call methods on the reporter to describe the current state of your working copy (or whatever you're updating). After calling the reporter's finish_report() method, Subversion will generate calls to your $editor to describe the differences between what you already have and the state of the repository in $revision_to_update_to. <p>To update to the latest revision, pass $SVN::Core::INVALID_REVNUM for the first argument.</p> <p>$target should be the path to the part of the repository you are interested in. You won't be given information about changes outside this path. If you want everything, pass an empty string.</p> <p>If $recurse is true and the target is a directory, update recursively; otherwise, update just the target and its immediate entries, but not its child directories (if any).</p> <p>All paths are relative to the URL used to open $ra.</p> <p>The caller may not perform any RA operations using $ra before finishing the report, and may not perform any RA operations using $ra from within the editing operations of $editor.</p> <p>This example shows the simplest update, where the client tells the reporter that it has nothing to start with:</p>  <pre>    my $reporter = $ra-&gt;do_update($revnum, '', 1, MyEditor-&gt;new);
    $reporter-&gt;set_path('', 0, 1, undef);
    $reporter-&gt;finish_report;
    </pre> </dd> 
<dt>$ra-&gt;get_commit_editor($logmsg, $callback, $callback_baton, $lock_tokens, $keep_locks)</dt> 
 
<dt>$ra-&gt;get_commit_editor2($logmsg, $callback, $callback_baton, $lock_tokens, $keep_locks)</dt> 
<dd>Return an opaque editor object for committing a new revision to the repository. The return values should be passed to the SVN::Delta::Editor constructor to create an editor object you can actually use. For example:  <pre>    my $editor = SVN::Delta::Editor-&gt;new(
        $ra-&gt;get_commit_editor(
            &quot;I'm going to commit some changes from within my Perl code.&quot;,
            \&amp;commit_callback, undef, {}, 0));
    </pre> <p>Now that you've got your editor you can call methods on it to describe changes in the tree you want to make, such as adding directories, changing file contents, etc. See SVN::Delta for documentation of the editor interface.</p> <p>The $callback function will be called during your call to the &quot;$ed-&gt;close_edit()&quot; method, after the commit has succeeded. It will not be called if there were no changes to commit. If you don't need it, pass undef instead of a code ref.</p> <p>&quot;get_commit_editor2&quot; is identical to &quot;get_commit_editor&quot; except for the information passed to the callback function. The new version, added in Subversion 1.4, will pass the callback a single value (TODO: I can' test this, but it's probably an object or hash ref) which contains all the information. It also includes the error message from the post-commit hook script, which is not available with &quot;get_commit_editor&quot;.</p> <p>The callback for the original version will be passed three arguments:</p> </dd>
</dl> <ul> <li>Number of the new revision.</li> <li>Date and time that the revision was committed, which will be exactly the same value as its &quot;svn:date&quot; revision property. It will be in this format: &quot;2006-04-05T12:17:48.180320Z&quot;</li> <li>The name of the author who committed the revision, which will be the same as the &quot;svn:author&quot; revision property.</li>
</ul> <p>The undef in the argument list in the example above is the baton which is meant to be passed to the commit callback, but it isn't. This isn't a problem since you can supply a closure as the callback so that it can get to whatever variables you need.</p>
<p>The $logmsg value should be a string which will be stored in the &quot;svn:log&quot; revision property. If undef is passed instead then the new revision won't have a &quot;svn:log&quot; property.</p>
<p>$lock_tokens should be a reference to a hash mapping the paths to lock tokens to use for them. I seems that with Subversion 1.2 this is required, so if you aren't using any locks simply pass &quot;{}&quot;. In Subversion 1.3.1 though it seems to be necessary to <i>not</i> pass this argument at all.</p>
<p>If $keep_locks is true then locks on the files committed won't be released by the commit.</p>
<p>The get_commit_editor() method itself returns a list of two items, the first of which (a &quot;_p_svn_delta_editor_t&quot; object) is the actual editor. The second is the editor baton. Neither is of any use without wrapping the pair of them in a SVN::Delta::Editor.</p> <dl> 
<dt>$ra-&gt;get_dated_revision($time)</dt> 
<dd>TODO - this doesn't seem to work in Subversion 1.3.</dd> 
<dt>$ra-&gt;get_dir($path, $revnum)</dt> 
 
<dt>$ra-&gt;get_dir2($path, $revnum, $dirent_fields)</dt> 
<dd>Fetch the directory entries and properties of the directory at $path in revision $revnum <p>A list of three values are returned. The first is a reference to a hash of directory entries. The keys are the names of all the files and directories in $path (not full paths, just the filenames). The values are _p_svn_dirent_t objects, with all their fields filled in. The third parameter to &quot;get_dir2&quot; allows you to select particular fields. TODO: I don't think the constants you'd use to construct the $dirent_fields value are provided in the Perl API.</p> <p>The second value is a number, which is only valid if $revnum is $SVN::Core::INVALID_REVNUM. If that is the case then the latest revision will be fetched, and the revision number (the HEAD revision) will be returned as the second value. Otherwise the revision number returned will be completely arbitrary.</p> <p>The third value returned will be a reference to a hash of all properties on the directory. This means <i>all</i> properties: not just ones controlled by the user and stored in the repository fs, but non-tweakable ones generated by the SCM system itself (e.g. 'wcprops', 'entryprops', etc).</p>  <pre>    my ($dirents, undef, $props) = $ra-&gt;get_dir('trunk/dir', 123);
    my ($dirents, $fetched_revnum, $props) = $ra-&gt;get_dir(
        'trunk/dir', $SVN::Core::INVALID_REVNUM);
    </pre> </dd> 
<dt>$ra-&gt;get_file($path, $revnum, $fh)</dt> 
<dd>Fetch the contents and properties of the file at $path in revision $revnum. $fh should be a Perl filehandle, to which the contents of the file will be written, or undef if you don't need the file contents. <p>Note that $path cannot end in a slash unless it is just '/'.</p> <p>A list of two values are returned. The first is a number, which is only valid if $revnum is $SVN::Core::INVALID_REVNUM. If that is the case then the latest revision will be fetched, and the revision number (the HEAD revision) will be returned as the first value. Otherwise the number returned will be completely arbitrary.</p> <p>The second value returned will be a reference to a hash of all properties on the file. This means <i>all</i> properties: not just ones controlled by the user and stored in the repository fs, but non-tweakable ones generated by the SCM system itself (e.g. 'wcprops', 'entryprops', etc).</p>  <pre>    my (undef, $props) = $ra-&gt;get_file(
        'trunk/foo', 123, undef);
    open my $fh, '&gt;', 'tmp_out'
        or die &quot;error opening file: $!&quot;;
    my (undef, $props) = $ra-&gt;get_file(
        'trunk/foo', 123, $fh);
    my ($fetched_revnum, $props) = $ra-&gt;get_file(
        'trunk/foo', $SVN::Core::INVALID_REVNUM, $fh);
    </pre> </dd> 
<dt>$ra-&gt;get_file_revs($path, $start, $end, \&amp;callback)</dt> 
<dd>TODO - doesn't seem to work in Subversion 1.3</dd> 
<dt>$ra-&gt;get_latest_revnum</dt> 
<dd>Return the number of the latest revision in the repository (HEAD).</dd> 
<dt>$ra-&gt;get_locations($path, $peg_revnum, \@location_revisions)</dt> 
<dd>TODO - doesn't seem to work in Subversion 1.3</dd> 
<dt>$ra-&gt;get_lock($path)</dt> 
<dd>Returns a _p_svn_lock_t object containing information about the lock at $path, or undef if that path isn't currently locked.</dd> 
<dt>$ra-&gt;get_locks($path)</dt> 
<dd>TODO - doesn't seem to work in Subversion 1.3</dd> 
<dt>$ra-&gt;get_log(\@paths, $start, $end, $limit, $discover_changed_paths, $strict_node_history, \&amp;callback)</dt> 
<dd>For $limit revisions from $start to $end, invoke the receiver callback() with information about the changes made in the revision (log message, time, etc.). <p>The caller may not invoke any RA operations using $ra from within the callback function. They may work in some situations, but it's not guaranteed.</p> <p>The first argument can be either a single string or a reference to an array of strings. Each of these indicates a path in the repository which you are interested in. Revisions which don't change any of these paths (or files below them) will be ignored. Simply pass '' if you don't want to limit by path.</p> <p>$start and $end should be revision numbers. If $start has a lower value than $end then the revisions will be produced in ascending order (r1, r2, ...), otherwise in descending order. If $start is $SVN::Core::INVALID_REVNUM then it defaults to the latest revision.</p> <p>TODO - the previous sentence should also be true of $end, but doing that gets an error message in Subversion 1.3.</p> <p>$limit is a number indicating the maximum number of times that the receiver callback() should be called. If it is 0, there will be no limit.</p> <p>If $discover_changed_paths is true, then information about which changes were made to which paths is passed to callback().</p> <p>If $strict_node_history is true, copy history will not be traversed (if any exists) when harvesting the revision logs for each path.</p> <p>The callback function will be given the following arguments:</p> </dd>
</dl> <ul> <li>A reference to a hash of paths changed by the revision. Only passed if $discover_changed_paths is true, otherwise undef is passed in its place. <p>The hash's keys are the full paths to the files and directories changed. The values are _p_svn_log_changed_path_t objects.</p> </li> <li>Revision number.</li> <li>Name of user who made the change, or undef if not known.</li> <li>Date and time the revision was committed.</li> <li>Log message as a single string, or undef.</li> <li>A pool object.</li>
</ul> <p>This example prints some of the information received in a simple format, showing which paths were changed in each revision, for all revisions starting from the first:</p>

<pre>    $ra-&gt;get_log('', 1, $ra-&gt;get_latest_revnum, 0, 1, 0,
                 \&amp;log_callback);
    sub log_callback
    {
        my ($paths, $revnum, $user, $datetime, $logmsg) = @_;
        print &quot;$datetime - $user - r$revnum\n&quot;;
        while (my ($path, $changes) = each %$paths) {
            print $changes-&gt;action, &quot; $path\n&quot;;
            if ($changes-&gt;copyfrom_path) {
                print &quot; from &quot;, $changes-&gt;copyfrom_path,
                      &quot; r&quot;, $changes-&gt;copyfrom_rev, &quot;\n&quot;
            }
        }
        print &quot;\n&quot;;
    }
</pre> <dl> 
<dt>$ra-&gt;get_repos_root</dt> 
<dd>Returns the repository's root URL. The value will not include a trailing '/'. The returned URL is guaranteed to be a prefix of the session's URL.</dd> 
<dt>$ra-&gt;get_uuid</dt> 
<dd>Returns the repository's UUID as a string.</dd> 
<dt>$ra-&gt;lock(\%path_revs, $comment, $steal_lock, \&amp;callback)</dt> 
<dd>TODO - doesn't seem to work in Subversion 1.3.2</dd> 
<dt>$ra-&gt;reparent($url)</dt> 
<dd>Change the root URL of the session in $ra to point to a different path. $url must be in the same repository as the one $ra is already accessing. <p>New in Subversion 1.4.</p> </dd> 
<dt>$ra-&gt;replay($revnum, $low_water_mark, $send_deltas, $editor)</dt> 
<dd>Call methods on $editor to describe the changes made in the revisions after $low_water_mark, up to revision $revnum. This is like using do_update(), except that it doesn't return a reporter object, and so you don't have to describe a working copy to it. It assumes that you've already got everything up to $low_water_mark. <p>If $send_deltas is true then file contents and property values will be supplied, otherwise just filename changes.</p> <p>New in Subversion 1.4.</p> </dd> 
<dt>$ra-&gt;rev_prop($revnum, $name)</dt> 
<dd>Return the value of the unversioned property $name from revision $revnum. Returns undef if there is no such property.  <pre>    print $ra-&gt;rev_prop(123, 'svn:date');
    </pre> </dd> 
<dt>$ra-&gt;rev_proplist($revnum)</dt> 
<dd>Returns a reference to a hash containing all the unversioned properties of revision $revnum.  <pre>    my $props = $ra-&gt;rev_proplist(123);
    print $props-&gt;{'svn:log'};
    </pre> </dd> 
<dt>$ra-&gt;stat($path, $revnum)</dt> 
<dd>Returns a _p_svn_dirent_t object containing information about the file at $path in revision $revnum.</dd> 
<dt>$ra-&gt;unlock(\%path_tokens, $break_lock, \&amp;callback)</dt> 
<dd>TODO - doesn't seem to work in Subversion 1.3.2</dd>
</dl> <h2>SVN::Ra::Reporter</h2>
<p>The SVN::Ra methods &quot;do_diff&quot;, &quot;do_status&quot;, &quot;do_switch&quot;, and &quot;do_update&quot; all return a SVN::Ra::Reporter object, which can be used to describe the working copy (or other available data) which the client has. Subversion uses this to figure out what new information should be provided through a tree delta editor.</p>
<p>Objects of this class are actually simple wrappers around underlying &quot;svn_ra_reporter2_t&quot; objects and their associated baton.</p> <h3>METHODS</h3>
<dl> 
<dt>$reporter-&gt;set_path($path, $revision, $start_empty, $lock_token, $pool)</dt> 
<dd>Describe a working copy $path as being at a particular $revision. <p>If $start_empty is true and $path is a directory, the implementor should assume the directory has no entries or properties.</p> <p>This will <i>override</i> any previous set_path() calls made on parent paths. $path is relative to the URL specified in &quot;SVN::Ra-&gt;open()&quot; or &quot;SVN::Ra-&gt;new()&quot;.</p> <p>If $lock_token is not undef, it is the lock token for $path in the WC.</p> <p>All temporary allocations are done in $pool.</p> </dd> 
<dt>$reporter-&gt;delete_path($path, $pool)</dt> 
<dd>Describe a working copy $path as missing. <p>All temporary allocations are done in $pool.</p> </dd> 
<dt>$reporter-&gt;link_path($path, $url, $revision, $start_empty, $lock_token, $pool)</dt> 
<dd>Like set_path(), but differs in that $path in the working copy (relative to the root of the report driver) isn't a reflection of $path in the repository (relative to the URL specified when opening the RA layer), but is instead a reflection of a different repository $url at $revision. <p>If $start_empty is true and $path is a directory, the implementor should assume the directory has no entries or props.</p> <p>If $lock_token is not undef, it is the lock token for $path in the WC.</p> <p>All temporary allocations are done in $pool.</p> </dd> 
<dt>$reporter-&gt;finish_report($pool)</dt> 
<dd>Call this when the state report is finished; any directories or files not explicitly 'set' are assumed to be at the baseline revision originally passed into do_update(). No other reporting functions, including abort_report(), should be called after calling this function.</dd> 
<dt>$reporter-&gt;abort_report($pool)</dt> 
<dd>If an error occurs during a report, this method should cause the filesystem transaction to be aborted and cleaned up. No other reporting methods should be called after calling this method.</dd>
</dl> <h2>SVN::Ra::Callbacks</h2>
<p>This is the wrapper class for &quot;svn_ra_callback_t&quot;. To supply custom callbacks to SVN::Ra, subclass this class and override the member functions.</p> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt;</p> <h2>COPYRIGHT</h2>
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
