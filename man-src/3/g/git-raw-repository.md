---
title: "Git::Raw::Repository(3)"
name: "git-raw-repository"
section: "3"
letter: "g"
url: "/docs/linux/man/3-git-raw-repository/"
description: "Git::Raw::Repository – Git repository class"
---

<p>Git::Raw::Repository – Git repository class</p> <h2>VERSION</h2>
<p>version 0.90</p> <h2>SYNOPSIS</h2>
<pre><code>    use Git::Raw;
    # clone a Git repository
    my $url  = 'git://github.com/jacquesg/p5-Git-Raw.git';
    my $callbacks = {
      'transfer_progress' =&gt; sub {
        my ($total_objects, $received_objects, $local_objects, $total_deltas,
          $indexed_deltas, $received_bytes) = @_;
        print "Objects: $received_objects/$total_objects", "\n";
        print "Received: ", int($received_bytes/1024), "KB", "\n";
      }
    };
    my $repo = Git::Raw::Repository -&gt; clone($url, 'p5-Git-Raw', {}, {
      'callbacks' =&gt; $callbacks
    });
    # print all the tags of the repository
    foreach my $tag ($repo -&gt; tags) {
      say $tag -&gt; name;
    }
    # merge a reference
    my $ref = Git::Raw::Reference -&gt; lookup('HEAD', $repo);
    $repo -&gt; merge ($ref);
    my @conflicts = $repo -&gt; index -&gt; conflicts;
    print "Got ", scalar (@conflicts), " conflicts!\n";</code></pre><h2>DESCRIPTION</h2>
