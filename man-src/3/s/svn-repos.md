---
title: "SVN::Repos(3)"
name: "svn-repos"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-repos/"
description: "SVN::Repos – Subversion repository functions"
---

<p>SVN::Repos – Subversion repository functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use SVN::Core;
    use SVN::Repos;
    use SVN::Fs;
    my $repos = SVN::Repos::open('/path/to/repos');
    print $repos-&gt;fs()-&gt;youngest_rev;</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Repos wraps the object-oriented &quot;svn_repos_t&quot; functions, providing access to a Subversion repository on the local filesystem.</p> <h3>CONSTRUCTORS</h3>
<dl> 
<dt>SVN::Repos::open($path)</dt> 
<dd>This function opens an existing repository, and returns an &quot;SVN::Repos&quot; object.</dd> 
<dt>create($path, undef, undef, $config, $fs_config)</dt> 
<dd>This function creates a new repository, and returns an &quot;SVN::Repos&quot; object.</dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>$repos-&gt;dump_fs($dump_fh, $feedback_fh, $start_rev, $end_rev, $incremental, $cancel_callback)</dt> 
 
<dt>$repos-&gt;dump_fs2($dump_fh, $feedback_fh, $start_rev, $end_rev, $incremental, $deltify, $cancel_callback)</dt> 
<dd>Create a dump file of the repository from revision $start_rev to $end_rev , store it into the filehandle $dump_fh, and write feedback on the progress of the operation to filehandle $feedback_fh. <p>If $incremental is TRUE, the first revision dumped will be a diff against the previous revision (usually it looks like a full dump of the tree).</p> <p>If $use_deltas is TRUE, output only node properties which have changed relative to the previous contents, and output text contents as svndiff data against the previous contents. Regardless of how this flag is set, the first revision of a non-incremental dump will be done with full plain text. A dump with @a use_deltas set cannot be loaded by Subversion 1.0.x.</p> <p>If $cancel_callback is not &quot;undef&quot;, it must be a code reference that is called periodically to determine whether the client wishes to cancel the dump. See &quot;CANCELLATION CALLBACK&quot; in SVN::Client for details.</p> <p>Example:</p>  <pre>    use SVN::Core;
    use SVN::Repos;
    my $repos = SVN::Repos::open('/repo/sandbox');
    open my $fh, &quot;&gt;/tmp/tmp.dump&quot; or die &quot;Cannot open file: $!\n&quot;;
    my $start_rev   = 10;
    my $end_rev     = 20;
    my $incremental = 1;
    my $deltify     = 1;
    $repos-&gt;dump_fs2($fh, \*STDOUT,          # Dump file =&gt; $fh, Feedback =&gt; STDOUT
                     $start_rev, $end_rev,   # Revision Range
                     $incremental, $deltify, # Options
                     undef);                 # Cancel Callback
    close $fh;
    </pre> </dd> 
<dt>$repos-&gt;load_fs($dumpfile_fh, $feedback_fh, $uuid_action, $parent_dir, $cancel_callback);</dt> 
 
<dt>$repos-&gt;load_fs2($dumpfile_fh, $feedback_fh, $uuid_action, $parent_dir, $use_pre_commit_hook, $use_post_commit_hook, $cancel_callback);</dt> 
<dd>Loads a dumpfile specified by the $dumpfile_fh filehandle into the repository. If the dumpstream contains copy history that is unavailable in the repository, an error will be thrown. <p>The repository's UUID will be updated iff the dumpstream contains a UUID and $uuid_action is not equal to $SVN::Repos::load_uuid_ignore and either the repository contains no revisions or $uuid_action is equal to $SVN::Repos::load_uuid_force.</p> <p>If the dumpstream contains no UUID, then $uuid_action is ignored and the repository UUID is not touched.</p> <p>If $parent_dir is not null, then the parser will reparent all the loaded nodes, from root to @a parent_dir. The directory $parent_dir must be an existing directory in the repository.</p> <p>If $use_pre_commit_hook is set, call the repository's pre-commit hook before committing each loaded revision.</p> <p>If $use_post_commit_hook is set, call the repository's post-commit hook after committing each loaded revision.</p> <p>If $cancel_callback is not &quot;undef&quot;, it must be a code reference that is called periodically to determine whether the client wishes to cancel the load. See &quot;CANCELLATION CALLBACK&quot; in SVN::Client for details.</p> <p>You must at least provide &quot;undef&quot; for these parameters for the method call to work.</p> <p>Example: <br/> use SVN::Core; <br/> use SVN::Repos;</p>  <pre>    my $repos = SVN::Repos::open('/repo/test_repo');
    open my $fh, &quot;/repo/sandbox.dump&quot; or die &quot;Cannot open file: $!\n&quot;;
    my $parent_dir = '/';
    my $use_pre_commit_hook  = 0;
    my $use_post_commit_hook = 0;
    $repos-&gt;load_fs2($fh, \*STDOUT,
                     $SVN::Repos::load_uuid_ignore, # Ignore uuid
                     $parent_dir,
                     $use_pre_commit_hook,  # Use pre-commit hook?
                     $use_post_commit_hook, # Use post-commit hook?
                     undef, undef);
    close $fh;
    </pre> </dd> 
