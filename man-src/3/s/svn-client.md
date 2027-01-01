---
title: "SVN::Client(3)"
name: "svn-client"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-client/"
description: "SVN::Client – Subversion client functions"
---

<p>SVN::Client – Subversion client functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use SVN::Client;
    my $client = new SVN::Client();
    # setup to handle authentication the same as the command line client
    my $config_dir = undef; # use default location
    my $config = SVN:Core::config_get_config($config_dir);
    my $config_category = $cfg-&gt;{SVN::Core::CONFIG_CATEGORY_CONFIG};
    $client-&gt;auth(
      SVN::Core::cmdline_create_auth_baton(0,           #non_interactive
                                           undef,       #username
                                           undef,       #password
                                           $config_dir,
                                           0,           #no_auth_cache
                                           0,           #trust_server_cert
                                           $config_category,
                                           undef)       #cancel_callback
    );
    # Use first argument as target and canonicalize it before using
    my $target;
    if (SVN::Core::path_is_url($ARGV[0])) {
      $target = SVN::Core::uri_canonicalize($ARGV[0]);
    } else {
      $target = SVN::Core::dirent_canonicalize($ARGV[0]);
    }
    # fetch the head revision of the target
    $client-&gt;cat(\*STDOUT, $target, 'HEAD');</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Client wraps the highest level of functions provided by subversion to accomplish specific tasks in an object oriented API. Methods are similar to the functions provided by the C API and as such the documentation for it may be helpful in understanding this interface.</p>
<p>There are a few notable differences from the C API. Most C function calls take a svn_client_ctx_t pointer as the next to last parameter. The Perl method calls take a SVN::Client object as the first parameter. This allows method call invocation of the methods to be possible. For example, the following are equivalent:</p>

<pre>  SVN::Client::add($client,$path, $recursive, $pool);
  $client-&gt;add($path, $recursive, $pool);
</pre>
<p>Many of the C API calls also take a apr_pool_t pointer as their last argument. The Perl bindings generally deal with this for you and you do not need to pass a pool parameter. However, you may still pass a pool parameter as the last parameter to override the automatic handling of this for you.</p>
<p>Users of this interface should not directly manipulate the underlying hash values but should use the respective attribute methods. Many of these attribute methods do other things, especially when setting an attribute, besides simply manipulating the value in the hash.</p> <h2>PARAMETER NOTES</h2>
<p>The client methods described below take a variety of parameters. Many of them are similar. Methods accepting parameters named below will follow the rules below or will be noted otherwise in the method description.</p>
<dl> 
<dt>$client</dt> 
<dd>An SVN::Client object that you get from the constructor.</dd> 
<dt>$url</dt> 
<dd>This is a URL to a subversion repository.</dd> 
<dt>$path</dt> 
<dd>This is a path to a file or directory on the local file system. Paths need to be canonicalized before being passed into the Subversion APIs. Paths on the local file system are called dirents and can be canonicalized by calling &quot;SVN::Core::dirent_canonicalize&quot;.</dd> 
<dt>$paths</dt> 
<dd>This argument can either be a single $path (as defined above) or a reference to an array of them.</dd> 
<dt>$target</dt> 
<dd>This is a path to a file or directory in a working copy or a URL to a file or directory in a subversion repository. Both paths and URLs need to be canonicalized before being passed into the Subversion APIs. Paths on the local file system are called dirents and can be canonicalized by calling &quot;SVN::Core::dirent_canonicalize&quot;. URLs can be canonicalized by calling &quot;SVN::Core::uri_canonicalize&quot;.</dd> 
<dt>$targets</dt> 
<dd>This argument can either be a single $target (as defined above) or a reference to an array of them.</dd> 
<dt>$revision</dt> 
<dd>This specifies a revision in the Subversion repository. You can specify a revision in several ways. The easiest and most obvious is to directly provide the revision number. You may also use the strings (aka revision keywords) 'HEAD', 'BASE', 'COMMITTED', and 'PREV' which have the same meanings as in the command line client. When referencing a working copy you can use the string 'WORKING&quot; to reference the BASE plus any local modifications. &quot;undef&quot; may be used to specify an unspecified revision. You may also pass a date by specifying the date inside curly braces '{}'. The date formats accepted are the same as the command line client accepts. Finally a &quot;_p_svn_opt_revision_t&quot; object is accepted (which may have been returned by some Subversion function).</dd> 
<dt>$recursive $nonrecursive.</dt> 
<dd>A boolean parameter that specifies if the action should follow directories. It should only be 1 or 0. $recursive means, 1 means to descend into directories, 0 means not to. $nonrecursive has the inverse meaning.</dd> 
<dt>$pool</dt> 
<dd>Pool is always an option parameter. If you wish to pass a pool parameter it should be a SVN::Pool or an apr_pool_t object.</dd>
</dl> <h2>METHODS</h2>
<p>The following methods are available:</p>
<dl> 
<dt>$client = SVN::Client-&gt;new( %options );</dt> 
<dd>This class method constructs a new &quot;SVN::Client&quot; object and returns a reference to it. <p>Key/value pair arguments may be provided to set up the initial state of the user agent. The following methods correspond to attribute methods described below:</p>  <pre>    KEY                    DEFAULT
    ----------             ----------------------------------------
    auth                   auth_baton initiated with providers that
                           read cached authentication options from
                           the subversion config only.
    cancel                 undef
    config                 Hash containing the config from the
                           default subversion config file location.
    log_msg                undef
    notify                 undef
    pool                   A new pool is created for the context.
    </pre> </dd> 