<p>A Git::Raw::Repository represents a Git repository.</p>
<p><b>WARNING</b>: The API of this module is unstable and may change without warning (any change will be appropriately documented in the changelog).</p> <h2>METHODS</h2> <h3>init( $path, $is_bare )</h3>
<p>Initialize a new repository at $path.</p> <h3>clone( $url, $path, \%opts, [\%fetch_opts, \%checkout_opts])</h3>
<p>Clone the repository at $url to $path. Valid fields for the %opts hash are:</p>
<ul> <li>&quot;bare&quot; <p>If true (default is false) create a bare repository.</p> </li> <li>&quot;checkout_branch&quot; <p>The name of the branch to checkout (default is to use the remote's HEAD).</p> </li> <li>&quot;disable_checkout&quot; <p>If true (default is false) files will not be checked out after the clone completes.</p> </li> <li>&quot;callbacks&quot;</li>
</ul> <dl> 
<dt>•</dt> 
<dd>&quot;remote_create&quot; <p>Remote customization callback. If a non-default remote is required, i.e. a remote with a remote name other than 'origin', this callback should be used. The callback receives a Git::Raw::Repository object, a string containing the default name for the remote, typically 'origin', and a string containing the URL of the remote. This callback should return a Git::Raw::Remote object. The returned object and the repository object passed to this callback are ephemeral. <b>Note:</b> Do not take any references to it, as it may be freed internally.</p> </dd>
</dl> 
<p>See &quot;Git::Raw::Remote-&gt;fetch()&quot; for valid %fetch_opts values and &quot;Git::Raw::Repository-&gt;checkout()&quot; for valid %checkout_opts values.</p> <h3>open( $path )</h3>
<p>Open the repository at $path.</p> <h3>discover( $path )</h3>
<p>Discover the path to the repository directory given a subdirectory.</p> <h3>new( )</h3>
<p>Create a new repository with neither backends nor config object.</p> <h3>config( )</h3>
<p>Retrieve the default Git::Raw::Config of the repository.</p> <h3>commondir( )</h3>
<p>Get the path of the shared common directory for this repository.</p> <h3>is_worktree( )</h3>
<p>Check if the repository is a linked work tree.</p> <h3>index( [$new_index] )</h3>
<p>Retrieve the index of the repository. If $new_index is passed, it will be used as the index of the repository. If $new_index is &quot;undef&quot; the index associated with the repository will be disassociated. Returns a Git::Raw::Index object or &quot;undef&quot; if index has been disassociated as part of the call.</p> <h3>odb( [$new_odb] )</h3>
<p>Retrieve the object database of the repository. If $odb is passed, it will be used as the object database. Returns a Git::Raw::Odb object.</p> <h3>head( [$new_head] )</h3>
<p>Retrieve the Git::Raw::Reference pointed by the HEAD of the repository. If the Git::Raw::Reference $new_head is passed, the HEAD of the repository will be changed to point to it.</p> <h3>head_for_worktree( $worktree )</h3>
<p>Retrieve the Git::Raw::Reference pointed by the HEAD of $worktree.</p> <h3>detach_head( $commitish )</h3>
<p>Make the repository HEAD point directly to a commit. $commitish should be peelable to a Git::Raw::Commit object, that is, it should be a Git::Raw::Commit or Git::Raw::Reference object, or alternatively a commit id or commit id prefix.</p> <h3>lookup( $id )</h3>
<p>Retrieve the object corresponding to $id.</p> <h3>checkout( $object, \%opts )</h3>
<p>Updates the files in the index and working tree to match the content of $object. Valid fields for the %opts hash are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;checkout_strategy&quot; <p>Hash representing the desired checkout strategy. Valid fields are:</p> </dd>
</dl> <ul> <li>&quot;none&quot; <p>Dry-run checkout strategy. It doesn't make any changes, but checks for conflicts.</p> </li> <li>&quot;force&quot; <p>Take any action to make the working directory match the target (pretty much the opposite of &quot;none&quot;).</p> </li> <li>&quot;safe_create&quot; <p>Recreate missing files.</p> </li> <li>&quot;safe&quot; <p>Make only modifications that will not lose changes (to be used in order to simulate &quot;git checkout&quot;).</p> </li> <li>&quot;allow_conflicts&quot; <p>Apply safe updates even if there are conflicts.</p> </li> <li>&quot;remove_untracked&quot; <p>Remove untracked files from the working directory.</p> </li> <li>&quot;remove_ignored&quot; <p>Remove ignored files from the working directory.</p> </li> <li>&quot;update_only&quot; <p>Only update files that already exist (files won't be created or deleted).</p> </li> <li>&quot;dont_update_index&quot; <p>Do not write the updated files' info to the index.</p> </li> <li>&quot;dont_remove_existing&quot; <p>Don not overwrite existing files or folders.</p> </li> <li>&quot;dont_write_index&quot; <p>Prevent writing of the index upon completion.</p> </li> <li>&quot;no_refresh&quot; <p>Do not reload the index and git attrs from disk before operations.</p> </li> <li>&quot;skip_unmerged&quot; <p>Skip files with unmerged index entries, instead of treating them as conflicts.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;notify&quot; <p>Notification flags for the notify callback. A list of the following options:</p> </dd>
</dl> <ul> <li>&quot;conflict&quot; <p>Notifies about conflicting paths.</p> </li> <li>&quot;dirty&quot; <p>Notifies about files that don't need an update but no longer match the baseline. Core git displays these files when checkout runs, but won't stop the checkout.</p> </li> <li>&quot;updated&quot; <p>Notification on any file changed.</p> </li> <li>&quot;untracked&quot; <p>Notification about untracked files.</p> </li> <li>&quot;ignored&quot; <p>Notifies about ignored files.</p> </li> <li>&quot;all&quot; <p>All of the above.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;callbacks&quot; <p>Hash containing progress and notification callbacks. Valid fields are:</p> </dd>
</dl> <ul> <li>&quot;notify&quot; <p>This callback is called for each file matching one of the &quot;notify&quot; options selected. It runs before modifying any files on disk. This callback should return a non-zero value should the checkout be cancelled. The callback receives a string containing the path of the file $path and an array reference containing the reason $why.</p> </li> <li>&quot;progress&quot; <p>The callback to be invoked as a file is checked out. The callback receives a string containing the path of the file $path, an integer $completed_steps and an integer $total_steps.</p> </li>
</ul> 
<ul> <li>&quot;paths&quot; <p>An optional array representing the list of files that should be checked out. If &quot;paths&quot; is not specified, all files will be checked out (default).</p> </li> <li>&quot;our_label&quot; <p>The name of the &quot;our&quot; side of conflicts.</p> </li> <li>&quot;their_label&quot; <p>The name of the &quot;their&quot; side of conflicts.</p> </li> <li>&quot;ancestor_label&quot; <p>The name of the common ancestor side of conflicts.</p> </li> <li>&quot;target_directory&quot; <p>Alternative checkout path to the working directory.</p> </li>
</ul>
<p>Example:</p>