<dt>$repos-&gt;<b>fs()</b></dt> 
<dd>Returns the &quot;SVN::Fs&quot; object for this repository.</dd> 
<dt>$repos-&gt;get_logs([$path, ...], $start, $end, $discover_changed_paths, $strict_node_history, $receiver)</dt> 
<dd>Iterates over all the revisions that affect the list of paths passed as the first parameter, starting at $start, and ending at $end. <p>$receiver is called for each change. The arguments to $receiver are:</p> </dd>
</dl> <dl> 
<dt>$self</dt> 
<dd>The &quot;SVN::Repos&quot; object.</dd> 
<dt>$paths</dt> 
<dd>&quot;undef&quot; if $discover_changed_paths is false. Otherwise, contains a hash of paths that have changed in this revision.</dd> 
<dt>$rev</dt> 
<dd>The revision this change occurred in.</dd> 
<dt>$date</dt> 
<dd>The date and time the revision occurred.</dd> 
<dt>$msg</dt> 
<dd>The log message associated with this revision.</dd> 
<dt>$pool</dt> 
<dd>An &quot;SVN::Pool&quot; object which may be used in the function.</dd>
</dl> <p>If $strict_node_history is true then copies will not be traversed.</p> <h3>ADDITIONAL METHODS</h3>
<p>The following methods work, but are not currently documented in this file. Please consult the svn_repos.h section in the Subversion API for more details.</p>
<dl> 
<dt>$repos-&gt;get_commit_editor(...)</dt> 
 
<dt>$repos-&gt;get_commit_editor2(...)</dt> 
 
<dt>$repos-&gt;path(...)</dt> 
 
<dt>$repos-&gt;db_env(...)</dt> 
 
<dt>$repos-&gt;lock_dir(...)</dt> 
 
<dt>$repos-&gt;db_lockfile(...)</dt> 
 
<dt>$repos-&gt;hook_dir(...)</dt> 
 
<dt>$repos-&gt;start_commit_hook(...)</dt> 
 
<dt>$repos-&gt;pre_commit_hook(...)</dt> 
 
<dt>$repos-&gt;post_commit_hook(...)</dt> 
 
<dt>$repos-&gt;pre_revprop_change(...)</dt> 
 
<dt>$repos-&gt;post_revprop_change(...)</dt> 
 
<dt>$repos-&gt;dated_revision(...)</dt> 
 
<dt>$repos-&gt;fs_commit_txn(...)</dt> 
 
<dt>$repos-&gt;fs_being_txn_for_commit(...)</dt> 
 
<dt>$repos-&gt;fs_being_txn_for_update(...)</dt> 
 
<dt>$repos-&gt;fs_change_rev_prop(...)</dt> 
 
<dt>$repos-&gt;node_editor(...)</dt> 
 
<dt>$repos-&gt;dump_fs(...)</dt> 
 
<dt>$repos-&gt;load_fs(...)</dt> 
 
<dt>$repos-&gt;get_fs_build_parser(...)</dt> 

</dl> <h2>AUTHORS</h2>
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