<dt>$client-&gt;add($path, $recursive, $pool);</dt> 
<dd>Similar to $client-&gt;<b>add2()</b>, but with $force always set to FALSE.</dd> 
<dt>$client-&gt;add2($path, $recursive, $force, $pool);</dt> 
<dd>Similar to $client-&gt;<b>add3()</b>, but with $no_ignore always set to FALSE.</dd> 
<dt>$client-&gt;add3($path, $recursive, $force, $no_ignore, $pool);</dt> 
<dd>Similar to $client-&gt;<b>add4()</b>, but with $add_parents always set to FALSE and $depth set according to $recursive; if TRUE, then depth is $SVN::Depth::infinity, if FALSE, then $SVN::Depth::empty.</dd> 
<dt>$client-&gt;add4($path, $depth, $force, $no_ignore, $add_parents, $pool);</dt> 
<dd>Schedule a working copy $path for addition to the repository. <p>If $depth is $SVN::Depth::empty, add just $path and nothing below it. If $SVN::Depth::files, add $path and any file children of $path. If $SVN::Depth::immediates, add $path, any file children, and any immediate subdirectories (but nothing underneath those subdirectories). If $SVN::Depth::infinity, add $path and everything under it fully recursively.</p> <p>$path's parent must be under revision control already (unless $add_parents is TRUE), but $path is not.</p> <p>Unless $force is TRUE and $path is already under version control, returns an $SVN::Error::ENTRY_EXISTS object. If $force is set, do not error on already-versioned items. When used with $depth set to $SVN::Depth::infinity it will enter versioned directories; scheduling unversioned children.</p> <p>Calls the notify callback for each added item.</p> <p>If $no_ignore is FALSE, don't add any file or directory (or recurse into any directory) that is unversioned and found by recursion (as opposed to being the explicit target $path) and whose name matches the svn:ignore property on its parent directory or the global-ignores list in $client-&gt;config. If $no_ignore is TRUE, do include such files and directories. (Note that an svn:ignore property can influence this behaviour only when recursing into an already versioned directory with $force).</p> <p>If $add_parents is TRUE, recurse up $path's directory and look for a versioned directory. If found, add all intermediate paths between it and $path. If not found return $SVN::Error::NO_VERSIONED_PARENT.</p> <p>Important: this is a <b>scheduling</b> operation. No changes will happen to the repository until a commit occurs. This scheduling can be removed with $client-&gt;<b>revert()</b>.</p> <p>No return.</p> </dd> 
<dt>$client-&gt;blame($target, $start, $end, \&amp;receiver, $pool);</dt> 
<dd>Invoke \&amp;receiver subroutine on each line-blame item associated with revision $end of $target, using $start as the default source of all blame. <p>An Error will be raised if either $start or $end is undef.</p> <p>No return.</p> <p>The blame receiver subroutine receives the following arguments: $line_no, $revision, $author, $date, $line, $pool</p> <p>$line_no is the line number of the file (starting with 0). The line was last changed in revision number $revision by $author on $date and the contents were $line.</p> <p>The blame receiver subroutine can return an svn_error_t object to return an error. All other returns will be ignored. You can create an svn_error_t object with <b>SVN::Error::create()</b>.</p> </dd> 
<dt>$client-&gt;cat(\*FILEHANDLE, $target, $revision, $pool);</dt> 
<dd>Outputs the content of the file identified by $target and $revision to the FILEHANDLE. FILEHANDLE is a reference to a filehandle. <p>If $target is not a local path and if $revision is 'PREV' (or some other kind that requires a local path), then an error will be raised, because the desired revision can not be determined.</p> </dd> 
<dt>$client-&gt;checkout($url, $path, $revision, $recursive, $pool);</dt> 
<dd>Similar to $client-&gt;<b>checkout2()</b>, but with $peg_revision always set to undef (unspecified) and $ignore_externals always set to FALSE.</dd> 
<dt>$client-&gt;checkout2($url, $path, $peg_revision, $revision, $recursive, $ignore_externals, $pool);</dt> 
<dd>Similar to $client-&gt;<b>checkout3()</b>, but with $allow_unver_obstructions always set to FALSE, and $depth set according to $recurse: if $recurse is TRUE, $depth is $SVN::Depth::infinity, if $recurse is FALSE, set $depth to $SVN::Depth::files.</dd> 
<dt>$client-&gt;checkout3($url, $path, $preg_revision, $revision, $depth, $ignore_externals, $allow_unver_obstructions, $pool);</dt> 
<dd>Checkout a working copy of $url at $revision using $path as the root directory of the newly checked out working copy. <p>The $peg_revision sets the revision at which the path in the $url is treated as representing.</p> <p>$revision must be a number, 'HEAD', or a date. If $revision does not meet these requirements the $SVN::Error::CLIENT_BAD_REVISION is raised.</p> <p>$depth is one of the constants in SVN::Depth and specifies the depth of the operation. If set to $SVN::Depth::unknown, then behave as if for $SVN::Depth::infinity, except in the case of resuming a previous checkout of $path (i.e. updating) in which case use the depth of the existing working copy.</p> <p>$ignore_exteranls if set to TRUE the operation will ignore external definitions.</p> <p>$allow_unver_obstructions if set to TRUE the operation will tolerate existing unversioned items that obstruct incoming paths. Only obstructions of the same type (file or dir) as the added item are tolerated. The text of obstructing files is left as-is, effectively treating it as a user modification after the checkout. Working properties of obstructing items are set equal to the base properties. If set to FALSE, then abort if there are any unversioned obstructing items.</p> <p>Returns the value of the revision actually checked out of the repository.</p> </dd> 
<dt>$client-&gt;cleanup($dir, $pool);</dt> 
<dd>Recursively cleanup a working copy directory, $dir, finishing any incomplete operations, removing lockfiles, etc.</dd> 
<dt>$client-&gt;commit($targets, $nonrecursive, $pool);</dt> 
<dd>Commit files or directories referenced by target. Will use the log_msg callback to obtain the log message for the commit. <p>If $targets contains no paths (zero elements), then does nothing and immediately returns without error.</p> <p>Calls the notify callback as the commit progresses with any of the following actions: $SVN::Wc::Notify::Action::commit_modified, $SVN::Wc::Notify::Action::commit_added, $SVN::Wc::Notify::Action::commit_deleted, $SVN::Wc::Notify::Action::commit_replaced, $SVN::Wc::Notify::Action::commit_postfix_txdelta.</p> <p>Use $nonrecursive to indicate that subdirectories of directory targets should be ignored.</p> <p>Returns a svn_client_commit_info_t object. If the revision member of the commit information object is $SVN::Core::INVALID_REVNUM and no error was raised, then the commit was a no-op; nothing needed to be committed.</p> </dd> 
<dt>$client-&gt;copy($src_target, $src_revision, $dst_target, $pool);</dt> 
<dd>Copies $src_target to $dst_target. <p>$src_target must be a file or directory under version control, or the URL of a versioned item in the repository. If $src_target is a URL, $src_revision is used to choose the revision from which to copy the $src_target. $dst_path must be a file or directory under version control, or a repository URL, existing or not.</p> <p>If $dst_target is a URL, immediately attempt to commit the copy action to the repository. The log_msg callback will be called to query for a commit log message. If the commit succeeds, return a svn_client_commit_info_t object.</p> <p>If $dst_target is not a URL, then this is just a variant of $client-&gt;<b>add()</b>, where the $dst_path items are scheduled for addition as copies. No changes will happen to the repository until a commit occurs. This scheduling can be removed with $client-&gt;<b>revert()</b>. undef will be returned in this case.</p> <p>Calls the notify callback for each item added at the new location, passing the new, relative path of the added item.</p> </dd> 
<dt>$client-&gt;delete($targets, $force, $pool);</dt> 
<dd>Delete items from a repository or working copy. <p>If the paths in $targets are URLs, immediately attempt to commit a deletion of the URLs from the repository. The log_msg callback will be called to query for a commit log message. If the commit succeeds, return a svn_client_commit_info_t object. Every path must belong to the same repository.</p> <p>Else, schedule the working copy paths in $targets for removal from the repository. Each path's parent must be under revision control. This is just a <b>scheduling</b> operation. No changes will happen to the repository until a commit occurs. This scheduling can be removed with $client-&gt;<b>revert()</b>. If a path is a file it is immediately removed from the working copy. If the path is a directory it will remain in the working copy but all the files, and all unversioned items it contains will be removed. If $force is not set then this operation will fail if any path contains locally modified and/or unversioned items. If $force is set such items will be deleted.</p> <p>The notify callback is called for each item deleted with the path of the deleted item.</p> <p>Has no return.</p> </dd> 
<dt>$client-&gt;diff($diff_options, $target1, $revision1, $target2, $revision2, $recursive, $ignore_ancestry, $no_diff_deleted, $outfile, $errfile, $pool);</dt> 
<dd>Produces diff output which describes the delta between $target1 at $revision1 and $target2 at $revision2. They both must represent the same node type (i.e. they most both be directories or files). The revisions must not be undef. <p>Prints the output of the diff to the filename or filehandle passed as $outfile, and any errors to the filename or filehandle passed as $errfile.</p> <p>Use $ignore_ancestry to control whether or not items being diffed will be checked for relatedness first. Unrelated items are typically transmitted to the editor as a deletion of one thing and the addition of another, but if this flag is true, unrelated items will be diffed as if they were related.</p> <p>If $no_diff_deleted is true, then no diff output will be generated on deleted files.</p> <p>$diff_options is a reference to an array of additional arguments to pass to diff process invoked to compare files. You'll usually just want to use [] to pass an empty array to return a unified context diff (like `diff -u`).</p> <p>Has no return.</p> </dd> 
<dt>$client-&gt;diff_summarize($target1, $revision1, $target2, $revision2, $recursive, $ignore_ancestry, \&amp;summarize_func, $pool);</dt> 
<dd>Produce a diff summary which lists the changed items between $target1 at $revision1 and $target2 at $revision2 without creating text deltas. $target1 and $target2 can be either working-copy paths or URLs. <p>The function may report false positives if $ignore_ancestry is false, since a file might have been modified between two revisions, but still have the same contents.</p> <p>Calls \&amp;summarize_func with with a svn_client_diff_summarize_t structure describing the difference.</p> <p>See <b>diff()</b> for a description of the other parameters.</p> <p>Has no return.</p> </dd> 
<dt>$client-&gt;export($from, $to, $revision, $force, $pool);</dt> 
<dd>Export the contents of either a subversion repository or a subversion working copy into a 'clean' directory (meaning a directory with no administrative directories). <p>$from is either the path to the working copy on disk, or a URL to the repository you wish to export.</p> <p>$to is the path to the directory where you wish to create the exported tree.</p> <p>$revision is the revision that should be exported, which is only used when exporting from a repository. It may be undef otherwise.</p> <p>The notify callback will be called for the items exported.</p> <p>Returns the value of the revision actually exported or $SVN::Core::INVALID_REVNUM for local exports.</p> </dd> 
<dt>$client-&gt;import($path, $url, $nonrecursive, $pool);</dt> 
<dd>Import file or directory $path into repository directory $url at head. <p>If some components of $url do not exist then create parent directories as necessary.</p> <p>If $path is a directory, the contents of that directory are imported directly into the directory identified by $url. Note that the directory $path itself is not imported; that is, the basename of $path is not part of the import.</p> <p>If $path is a file, then the dirname of $url is the directory receiving the import. The basename of $url is the filename in the repository. In this case if $url already exists, raise an error.</p> <p>The notify callback (if defined) will be called as the import progresses, with any of the following actions: $SVN::Wc::Notify::Action::commit_added, $SVN::Wc::Notify::Action::commit_postfix_txdelta.</p> <p>Use $nonrecursive to indicate that imported directories should not recurse into any subdirectories they may have.</p> <p>Uses the log_msg callback to determine the log message for the commit when one is needed.</p> <p>Returns a svn_client_commit_info_t object.</p> </dd> 
<dt>$client-&gt;info($path_or_url, $peg_revision, $revision, \&amp;receiver, $recurse);</dt> 
<dd>Invokes \&amp;receiver passing it information about $path_or_url for $revision. The information returned is system-generated metadata, not the sort of &quot;property&quot; metadata created by users. For methods available on the object passed to \&amp;receiver, <b>see svn_info_t</b>. <p>If both revision arguments are either svn_opt_revision_unspecified or NULL, then information will be pulled solely from the working copy; no network connections will be made.</p> <p>Otherwise, information will be pulled from a repository. The actual node revision selected is determined by the $path_or_url as it exists in $peg_revision. If $peg_revision is undef, then it defaults to HEAD for URLs or WORKING for WC targets.</p> <p>If $path_or_url is not a local path, then if $revision is PREV (or some other kind that requires a local path), an error will be returned, because the desired revision cannot be determined.</p> <p>Uses the authentication baton cached in ctx to authenticate against the repository.</p> <p>If $recurse is true (and $path_or_url is a directory) this will be a recursive operation, invoking $receiver on each child.</p>  <pre> my $receiver = sub {
     my( $path, $info, $pool ) = @_;
     print &quot;Current revision of $path is &quot;, $info-&gt;rev, &quot;\n&quot;;
 };
 $client-&gt;info( 'foo/bar.c', undef, 'WORKING', $receiver, 0 );
    </pre> </dd> 