<pre>    $repo -&gt; checkout($repo -&gt; head -&gt; target, {
      'checkout_strategy' =&gt; { 'safe'  =&gt; 1 },
      'notify'    =&gt; [ 'all' ],
      'callbacks' =&gt; {
         'notify' =&gt; sub {
           my ($path, $why) = @_;
           print &quot;File: $path: &quot;, join(' ', @$why), &quot;\n&quot;;
         },
         'progress' =&gt; sub {
            my ($path, $completed_steps, $total_steps) = @_;
            print &quot;File: $path&quot;, &quot;\n&quot; if defined ($path);
            print &quot;Progress: $completed_steps/$total_steps&quot;, &quot;\n&quot;;
         }
      },
      'paths' =&gt; [ 'myscript.pl' ]
    });
</pre> <h3>reset( $target, \%opts )</h3>
<p>Reset the current HEAD to the given commit. Valid fields for the %opts hash are:</p>
<ul> <li>&quot;type&quot; <p>Set the type of the reset to be performed. Valid values are: &quot;soft&quot; (the head will be moved to the commit), &quot;mixed&quot; (trigger a soft reset and replace the index with the content of the commit tree) or &quot;hard&quot; (trigger a &quot;mixed&quot; reset and the working directory will be replaced with the content of the index).</p> </li> <li>&quot;paths&quot; <p>List of entries in the index to be updated from the target commit tree. This is particularly useful to implement &quot;git reset HEAD -- file file&quot; behaviour. Note, if this parameter is specified, a value of &quot;mixed&quot; will be used for &quot;type&quot; (setting &quot;type&quot; to &quot;soft&quot; or &quot;hard&quot; has no effect).</p> </li>
</ul> <h3>status( \%opts, [$file, $file, ...] )</h3>
<p>Retrieve the status of files in the index and/or working directory. This function returns a hash reference with an entry for each $file, or all files if no file parameters are provided. Each $file entry has a list of &quot;flags&quot;, which may include: &quot;index_new&quot;, &quot;index_modified&quot;, &quot;index_deleted&quot;, &quot;index_renamed&quot;, &quot;worktree_new&quot;, &quot;worktree_modified&quot;, &quot;worktree_deleted&quot;, &quot;worktree_renamed&quot;, &quot;worktree_unreadable&quot;, &quot;conflicted&quot; and &quot;ignored&quot;.</p>
<p>If $file has been renamed in either the index or worktree or both, $file will also have a corresponding entry &quot;index&quot; and/or &quot;worktree&quot;, containing the previous filename &quot;old_file&quot;.</p>
<p>Valid fields for the %opts hash are:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;flags&quot; <p>Flags for the status. Valid values include:</p> </dd>
</dl> <ul> <li>&quot;include_untracked&quot; <p>Callbacks should be made on untracked files. These will only be made if the workdir files are included in the $show option.</p> </li> <li>&quot;include_ignored&quot; <p>Callbacks should be made on ignored files. These will only be made if the ignored files get callbacks.</p> </li> <li>&quot;include_unmodified&quot; <p>Include even unmodified files.</p> </li> <li>&quot;exclude_submodules&quot; <p>Submodules should be skipped. This only applies if there are no pending typechanges to the submodule (either from or to another type).</p> </li> <li>&quot;recurse_untracked_dirs&quot; <p>All files in untracked directories should be included. Normally if an entire directory is new, then just the top-level directory is included (with a trailing slash on the entry name). This flag includes all of the individual files in the directory instead.</p> </li> <li>&quot;disable_pathspec_match&quot; <p>Each $file specified should be treated as a literal path, and not as a pathspec pattern.</p> </li> <li>&quot;recurse_ignored_dirs&quot; <p>The contents of ignored directories should be included in the status. This is like doing &quot;git ls-files -o -i --exclude-standard&quot; with core git.</p> </li> <li>&quot;renames_head_to_index&quot; <p>Rename detection should be processed between the head and the index.</p> </li> <li>&quot;renames_index_to_workdir&quot; <p>Rename detection should be run between the index and the working directory.</p> </li> <li>&quot;sort_case_sensitively&quot; <p>Override the native case sensitivity for the file system and force the output to be in case-sensitive order.</p> </li> <li>&quot;sort_case_insensitively&quot; <p>Override the native case sensitivity for the file system and force the output to be in case-insensitive order.</p> </li> <li>&quot;renames_from_rewrites&quot; <p>Rename detection should include rewritten files.</p> </li> <li>&quot;no_refresh&quot; <p>Bypass the default status behavior of doing a &quot;soft&quot; index reload (i.e. reloading the index data if the file on disk has been modified outside &quot;Git::Raw&quot;).</p> </li> <li>&quot;update_index&quot; <p>Refresh the stat cache in the index for files that are unchanged but have out-of-date stat information in the index. It will result in less work being done on subsequent calls to &quot;status&quot;. This is mutually exclusive with the &quot;no_refresh&quot; option.</p> </li> <li>&quot;include_unreadable&quot; <p>Include unreadable files.</p> </li> <li>&quot;include_unreadable_as_untracked&quot; <p>Include unreadable files as untracked files.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;show&quot; <p>One of the following values (Defaults to &quot;index_and_worktree&quot;):</p> </dd>
</dl> <ul> <li>&quot;index_and_worktree&quot;</li> <li>&quot;index&quot;</li> <li>&quot;worktree&quot;</li>
</ul> 
<p>Example:</p>