<dt>$client-&gt;log5($targets, $peg_revision, $revision_ranges, $limit, $discover_changed_paths, $strict_node_history, $include_merged_revisions, $revprops, \&amp;log_entry_receiver, $pool);</dt> 
<dd>Invoke &quot;log_entry_receiver&quot; on each log message from each revision range in $revision_ranges in turn, inclusive (but never invoke &quot;log_entry_receiver&quot; on a given log message more than once). <p>$targets is a reference to an array of either a URL followed by zero or more relative paths, or 1 working copy path, for which log messages are desired. If the array contains only a single element you may set $targets to this element instead. &quot;log_entry_receiver&quot; is invoked only on messages whose revisions involved a change to some path in $targets.</p> <p>$peg_revision indicates in which revision $targets are valid. If $peg_revision is &quot;undef&quot;, it defaults to 'HEAD' for URLs or 'WORKING' for WC paths.</p> <p>$revision_ranges is either a single <i>revision range</i> or a reference to an array of them. A <i>revision range</i> may be specified as a reference to a two-element array &quot;[$start, $end]&quot; of $revisions or a SVN::Core::svn_opt_revision_range_t object. Examples:</p>  <pre>  $revision_ranges = ['HEAD', 1];
  $revision_ranges = [[2, 3], [5, 8], [13, 21]];
    </pre> <p>If $limit is non-zero only invoke &quot;log_entry_receiver&quot; on the first $limit logs.</p> <p>If $discover_changed_paths is true, then the <i>changed_paths2</i> field in the $log_entry argument to &quot;log_entry_receiver&quot; will be populated on each invocation. <i>Note:</i> The <i>text_modified</i> and <i>props_modified</i> fields of the <i>changed_paths2</i> structure may have the value $SVN::Tristate::unknown if the repository does not report that information.</p> <p>If $strict_node_history is true, copy history (if any exists) will not be traversed while harvesting revision logs for each target.</p> <p>If $include_merged_revisions is true, log information for revisions which have been merged to $targets will also be returned.</p> <p>If $revprops is &quot;undef&quot;, retrieve all revision properties. Otherwise $revpros should be a reference to an array of property names and only these properties will be retrieved (i.e. none if the array is empty).</p> <p>Use $pool for any temporary allocation.</p> <p>Calls the notify subroutine with a $SVN::Wc::Notify::Action::skip signal on any unversioned $targets.</p> <p>The &quot;log_entry_receiver&quot; takes the following arguments: &quot;$log_entry, $pool&quot;. $log_entry is a SVN::Core::svn_log_entry_t object.</p> </dd> 
<dt>$client-&gt;log4($targets, $peg_revision, $start, $end, $limit, $discover_changed_paths, $strict_node_history, $include_merged_revisions, $revprops, \&amp;log_entry_receiver, $pool);</dt> 
<dd>Similar to &quot;$client-&gt;log5()&quot;, but takes explicit $start and $end parameters instead of $revision_ranges. <p>Deprecated.</p> </dd> 
<dt>$client-&gt;log3($targets, $peg_revision, $start, $end, $limit, $discover_changed_paths, $strict_node_history, \&amp;log_message_receiver, $pool);</dt> 
<dd>Similar to &quot;$client-&gt;log4()&quot;, but using &quot;log_message_receiver&quot; instead of &quot;log_entry_receiver&quot;. Also, $include_merged_revisions is false and $revprops is [qw( svn:author svn:date and svn:log )]. <p>The &quot;log_message_receiver&quot; takes the following arguments: &quot;$changed_paths, $revision, $author, $date, $message, $pool&quot;. It is called once for each log $message from the $revision on $date by $author. $author, $date or $message may be &quot;undef&quot;.</p> <p>If $changed_paths is defined it references a hash with the keys every path committed in $revision; the values are SVN::Core::svn_log_changed_path_t objects.</p> <p>Deprecated.</p> </dd> 
<dt>$client-&gt;log2($targets, $start, $end, $limit, $discover_changed_paths, $strict_node_history, \&amp;log_message_receiver, $pool);</dt> 
<dd>Similar to &quot;$client-&gt;log3()&quot;, but with $peg_revision set to &quot;undef&quot;. <p>Deprecated.</p> </dd> 
<dt>$client-&gt;log($targets, $start, $end, $discover_changed_paths, $strict_node_history, \&amp;log_message_receiver, $pool);</dt> 
<dd>Similar to &quot;$client-&gt;log2()&quot;, but with $limit set to 0. <p><i>Special case for repositories at revision 0:</i> If $start is 'HEAD' and $end is 1, then handle an empty (no revisions) repository specially: instead of erroring because requested revision 1 when the highest revision is 0, just invoke &quot;log_message_receiver&quot; on revision 0, passing &quot;undef&quot; to $changed_paths and empty strings for the author and date. This is because that particular combination of $start and $end usually indicates the common case of log invocation; the user wants to see all log messages from youngest to oldest, where the oldest commit is revision 1. That works fine, except there are no commits in the repository, hence this special case.</p> <p>Deprecated.</p> </dd> 
<dt>$client-&gt;ls($target, $revision, $recursive, $pool);</dt> 
<dd>Returns a hash of svn_dirent_t objects for $target at $revision. <p>If $target is a directory, returns entries for all of the directories' contents. If $recursive is true, it will recurse subdirectories in $target.</p> <p>If $target is a file only return an entry for the file.</p> <p>If $target is non-existent, raises the $SVN::Error::FS_NOT_FOUND error.</p> </dd> 
<dt>$client-&gt;merge($src1, $rev1, $src2, $rev2, $target_wcpath, $recursive, $ignore_ancestry, $force, $dry_run, $pool);</dt> 
<dd>Merge changes from $src1/$rev1 to $src2/$rev2 into the working-copy path $target_wcpath. <p>$src1 and $src2 are either URLs that refer to entries in the repository, or paths to entries in the working copy.</p> <p>By 'merging', we mean: apply file differences and schedule additions &amp; deletions when appropriate.</p> <p>$src1 and $src2 must both represent the same node kind; that is, if $src1 is a directory, $src2 must also be, and if $src1 is a file, $src2 must also be.</p> <p>If either $rev1 or $rev2 is undef raises the $SVN::Error::CLIENT_BAD_REVISION error.</p> <p>If $recursive is true (and the URLs are directories), apply changes recursively; otherwise, only apply changes in the current directory.</p> <p>Use $ignore_ancestry to control whether or not items being diffed will be checked for relatedness first. Unrelated items are typically transmitted to the editor as a deletion of one thing and the addition of another, but if this flag is true, unrelated items will be diffed as if they were related.</p> <p>If $force is not set and the merge involves deleting locally modified or unversioned items the operation will raise an error. If $force is set such items will be deleted.</p> <p>Calls the notify callback once for each merged target, passing the targets local path.</p> <p>If $dry_run is true the merge is carried out, and the full notification feedback is provided, but the working copy is not modified.</p> <p>Has no return.</p> </dd> 
<dt>$client-&gt;mkdir($targets, $pool);</dt> 
<dd>Similar to $client-&gt;<b>mkdir2()</b> except it returns an svn_client_commit_info_t object instead of a svn_commit_info_t object.</dd> 
<dt>$client-&gt;mkdir2($targets, $pool);</dt> 
<dd>Similar to $client-&gt;<b>mkdir3()</b>, but with $make_parents always FALSE, and $revprop_hash always undef.</dd> 
<dt>$client-&gt;mkdir3($targets, $make_parents, $revprop_hash, $pool);</dt> 
<dd>Similar to $client-&gt;<b>mkdir4()</b>, but returns a svn_commit_info_t object rather than through a callback function.</dd> 
<dt>$client-&gt;mkdir4($targets, $make_parents, $revprop_hash, \&amp;commit_callback, $pool);</dt> 
<dd>Create a directory, either in a repository or a working copy. <p>If $targets contains URLs, immediately attempts to commit the creation of the directories in $targets in the repository. Returns a svn_client_commit_info_t object.</p> <p>Else, create the directories on disk, and attempt to schedule them for addition. In this case returns undef.</p> <p>If $make_parents is TRUE, create any non-existent parent directories also.</p> <p>If not undef, $revprop_hash is a reference to a hash table holding additional custom revision properites (property names mapped to strings) to be set on the new revision in the event that this is a committing operation. This hash cannot contain any standard Subversion properties.</p> <p>Calls the log message callback to query for a commit log message when one is needed.</p> <p>Calls the notify callback when the directory has been created (successfully) in the working copy, with the path of the new directory. Note this is only called for items added to the working copy.</p> <p>If \&amp;commit_callback is not undef, then for each successful commit, call \&amp;commit_callback with the svn_commit_info_t object for the commit.</p> </dd> 
<dt>$client-&gt;move($src_path, $src_revision, $dst_path, $force, $pool);</dt> 
<dd>Move $src_path to $dst_path. <p>$src_path must be a file or directory under version control, or the URL of a versioned item in the repository.</p> <p>If $src_path is a repository URL:</p> <p>* $dst_path must also be a repository URL (existent or not).</p> <p>* $src_revision is used to choose the revision from which to copy the $src_path.</p> <p>* The log_msg callback will be called for the commit log message.</p> <p>* The move operation will be immediately committed. If the commit succeeds, returns a svn_client_commit_info_t object.</p> <p>If $src_path is a working copy path</p> <p>* $dst_path must also be a working copy path (existent or not).</p> <p>* $src_revision is ignored and may be undef. The log_msg callback will not be called.</p> <p>* This is a scheduling operation. No changes will happen to the repository until a commit occurs. This scheduling can be removed with $client-&gt;<b>revert()</b>. If $src_path is a file it is removed from the working copy immediately. If $src_path is a directory it will remain in the working copy but all files, and unversioned items, it contains will be removed.</p> <p>* If $src_path contains locally modified and/or unversioned items and $force is not set, the copy will raise an error. If $force is set such items will be removed.</p> <p>The notify callback will be called twice for each item moved, once to indicate the deletion of the moved node, and once to indicate the addition of the new location of the node.</p> </dd> 
<dt>$client-&gt;propget($propname, $target, $revision, $recursive, $pool);</dt> 
<dd>Returns a reference to a hash containing paths or URLs, prefixed by $target (a working copy or URL), of items for which the property $propname is set, and whose values represent the property value for $propname at that path.</dd> 
<dt>$client-&gt;proplist($target, $revision, $recursive, $pool);</dt> 
<dd>Returns a reference to an array of svn_client_proplist_item_t objects. <p>For each item the node_name member of the proplist_item object contains the name relative to the same base as $target.</p> <p>If $revision is undef, then get properties from the working copy, if $target is a working copy, or from the repository head if $target is a URL. Else get the properties as of $revision.</p> <p>If $recursive is false, or $target is a file, the returned array will only contain a single element. Otherwise, it will contain one entry for each versioned entry below (and including) $target.</p> <p>If $target is not found, raises the $SVN::Error::ENTRY_NOT_FOUND error.</p> </dd> 
<dt>$client-&gt;propset($propname, $propval, $target, $recursive, $pool);</dt> 
<dd>Set $propname to $propval on $target (a working copy or URL path). <p>If $recursive is true, then $propname will be set recursively on $target and all children. If $recursive is false, and $target is a directory, $propname will be set on <b>only</b> $target.</p> <p>A $propval of undef will delete the property.</p> <p>If $propname is an svn-controlled property (i.e. prefixed with svn:), then the caller is responsible for ensuring that $propval is UTF8-encoded and uses LF line-endings.</p> </dd> 
<dt>$client-&gt;relocate($dir, $from, $to, $recursive, $pool);</dt> 
<dd>Modify a working copy directory $dir, changing any repository URLs that begin with $from to begin with $to instead, recursing into subdirectories if $recursive is true. <p>Has no return.</p> </dd> 
<dt>$client-&gt;resolved($path, $recursive, $pool);</dt> 
<dd>Removed the 'conflicted' state on a working copy path. <p>This will not semantically resolve conflicts; it just allows $path to be committed in the future. The implementation details are opaque. If $recursive is set, recurse below $path, looking for conflicts to resolve.</p> <p>If $path is not in a state of conflict to begin with, do nothing.</p> <p>If $path's conflict state is removed, call the notify callback with the $path.</p> </dd> 
<dt>$client-&gt;revert($paths, $recursive, $pool);</dt> 
<dd>Restore the pristine version of a working copy $paths, effectively undoing any local mods. <p>For each path in $paths, if it is a directory and $recursive is true, this will be a recursive operation.</p> </dd> 
<dt>$client-&gt;revprop_get($propname, $url, $revision, $pool);</dt> 
<dd>Returns two values, the first of which is the value of $propname on revision $revision in the repository represented by $url. The second value is the actual revision queried. <p>Note that unlike its cousin $client-&gt;<b>propget()</b>, this routine doesn't affect working copy at all; it's a pure network operation that queries an <b>unversioned</b> property attached to a revision. This can be used to query log messages, dates, authors, and the like.</p> </dd> 
<dt>$client-&gt;revprop_list($url, $revision, $pool);</dt> 
<dd>Returns two values, the first of which is a reference to a hash containing the properties attached to $revision in the repository represented by $url. The second value is the actual revision queried. <p>Note that unlike its cousin $client-&gt;<b>proplist()</b>, this routine doesn't read a working copy at all; it's a pure network operation that reads <b>unversioned</b> properties attached to a revision.</p> </dd> 
<dt>$client-&gt;revprop_set($propname, $propval, $url, $revision, $force, $pool);</dt> 
<dd>Set $propname to $propval on revision $revision in the repository represented by $url. <p>Returns the actual revision affected. A $propval of undef will delete the property.</p> <p>If $force is true, allow newlines in the author property.</p> <p>If $propname is an svn-controlled property (i.e. prefixed with svn:), then the caller is responsible for ensuring that the value is UTF8-encoded and uses LF line-endings.</p> <p>Note that unlike its cousin $client-&gt;<b>propset()</b>, this routine doesn't affect the working copy at all; it's a pure network operation that changes an <b>unversioned</b> property attached to a revision. This can be used to tweak log messages, dates, authors, and the like. Be careful: it's a lossy operation, meaning that any existing value is replaced with the new value, with no way to retrieve the prior value.</p> <p>Also note that unless the administrator creates a pre-revprop-change hook in the repository, this feature will fail.</p> </dd> 
<dt>$client-&gt;status($path, $revision, \&amp;status_func, $recursive, $get_all, $update, $no_ignore, $pool);</dt> 
<dd>Similar to $client-&gt;<b>status2()</b>, but with ignore_externals always set to FALSE, and with the status_func receiving a svn_wc_status2_t instead of a svn_wc_status_t object.</dd> 
<dt>$client-&gt;status2($path, $revision, \&amp;status_func, $recursive, $get_all, $update, $no_ignore, $ignore_externals, $pool);</dt> 
<dd>Similar to $client-&gt;<b>status3()</b>, but with the changelists passed as undef, and with recursive instead of depth.</dd> 
<dt>$client-&gt;status3($path, $revision, \&amp;status_func, $depth, $get_all, $update, $no_ignore, $ignore_externals, $changelists, $pool);</dt> 
<dd>Similar to $client-&gt;<b>status4()</b>, without the pool parameter to the callback and the return of the callback is ignored.</dd> 
<dt>$client-&gt;status4($path, $revision, \&amp;status_func, $depth, $get_all, $update, $no_ignore, $ignore_externals, $changelists, $pool);</dt> 
<dd>Given $path to a working copy directory (or single file), call <b>status_func()</b> with a set of svn_wc_status2_t objects which describe the status of $path and its children. <p>If $recursive is true, recurse fully, else do only immediate children.</p> <p>If $get_all is set, retrieve all entries; otherwise, retrieve only 'interesting' entries (local mods and/or out-of-date).</p> <p>If $update is set, contact the repository and augment the status objects with information about out-of-dateness (with respect to $revision). Also, will return the value of the actual revision against with the working copy was compared. (The return will be undef if $update is not set).</p> <p>Unless ignore_externals is set, the function recurses into externals definitions ('svn:externals') after handling the main target, if any exist. The function calls the notify callback with $SVN::Wc::Notify::Action::status_external action before handling each externals definition, and with $SVN::Wc::Notify::Action::status_completed after each.</p> <p>$changelists is a reference to an array of changelist names, used as a restrictive filter on items whose statuses are reported; that is don't report status about any item unless it's a member of those changelists. If changelists is empty (or altogether undef), no changelist filtering occurs.</p> <p>The status_func subroutine takes the following parameters: $path, $status, $pool</p> <p>$path is the pathname of the file or directory which status is being reported. $status is a svn_wc_status2_t object. $pool is an apr_pool_t object which is cleaned between invocations to the callback.</p> <p>The return of the status_func subroutine can be a svn_error_t object created by SVN::Error::create in order to propagate an error up.</p> </dd> 
<dt>$client-&gt;switch($path, $url, $revision, $recursive, $pool);</dt> 
<dd>Switch working tree $path to $url at $revision. <p>$revision must be a number, 'HEAD', or a date, otherwise it raises the $SVN::Error::CLIENT_BAD_REVISION error.</p> <p>Calls the notify callback on paths affected by the switch. Also invokes the callback for files that may be restored from the text-base because they were removed from the working copy.</p> <p>Summary of purpose: This is normally used to switch a working directory over to another line of development, such as a branch or a tag. Switching an existing working directory is more efficient than checking out $url from scratch.</p> <p>Returns the value of the revision to which the working copy was actually switched.</p> </dd> 
<dt>$client-&gt;update($path, $revision, $recursive, $pool)</dt> 
<dd>Similar to $client-&gt;<b>update2()</b> except that it accepts only a single target in $path, returns a single revision, and $ignore_externals is always set to FALSE.</dd> 
<dt>$client-&gt;update2($paths, $revision, $recursive, $ignore_externals, $pool)</dt> 
<dd>Similar to $client-&gt;<b>update3()</b> but with $allow_unver_obstructions always set to FALSE, $depth_is_sticky to FALSE, and $depth set according to $recursive: if $recursive is TRUE, set $depth to $SVN::Depth::infinity, if $recursive is FALSE, set $depth to $SVN::Depth::files.</dd> 
<dt>$client-&gt;update3($paths, $revision, $depth, $depth_is_sticky, $ignore_externals, $allow_unver_obstructions, $pool)</dt> 
<dd>Similar to $client-&gt;<b>update4()</b> but with $make_parents always set to FALSE and $adds_as_modification set to TRUE.</dd> 
<dt>$client-&gt;update4($paths, $revision, $depth, $depth_is_sticky, $ignore_externals, $allow_unver_obstructions, $adds_as_modification, $make_parents)</dt> 
<dd>Update working trees $paths to $revision. <p>$paths is a array reference of paths to be updated. Unversioned paths that are the direct children of a versioned path will cause an update that attempts to add that path; other unversioned paths are skipped.</p> <p>$revision must be a revision number, 'HEAD', or a date or this method will raise the $SVN::Error::CLIENT_BAD_REVISION error.</p> <p>The paths in $paths can be from multiple working copies from multiple repositories, but even if they all come from the same repository there is no guarantee that revision represented by 'HEAD' will remain the same as each path is updated.</p> <p>If $ignore_externals is set, don't process externals definitions as part of this operation.</p> <p>If $depth is $SVN::Depth::infinity, update fully recursivelly. Else if it is $SVN::Depth::immediates or $SVN::Depth::files, update each target and its file entries, but not its subdirectories. Else if $SVN::Depth::empty, update exactly each target, nonrecursively (essentially, update the target's properties).</p> <p>If $depth is $SVN::Depth::unknown, take the working depth from $paths and then describe as behaved above.</p> <p>If $depth_is_sticky is set and $depth is not $SVN::Depth::unknown, then in addition to update paths, also set their sticky ambient depth value to $depth.</p> <p>If $allow_unver_obstructions is TRUE then the update tolerates existing unversioned items that obstruct added paths. Only obstructions of the same type (file or dir) as the added item are tolerated. The text of obstructing files is left as-is, effectively treating it as a user modification after the update. Working properties of obstructing items are set equal to the base properties. If $allow_unver_obstructions is FALSE then the update will abort if there are any unversioned obstructing items.</p> <p>If $adds_as_modification is TRUE, a local addition at the same path as an incoming addition of the same node kind results in a normal node with a possible local modification, instead of a tree conflict.</p> <p>If $make_parents is TRUE, create any non-existent parent directories also by checking them out at depth=empty.</p> <p>Calls the notify callback for each item handled by the update, and also for files restored from the text-base.</p> <p>Returns an array reference to an array of revision numbers with each element set to the revision to which $revision was resolved for the corresponding element of $paths.</p> </dd> 
<dt>$client-&gt;url_from_path($target, $pool); or SVN::Client::url_from_path($target, $pool);</dt> 
<dd>Returns the URL for $target. <p>If $target is already a URL it returns $target.</p> <p>If $target is a versioned item, it returns $target's entry URL.</p> <p>If $target is unversioned (has no entry), returns undef.</p> </dd> 
<dt>$client-&gt;uuid_from_path($path, $adm_access, $pool);</dt> 
<dd>Return the repository uuid for working-copy $path, allocated in $pool. <p>Use $adm_access to retrieve the uuid from $path's entry; if not present in the entry, then call $client-&gt;<b>uuid_from_url()</b> to retrieve, using the entry's URL.</p> <p>Note: The only reason this function falls back on $client-&gt;uuid_from_url is for compatibility purposes. Old working copies may not have uuids in the entries files.</p> <p>Note: This method probably doesn't work right now without a lot of pain, because SVN::Wc is incomplete and it requires an adm_access object from it.</p> </dd> 
<dt>$client-&gt;uuid_from_url($url, $pool);</dt> 
<dd>Return repository uuid for url.</dd>
</dl> <h2>ATTRIBUTE METHODS</h2>
<p>The following attribute methods are provided that allow you to set various configuration or retrieve it. They all take value(s) to set the attribute and return the new value of the attribute or no parameters which returns the current value.</p>
<dl> 
<dt>$client-&gt;auth(<b>SVN::Client::get_username_provider()</b>);</dt> 
<dd>Provides access to the auth_baton in the svn_client_ctx_t attached to the SVN::Client object. <p>This method will accept an array or array ref of values returned from the authentication provider functions see &quot;AUTHENTICATION PROVIDERS&quot;, which it will convert to an auth_baton for you. This is the preferred method of setting the auth_baton.</p> <p>It will also accept a scalar that references a _p_svn_auth_baton_t such as those returned from SVN::Core::auth_open and SVN::Core::auth_open_helper.</p> </dd> 
<dt>$client-&gt;notify(\&amp;notify);</dt> 
<dd>Sets the notify callback for the client context to a code reference that you pass. It always returns the current codereference set. <p>The subroutine pointed to by this reference will be called when a change is made to the working copy. The return value of this function is ignored. It's only purpose is to notify you of the change.</p> <p>The subroutine will receive 6 parameters. The first parameter will be the path of the changed file (absolute or relative to the cwd). The second is an integer specifying the type of action taken. See SVN::Wc for a list of the possible actions values and what they mean. The 3rd is an integer specifying the kind of node the path is, which can be: $SVN::Node::none, $SVN::Node::file, $SVN::Node::dir, $SVN::Node::unknown. The fourth parameter is the mime-type of the file or undef if the mime-type is unknown (it will always be undef for directories). The 5th parameter is the state of the file, again see SVN::Wc for a list of the possible states. The 6th and final parameter is the numeric revision number of the changed file. The revision number will be -1 except when the action is $SVN::Wc::Notify::Action::update_completed.</p> </dd> 
<dt>$client-&gt;log_msg(\&amp;log_msg)</dt> 
<dd>Sets the log_msg callback for the client context to a code reference that you pass. It always returns the current codereference set. <p>The subroutine pointed to by this coderef will be called to get the log message for any operation that will commit a revision to the repo.</p> <p>It receives 4 parameters. The first parameter is a reference to a scalar value in which the callback should place the log_msg. If you wish to cancel the commit you can set this scalar to undef. The 2nd value is a path to any temporary file which might be holding that log message, or undef if no such file exists (though, if log_msg is undef, this value is undefined). The log message <b>MUST</b> be a UTF8 string with LF line separators. The 3rd parameter is a reference to an array of svn_client_commit_item3_t objects, which may be fully or only partially filled-in, depending on the type of commit operation. The 4th and last parameter will be a pool.</p> <p>If the function wishes to return an error it should return a svn_error_t object made with SVN::Error::create. Any other return value will be interpreted as SVN_NO_ERROR.</p> </dd> 
<dt>$client-&gt;cancel(\&amp;cancel)</dt> 
<dd>Sets the cancellation callback for the client context to a code reference that you pass. See &quot;CANCELLATION CALLBACK&quot; below for details. It always returns the current codereference set.</dd> 
<dt>$client-&gt;pool(new SVN::Pool);</dt> 
<dd>Method that sets or gets the default pool that is passed to method calls requiring a pool, but which were not explicitly passed one. <p>See SVN::Core for more information about how pools are managed in this interface.</p> </dd> 
<dt>$client-&gt;config(SVN::Core::config_get_config(undef));</dt> 
<dd>Method that allows access to the config member of the svn_client_ctx_t. Accepts a Perl hash to set, which is what functions like <b>SVN::Core:config_get_config()</b> will return. <p>It will return a _p_arp_hash_t scalar. This is a temporary situation. The return value is not particular useful. In the future, this value will be tied to the actual hash used by the C API.</p> </dd>
</dl> <h2>AUTHENTICATION PROVIDERS</h2>
<p>The following functions get authentication providers for you. They come in two forms. Standard or File versions, which look for authentication information in the subversion configuration directory that was previously cached, or Prompt versions which call a subroutine to allow you to prompt the user for the information.</p>
<p>The functions that return the svn_auth_provider_object_t for prompt style providers take a reference to a Perl subroutine to use for the callback. The first parameter each of these subroutines receive is a credential object. The subroutines return the response by setting members of that object. Members may be set like so: $cred-&gt;username(&quot;breser&quot;); These functions and credential objects always have a may_save member which specifies if the authentication data will be cached.</p>
<p>The providers are as follows:</p>