<pre>    my $opts = {
      'flags' =&gt; {
        'include_untracked'        =&gt; 1,
        'renames_head_to_index'    =&gt; 1,
        'renames_index_to_workdir' =&gt; 1,
      },
      'show' =&gt; 'index_and_worktree'
    };
    my $file_statuses = $repo -&gt; status($opts);
    while (my ($file, $status) = each %$file_statuses) {
      my $flags = $status -&gt; {'flags'};
      print &quot;File: $file: Status: &quot;, join (' ', @$flags), &quot;\n&quot;;
      if (grep { $_ eq 'index_renamed' } @$flags) {
        print &quot;Index previous filename: &quot;,
        $status -&gt; {'index'} -&gt; {'old_file'}, &quot;\n&quot;;
      }
      if (grep { $_ eq 'worktree_renamed' } @$flags) {
        print &quot;Worktree previous filename: &quot;,
        $status -&gt; {'worktree'} -&gt; {'old_file'}, &quot;\n&quot;;
      }
    }
</pre> <h3>merge_base( @objects )</h3>
<p>Find the merge base between @objects. Each element in @objects should be peelable to a Git::Raw::Commit object, that is, it should be a Git::Raw::Commit or Git::Raw::Reference object, or alternatively a commit id or commit id prefix.</p> <h3>merge_analysis( $reference )</h3>
<p>Analyzes the given $reference and determines the opportunities for merging them into the HEAD of the repository. This function returns an array reference with optional members &quot;normal&quot;, &quot;up_to_date&quot;, &quot;fast_forward&quot; and/or &quot;unborn&quot;.</p>
<ul> <li>&quot;normal&quot; <p>A &quot;normal&quot; merge. Both HEAD and the given merge input have diverged from their common ancestor. The divergent commits must be merged.</p> </li> <li>&quot;up_to_date&quot; <p>All given merge inputs are reachable from HEAD, meaning the repository is up-to-date and no merge needs to be performed.</p> </li> <li>&quot;fast_forward&quot; <p>The given merge input is a fast-forward from HEAD and no merge needs to be performed. Instead, the given merge input may be checked out.</p> </li> <li>&quot;unborn&quot; <p>The HEAD of the current repository is &quot;unborn&quot; and does not point to a valid commit. No merge can be performed, but the caller may wish to simply set HEAD to the target commit(s).</p> </li>
</ul> <h3>merge( $ref, [\%merge_opts, \%checkout_opts])</h3>
<p>Merge the given $ref into HEAD, writing the results into the working directory. Any changes are staged for commit and any conflicts are written to the index. The index should be inspected for conflicts after this method completes and any conflicts should be resolved. At this stage a commit may be created to finalise the merge.</p>
<dl> 
<dt>•</dt> 
<dd>&quot;flags&quot; <p>Merge flags. Valid values include:</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>&quot;find_renames&quot; <p>Detect renames.</p> </dd>
</dl> 
<ul> <li>&quot;file_flags&quot; <p>See &quot;Git::Raw::Index-&gt;merge()&quot; for options.</p> </li> <li>&quot;favor&quot; <p>Specify content automerging behaviour. Valid values are &quot;ours&quot;, &quot;theirs&quot;, and &quot;union&quot;.</p> </li> <li>&quot;rename_threshold&quot; <p>Similarity metric for considering a file renamed (default is 50).</p> </li> <li>&quot;target_limit&quot; <p>Maximum similarity sources to examine (overrides the &quot;merge.renameLimit&quot; configuration entry) (default is 200).</p> </li>
</ul>
<p>Example:</p>

<pre>    my $branch = Git::Raw::Branch -&gt; lookup($repo, 'branch', 1);
    my $analysis = $repo -&gt; merge_analysis($branch);
    my $merge_opts = {
      'favor' =&gt; 'theirs'
    };
    my $checkout_opts = {
      'checkout_strategy' =&gt; {
        'force' =&gt; 1
      }
    };
    $repo -&gt; merge($branch1, $merge_opts, $checkout_opts);
</pre> <h3>ignore( $rules )</h3>
<p>Add an ignore rules to the repository. The format of the rules is the same one of the &quot;.gitignore&quot; file (see the <a href="/docs/linux/man/5-gitignore/">gitignore</a>(5) manpage). Example:</p>

<pre>    $repo -&gt; ignore(&quot;*.o\n&quot;);
</pre> <h3>path_is_ignored( $path )</h3>
<p>Checks the ignore rules to see if they would apply to the given file. This indicates if the file would be ignored regardless of whether the file is already in the index or committed to the repository.</p> <h3>diff( [\%diff_opts] )</h3>
<p>Compute the Git::Raw::Diff between the repo's default index and another tree. Valid fields for the %diff_opts hash are:</p>
<ul> <li>&quot;tree&quot; <p>If provided, the diff is computed between &quot;tree&quot; and the repo's default index. The default is the repo's working directory.</p> </li> <li>&quot;flags&quot; <p>Flags for generating the diff. Valid values include:</p> </li>
</ul> <ul> <li>&quot;reverse&quot; <p>Reverse the sides of the diff.</p> </li> <li>&quot;include_ignored&quot; <p>Include ignored files in the diff.</p> </li> <li>&quot;include_typechange&quot; <p>Enable the generation of typechange delta records.</p> </li> <li>&quot;recurse_ignored_dirs&quot; <p>Even if &quot;include_ignored&quot; is specified, an entire ignored directory will be marked with only a single entry in the diff. This flag adds all files under the directory as ignored entries, too.</p> </li> <li>&quot;include_untracked&quot; <p>Include untracked files in the diff.</p> </li> <li>&quot;recurse_untracked_dirs&quot; <p>Even if &quot;include_untracked&quot; is specified, an entire untracked directory will be marked with only a single entry in the diff (core git behaviour). This flag adds all files under untracked directories as untracked entries, too.</p> </li> <li>&quot;ignore_filemode&quot; <p>Ignore file mode changes.</p> </li> <li>&quot;ignore_case&quot; <p>Use case insensitive filename comparisons.</p> </li> <li>&quot;ignore_submodules&quot; <p>Treat all submodules as unmodified.</p> </li> <li>&quot;ignore_whitespace&quot; <p>Ignore all whitespace.</p> </li> <li>&quot;ignore_whitespace_change&quot; <p>Ignore changes in amount of whitespace.</p> </li> <li>&quot;ignore_whitespace_eol&quot; <p>Ignore whitespace at end of line.</p> </li> <li>&quot;skip_binary_check&quot; <p>Disable updating of the binary flag in delta records. This is useful when iterating over a diff if you don't need hunk and data callbacks and want to avoid having to load file completely.</p> </li> <li>&quot;enable_fast_untracked_dirs&quot; <p>When diff finds an untracked directory, to match the behavior of core git, it scans the contents for ignored and untracked files. If all contents are ignore, then the directory is ignored. If any contents are not ignored, then the directory is untracked. This is extra work that may not matter in many cases. This flag turns off that scan and immediately labels an untracked directory as untracked (changing the behavior to not match core git).</p> </li> <li>&quot;show_untracked_content&quot; <p>Include the content of untracked files. This implies &quot;include_untracked&quot;.</p> </li> <li>&quot;show_unmodified&quot; <p>Include the names of unmodified files.</p> </li> <li>&quot;patience&quot; <p>Use the &quot;patience diff&quot; algorithm.</p> </li> <li>&quot;minimal&quot; <p>Take extra time to find minimal diff.</p> </li> <li>&quot;show_binary&quot; <p>Include the necessary deflate / delta information so that &quot;git apply&quot; can apply given diff information to binary files.</p> </li> <li>&quot;force_text&quot; <p>Treat all files as text, disabling binary attributes and detection.</p> </li> <li>&quot;force_binary&quot; <p>Treat all files as binary, disabling text diffs.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>&quot;prefix&quot;</dd>
</dl> <ul> <li>&quot;a&quot; <p>The virtual &quot;directory&quot; to prefix to old file names in hunk headers. (Default is &quot;a&quot;.)</p> </li> <li>&quot;b&quot; <p>The virtual &quot;directory&quot; to prefix to new file names in hunk headers. (Default is &quot;b&quot;.)</p> </li>
</ul> 
<ul> <li>&quot;context_lines&quot; <p>The number of unchanged lines that define the boundary of a hunk (and to display before and after)</p> </li> <li>&quot;interhunk_lines&quot; <p>The maximum number of unchanged lines between hunk boundaries before the hunks will be merged into a one.</p> </li> <li>&quot;paths&quot; <p>A list of paths to constrain diff.</p> </li>
</ul> <h3>blob( $buffer )</h3>
<p>Create a new Git::Raw::Blob. Shortcut for &quot;Git::Raw::Blob-&gt;create()&quot;.</p> <h3>branch( $name, $target )</h3>
<p>Create a new Git::Raw::Branch. Shortcut for &quot;Git::Raw::Branch-&gt;create()&quot;.</p> <h3>branches( [$type] )</h3>
<p>Retrieve a list of Git::Raw::Branch objects. Possible values for $type include &quot;local&quot;, &quot;remote&quot; or &quot;all&quot;.</p> <h3>commit( $msg, $author, $committer, \@parents, $tree [, $update_ref ] )</h3>
<p>Create a new Git::Raw::Commit. Shortcut for &quot;Git::Raw::Commit-&gt;create()&quot;.</p> <h3>tag( $name, $msg, $tagger, $target )</h3>
<p>Create a new Git::Raw::Tag. Shortcut for &quot;Git::Raw::Tag-&gt;create()&quot;.</p> <h3>tags( [$type] )</h3>
<p>Retrieve the list of annotated and/or lightweight tag objects. Possible values for $type include &quot;all&quot;, &quot;annotated&quot; or &quot;lightweight&quot;.</p> <h3>stash( $repo, $msg )</h3>
<p>Save the local modifications to a new stash. Shortcut for &quot;Git::Raw::Stash-&gt;save()&quot;.</p> <h3>remotes( )</h3>
<p>Retrieve the list of Git::Raw::Remote objects.</p> <h3>refs( )</h3>
<p>Retrieve the list of Git::Raw::Reference objects.</p> <h3>walker( )</h3>
<p>Create a new Git::Raw::Walker. Shortcut for &quot;Git::Raw::Walker-&gt;create()&quot;.</p> <h3>path( )</h3>
<p>Retrieve the complete path of the repository.</p> <h3>workdir( [$new_dir] )</h3>
<p>Retrieve the working directory of the repository. If $new_dir is passed, the working directory of the repository will be set to the directory.</p> <h3>blame( $path )</h3>
<p>Retrieve blame information for $path. Returns a Git::Raw::Blame object.</p> <h3>cherry_pick( $commit, [\%merge_opts, \%checkout_opts, $mainline] )</h3>
<p>Cherry-pick the given $commit, producing changes in the index and working directory. See &quot;Git::Raw::Repository-&gt;merge()&quot; for valid %merge_opts and %checkout_opts values. For merge commits $mainline specifies the parent.</p> <h3>revert( $commit, [\%merge_opts, \%checkout_opts, $mainline] )</h3>
<p>Revert the given $commit, producing changes in the index and working directory. See &quot;Git::Raw::Repository-&gt;merge()&quot; for valid %merge_opts and %checkout_opts values. For merge commits $mainline specifies the parent.</p> <h3>revparse( $spec )</h3>
<p>Parse the revision string $spec to for &quot;from&quot;, &quot;to&quot; and &quot;intent&quot;. Returns a list of objects in list context and the number of objects parsed from $spec in scalar context.</p>