<pre>        NAME                WHAT IT HANDLES
        ----------------    ----------------------------------------
        simple              username and password pairs
        username            username only
        ssl_server_trust    server certificates and failures
                            authenticating them
        ssl_client_cert     client side certificate files
        ssl_client_cert_pw  password for a client side certificate file.
</pre>
<dl> 
<dt>SVN::Client::get_simple_provider</dt> 
<dd>Returns a simple provider that returns information from previously cached sessions. Takes no parameters or one pool parameter.</dd> 
<dt>SVN::Client::get_simple_prompt_provider</dt> 
<dd>Returns a simple provider that prompts the user via a callback. Takes two or three parameters, the first is the callback subroutine, the 2nd is the number of retries to allow, the 3rd is optionally a pool. The subroutine gets called with the following parameters: a svn_auth_cred_simple_t object, a realm string, a default username, may_save, and a pool. The svn_auth_cred_simple has the following members: username, password, and may_save.</dd> 
<dt>SVN::Client::get_username_provider</dt> 
<dd>Returns a username provider that returns information from a previously cached sessions. Takes no parameters or one pool parameter.</dd> 
<dt>SVN::Client::get_username_prompt_provider</dt> 
<dd>Returns a username provider that prompts the user via a callback. Takes two or three parameters, the first is the callback subroutine, the 2nd is the number of retries to allow, the 3rd is optionally a pool. The subroutine gets called with the following parameters: a svn_auth_cred_username_t object, a realm string, a default username, may_save, and a pool. The svn_auth_cred_username has the following members: username and may_save.</dd> 
<dt>SVN::Client::get_ssl_server_trust_file_provider</dt> 
<dd>Returns a server trust provider that returns information from previously cached sessions. Takes no parameters or optionally a pool parameter.</dd> 
<dt>SVN::Client::get_ssl_server_trust_prompt_provider</dt> 
<dd>Returns a server trust provider that prompts the user via a callback. Takes one or two parameters the callback subroutine and optionally a pool parameter. The subroutine gets called with the following parameters. A svn_auth_cred_ssl_server_trust_t object, a realm string, an integer specifying how the certificate failed authentication, a svn_auth_ssl_server_cert_info_t object, may_save, and a pool. The svn_auth_cred_ssl_server_trust_t object has the following members: may_save and accepted_failures. The svn_auth_ssl_server_cert_info_t object has the following members (and behaves just like cred objects though you can't modify it): hostname, fingerprint, valid_from, valid_until, issuer_dname, ascii_cert. <p>The masks used for determining the failures are in SVN::Auth::SSL and are named:</p> <p>$SVN::Auth::SSL::NOTYETVALID $SVN::Auth::SSL::EXPIRED $SVN::Auth::SSL::CNMISMATCH $SVN::Auth::SSL::UNKNOWNCA $SVN::Auth::SSL::OTHER</p> <p>You reply by setting the accepted_failures of the cred object with an integer of the values for what you want to accept bitwise AND'd together.</p> </dd> 
<dt>SVN::Client::get_ssl_client_cert_file_provider</dt> 
<dd>Returns a client certificate provider that returns information from previously cached sessions. Takes no parameters or optionally a pool parameter.</dd> 
<dt>SVN::Client::get_ssl_client_cert_prompt_provider</dt> 
<dd>Returns a client certificate provider that prompts the user via a callback. Takes two or three parameters: the first is the callback subroutine, the 2nd is the number of retries to allow, the 3rd is optionally a pool parameter. The subroutine gets called with the following parameters. A svn_auth_cred_ssl_client_cert object, a realm string, may_save, and a pool. The svn_auth_cred_ssl_client_cert the following members: cert_file and may_save.</dd> 
<dt>SVN::Client::get_ssl_client_cert_pw_file_provider</dt> 
<dd>Returns a client certificate password provider that returns information from previously cached sessions. Takes no parameters or optionally a pool parameter.</dd> 
<dt>SVN::Client::get_ssl_client_cert_pw_prompt_provider</dt> 
<dd>Returns a client certificate password provider that prompts the user via a callback. Takes two or three parameters, the first is the callback subroutine, the 2nd is the number of retries to allow, the 3rd is optionally a pool parameter. The subroutine gets called with the following parameters. A svn_auth_cred_ssl_client_cert_pw object, a realm string, may_save, and a pool. The svn_auth_cred_ssl_client_cert_pw has the following members: password and may_save.</dd>
</dl> <h2>CANCELLATION CALLBACK</h2>
<p>This callback will be called periodically to see if the operation should be canceled. If the operation should be canceled, the function may return one of the following values:</p>
<p>An svn_error_t object made with SVN::Error::create.</p>
<p>Any true value, in which case the bindings will generate an svn_error_t object for you with the error code of SVN_ERR_CANCELLED and the string set to &quot;By cancel callback&quot;.</p>
<p>A string, in which case the bindings will generate an svn_error_t object for you with the error code of SVN_ERR_CANCELLED and the string set to the string you returned.</p>
<p>Any other value will be interpreted as wanting to continue the operation. Generally, it's best to return 0 to continue the operation.</p> <h2>OBJECTS</h2>
<p>These are some of the object types that are returned from the methods and functions. Others are documented in SVN::Core and SVN::Wc. If an object is not documented, it is more than likely opaque and not something you can do anything with, except pass to other functions that require such objects.</p> <h3>svn_info_t</h3>
<dl> 
<dt>$info-&gt;<b>URL()</b></dt> 
<dd>Where the item lives in the repository.</dd> 
<dt>$info-&gt;<b>rev()</b></dt> 
<dd>The revision of the object. If path_or_url is a working-copy path, then this is its current working revnum. If path_or_url is a URL, then this is the repos revision that path_or_url lives in.</dd> 
<dt>$info-&gt;<b>kind()</b></dt> 
<dd>The node's kind.</dd> 
<dt>$info-&gt;<b>repos_root_URL()</b></dt> 
<dd>The root URL of the repository.</dd> 
<dt>$info-&gt;<b>repos_UUID()</b></dt> 
<dd>The repository's UUID.</dd> 
<dt>$info-&gt;<b>last_changed_rev()</b></dt> 
<dd>The last revision in which this object changed.</dd> 
<dt>$info-&gt;<b>last_changed_date()</b></dt> 
<dd>The date of the last_changed_rev.</dd> 
<dt>$info-&gt;<b>last_changed_author()</b></dt> 
<dd>The author of the last_changed_rev.</dd> 
<dt>$info-&gt;<b>lock()</b></dt> 
<dd>An exclusive lock, if present. Could be either local or remote.</dd>
</dl>
<p>See SVN::Wc::svn_wc_entry_t for the rest of these. svn_client.h indicates that these were copied from that struct and mean the same things. They are also only useful when working with a WC.</p>
<dl> 
<dt>$info-&gt;<b>has_wc_info()</b></dt> 
 
<dt>$info-&gt;<b>schedule()</b></dt> 
 
<dt>$info-&gt;<b>copyfrom_url()</b></dt> 
 
<dt>$info-&gt;<b>copyfrom_rev()</b></dt> 
 
<dt>$info-&gt;<b>text_time()</b></dt> 
 
<dt>$info-&gt;<b>prop_time()</b></dt> 
 
<dt>$info-&gt;<b>checksum()</b></dt> 
 
<dt>$info-&gt;<b>conflict_old()</b></dt> 
 
<dt>$info-&gt;<b>conflict_new()</b></dt> 
 
<dt>$info-&gt;<b>conflict_wrk()</b></dt> 
 
<dt>$info-&gt;<b>prejfile()</b></dt> 

</dl> <h3>svn_client_commit_item3_t</h3>
<dl> 
<dt>$commit_item-&gt;<b>path()</b></dt> 
<dd>Absolute working-copy path of item.</dd> 
<dt>$commit_item-&gt;<b>kind()</b></dt> 
<dd>An integer representing the type of node it is (file/dir). Can be one of the following constants: $SVN::Node::none $SVN::Node::file $SVN::Node::dir $SVN::Node::unknown</dd> 
<dt>$commit_item-&gt;<b>url()</b></dt> 
<dd>Commit URL for this item.</dd> 
<dt>$commit_item-&gt;<b>revision()</b></dt> 
<dd>Revision (copyfrom_rev if state_flags has IS_COPY set).</dd> 
<dt>$commit_item-&gt;<b>copyform_url()</b>;</dt> 
<dd>CopyFrom URL</dd> 
<dt>$commit_item-&gt;<b>state_flags()</b>;</dt> 
<dd>One of several state flags: $SVN::Client::COMMIT_ITEM_ADD $SVN::Client::COMMIT_ITEM_DELETE $SVN::Client::COMMIT_ITEM_TEXT_MODS $SVN::Client::COMMIT_ITEM_PROP_MODS $SVN::Client::COMMIT_ITEM_IS_COPY</dd> 
<dt>$commit_item-&gt;<b>incoming_prop_changes()</b></dt> 
<dd>A reference to an array of svn_prop_t objects representing changes to WC properties.</dd> 
<dt>$commit_item-&gt;<b>outgoing_prop_changes()</b></dt> 
<dd>A reference to an array of svn_prop_t objects representing extra changes to properties in the repository (which are not necessarily reflected by the WC).</dd>
</dl> <h3>svn_client_commit_info_t</h3>
<dl> 
<dt>$commit_info-&gt;<b>revision()</b></dt> 
<dd>Just committed revision.</dd> 
<dt>$commit_info-&gt;<b>date()</b></dt> 
<dd>Server-Side date of the commit as a string.</dd> 
<dt>$commit_info-&gt;<b>author()</b></dt> 
<dd>Author of the commit.</dd>
</dl> <h3>svn_client_proplist_item_t</h3>
<dl> 
<dt>$proplist-&gt;<b>node_name()</b></dt> 
<dd>The name of the node on which these properties are set.</dd> 
<dt>$proplist-&gt;<b>prop_hash()</b></dt> 
<dd>A reference to a hash of property names and values.</dd>
</dl> <h3>svn_client_diff_summarize_kind_t - SVN::Summarize</h3>
<p>An enum of the following constants:</p>
<p>$SVN::Client::Summarize::normal, $SVN::Client::Summarize::added, $SVN::Client::Summarize::modified, $SVN::Client::Summarize::deleted.</p> <h3>svn_client_diff_summarize_t</h3>
<dl> 
<dt>$diff_summarize-&gt;<b>path()</b></dt> 
<dd>Path relative to the target. If the target is a file, path is the empty string.</dd> 
<dt>$diff_summarize-&gt;<b>summarize_kind()</b></dt> 
<dd>Change kind.</dd> 
<dt>$diff_summarize-&gt;<b>prop_changed()</b></dt> 
<dd>Properties changed?</dd> 
<dt>$diff_summarize-&gt;<b>node_kind()</b></dt> 
<dd>File or dir?</dd>
</dl> <h3>ADDITIONAL METHODS</h3>
<p>The following methods work, but are not currently documented in this file. Please consult the svn_client.h section in the Subversion API for more details.</p>
<dl> 
<dt>$client-&gt;add_to_changelist(...)</dt> 
 
<dt>$client-&gt;blame2(...)</dt> 
 
<dt>$client-&gt;blame3(...)</dt> 
 
<dt>$client-&gt;blame4(...)</dt> 
 
<dt>$client-&gt;cat2(...)</dt> 
 
<dt>$client-&gt;commit2(...)</dt> 
 
<dt>$client-&gt;commit3(...)</dt> 
 
<dt>$client-&gt;commit4(...)</dt> 
 
<dt>$client-&gt;copy2(...)</dt> 
 
<dt>$client-&gt;copy3(...)</dt> 
 
<dt>$client-&gt;copy4(...)</dt> 
 
<dt>$client-&gt;create_context(...)</dt> 
 
<dt>$client-&gt;delete2(...)</dt> 
 
<dt>$client-&gt;delete3(...)</dt> 
 
<dt>$client-&gt;diff2(...)</dt> 
 
<dt>$client-&gt;diff3(...)</dt> 
 
<dt>$client-&gt;diff4(...)</dt> 
 
<dt>$client-&gt;diff_peg(...)</dt> 
 
<dt>$client-&gt;diff_peg2(...)</dt> 
 
<dt>$client-&gt;diff_peg3(...)</dt> 
 
<dt>$client-&gt;diff_peg4(...)</dt> 
 
<dt>$client-&gt;diff_summarize2(...)</dt> 
 
<dt>$client-&gt;diff_summarize_dup(...)</dt> 
 
<dt>$client-&gt;diff_summarize_peg(...)</dt> 
 
<dt>$client-&gt;diff_summarize_peg2(...)</dt> 
 
<dt>$client-&gt;export2(...)</dt> 
 
<dt>$client-&gt;export3(...)</dt> 
 
<dt>$client-&gt;export4(...)</dt> 
 
<dt>$client-&gt;import2(...)</dt> 
 
<dt>$client-&gt;import3(...)</dt> 
 
<dt>$client-&gt;info2(...)</dt> 
 
<dt>$client-&gt;invoke_blame_receiver(...)</dt> 
 
<dt>$client-&gt;invoke_blame_receiver2(...)</dt> 
 
<dt>$client-&gt;invoke_diff_summarize_func(...)</dt> 
 
<dt>$client-&gt;list(...)</dt> 
 
<dt>$client-&gt;list2(...)</dt> 
 
<dt>$client-&gt;ls2(...)</dt> 
 
<dt>$client-&gt;ls3(...)</dt> 
 
<dt>$client-&gt;merge2(...)</dt> 
 
<dt>$client-&gt;merge3(...)</dt> 
 
<dt>$client-&gt;merge_peg(...)</dt> 
 
<dt>$client-&gt;merge_peg2(...)</dt> 
 
<dt>$client-&gt;merge_peg3(...)</dt> 
 
<dt>$client-&gt;move2(...)</dt> 
 
<dt>$client-&gt;move3(...)</dt> 
 
<dt>$client-&gt;move4(...)</dt> 
 
<dt>$client-&gt;move5(...)</dt> 
 
<dt>$client-&gt;open_ra_session(...)</dt> 
 
<dt>$client-&gt;propget2(...)</dt> 
 
<dt>$client-&gt;propget3(...)</dt> 
 
<dt>$client-&gt;proplist2(...)</dt> 
 
<dt>$client-&gt;proplist3(...)</dt> 
 
<dt>$client-&gt;propset2(...)</dt> 
 
<dt>$client-&gt;propset3(...)</dt> 
 
<dt>$client-&gt;remove_from_changelist(...)</dt> 
 
<dt>$client-&gt;resolve(...)</dt> 
 
<dt>$client-&gt;revert2(...)</dt> 
 
<dt>$client-&gt;switch2(...)</dt> 
 
<dt>$client-&gt;unlock(...)</dt> 
 
<dt>$client-&gt;version(...)</dt> 

</dl> <h2>TODO</h2>
<p>* Better support for the config.</p>
<p>* Unit tests for cleanup, diff, export, merge, move, relocate, resolved and switch. This may reveal problems for using these methods as I haven't tested them yet that require deeper fixes.</p> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt;</p>
<p>Ben Reser &lt;ben@reser.org&gt;</p> <h2>COPYRIGHT</h2>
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