<pre>        my ($from, $to) = $repo -&gt; revparse('HEAD~..HEAD');
        print &quot;Range is $from -&gt; $to&quot;, &quot;\n&quot;;
</pre> <h3>state( )</h3>
<p>Determine the state of the repository. One of the following values is returned:</p>
<ul> <li>&quot;none&quot; <p>Normal state</p> </li> <li>&quot;merge&quot; <p>Repository is in a merge.</p> </li> <li>&quot;revert&quot; <p>Repository is in a revert.</p> </li> <li>&quot;cherry_pick&quot; <p>Repository is in a cherry-pick.</p> </li> <li>&quot;bisect&quot; <p>Repository is bisecting.</p> </li> <li>&quot;rebase&quot; <p>Repository is rebasing.</p> </li> <li>&quot;rebase_interactive&quot; <p>Repository is in an interactive rebase.</p> </li> <li>&quot;rebase_merge&quot; <p>Repository is in an rebase merge.</p> </li> <li>&quot;apply_mailbox&quot; <p>Repository is applying patches.</p> </li> <li>&quot;mailbox_or_rebase&quot; <p>Repository is applying patches or rebasing.</p> </li>
</ul> <h3>state_cleanup( )</h3>
<p>Remove all the metadata associated with an ongoing command like merge, revert, cherry-pick, etc.</p> <h3>message( )</h3>
<p>Retrieve the content of git's prepared message i.e. &quot;.git/MERGE_MSG&quot;.</p> <h3>is_empty( )</h3>
<p>Check if the repository is empty.</p> <h3>is_bare( )</h3>
<p>Check if the repository is bare.</p> <h3>is_shallow( )</h3>
<p>Check if the repository is a shallow clone.</p> <h3>is_head_detached( )</h3>
<p>Check if the repository's &quot;HEAD&quot; is detached, that is, it points directly to a commit.</p> <h2>AUTHOR</h2>
<p>Alessandro Ghedini &lt;alexbio@cpan.org&gt;</p>
<p>Jacques Germishuys &lt;jacquesg@cpan.org&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright 2012 Alessandro Ghedini.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See http://dev.perl.org/licenses/ for more information.</p>
