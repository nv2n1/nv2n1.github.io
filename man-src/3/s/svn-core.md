---
title: "SVN::Core(3)"
name: "svn-core"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-core/"
description: "SVN::Core – Core module of the subversion perl bindings"
---

<p>SVN::Core – Core module of the subversion perl bindings</p> <h2>SYNOPSIS</h2>
<pre><code>    use SVN::Core; # does apr_initialize and cleanup for you
    # create a root pool and set it as default pool for later use
    my $pool = SVN::Pool-&gt;new_default;
    sub something {
        # create a subpool of the current default pool
        my $pool = SVN::Pool-&gt;new_default_sub;
        # some svn operations...
        # $pool gets destroyed and the previous default pool
        # is restored when $pool's lexical scope ends
    }
    # svn_stream_t as native perl io handle
    my $stream = $txn-&gt;root-&gt;apply_text('trunk/filea', undef);
    print $stream $text;
    close $stream;
    # native perl io handle as svn_stream_t
    SVN::Repos::dump_fs($repos, \*STDOUT, \*STDERR,
                        0, $repos-&gt;fs-&gt;youngest_rev, 0);</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Core implements higher level functions of fundamental subversion functions.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>SVN::Core::auth_open([auth provider array]);</dt> 
<dd>Takes a reference to an array of authentication providers and returns an auth_baton. If you use prompt providers you can not use this function, but need to use the auth_open_helper.</dd> 
<dt>SVN::Core::auth_open_helper([auth provider array]);</dt> 
<dd>Prompt providers return two values instead of one. The 2nd parameter is a reference to whatever was passed into them as the callback. auth_open_helper splits up these arguments, passing the provider objects into auth_open which gives it an auth_baton and putting the other ones in an array. The first return value of this function is the auth_baton, the second is a reference to an array containing the references to the callbacks. <p>These callback arrays should be stored in the object the auth_baton is attached to.</p> </dd>
</dl> <h2>OTHER OBJECTS</h2> <h3>svn_stream_t - SVN::Stream</h3>
<p>You can use native perl io handles (including io globs) as svn_stream_t in subversion functions. Returned svn_stream_t are also translated into perl io handles, so you could access them with regular print, read, etc.</p>
<p>Note that some functions take a stream to read from or write to, but do not close the stream while still holding the reference to the io handle. In this case the handle won't be destroyed properly. You should always set up the correct default pool before calling such functions.</p> <h3>svn_pool_t - SVN::Pool</h3>
<p>The perl bindings significantly simplify the usage of pools, while still being manually adjustable.</p>
<p>For functions requiring a pool as the last argument (which are, almost all of the subversion functions), the pool argument is optional. The default pool is used if it is omitted. When &quot;SVN::Core&quot; is loaded, it creates a new default pool, which is also available from &quot;SVN::Core-&gt;gpool&quot;.</p>
<p>For callback functions providing a pool to your subroutine, you could also use $pool-&gt;default to make it the default pool in the scope.</p>
<p><i>Methods</i></p>
<dl> 
<dt>new([$parent])</dt> 
<dd>Create a new pool. The pool is a root pool if $parent is not supplied.</dd> 
<dt>new_default([$parent])</dt> 
<dd>Create a new pool. The pool is a root pool if $parent is not supplied. Set the new pool as default pool.</dd> 
<dt>new_default_sub</dt> 
<dd>Create a new subpool of the current default pool, and set the resulting pool as new default pool.</dd> 
<dt>clear</dt> 
<dd>Clear the pool.</dd> 
<dt>DESTROY</dt> 
<dd>Destroy the pool. If the pool was the default pool, restore the previous default pool. This is normally called automatically when the SVN::Pool object is no longer used and destroyed by the perl garbage collector.</dd>
</dl> <h3>svn_error_t - SVN::Error</h3>
<p>By default the perl bindings handle exceptions for you. The default handler automatically croaks with an appropriate error message. This is likely sufficient for simple scripts, but more complex usage may demand handling of errors.</p>
<p>You can override the default exception handler by changing the $SVN::Error::handler variable. This variable holds a reference to a perl sub that should be called whenever an error is returned by a svn function. This sub will be passed a svn_error_t object. Its return value is ignored.</p>
<p>If you set the $SVN::Error::handler to undef then each call will return an svn_error_t object as its first return in the case of an error, followed by the normal return values. If there is no error then a svn_error_t will not be returned and only the normal return values will be returned. When using this mode you should be careful only to call functions in array context. For example: my ($ci) = $ctx-&gt;mkdir('http://svn/foo'); In this case $ci will be an svn_error_t object if an error occurs and a svn_client_commit_info object otherwise. If you leave the parenthesis off around $ci (scalar context) it will be the commit_info object, which in the case of an error will be undef.</p>
<p>If you plan on using explicit exception handling, understanding the exception handling system the C API uses is helpful. You can find information on it in the HACKING file and the API documentation. Looking at the implementation of SVN::Error::croak_on_error and SVN::Error::expanded_message may be helpful as well.</p>
<dl> 
<dt>$svn_error_t-&gt;<b>apr_err()</b></dt> 
<dd>APR error value, possibly SVN_ custom error.</dd> 
<dt>$svn_error_t-&gt;<b>message()</b></dt> 
<dd>Details from producer of error.</dd> 
<dt>$svn_error_t-&gt;<b>child()</b></dt> 
<dd>svn_error_t object of the error that's wrapped.</dd> 
<dt>$svn_error_t-&gt;<b>pool()</b></dt> 
<dd>The pool holding this error and any child errors it wraps.</dd> 
<dt>$svn_error_t-&gt;<b>file()</b></dt> 
<dd>Source file where the error originated.</dd> 
<dt>$svn_error_t-&gt;<b>line()</b></dt> 
<dd>Source line where the error originated.</dd> 
<dt>SVN::Error::strerror($apr_status_t)</dt> 
<dd>Returns the english description of the status code.</dd> 
<dt>$svn_error_t-&gt;<b>strerror()</b></dt> 
<dd>Returns the english description of the apr_err status code set on the $svn_error_t. This is short for: SVN::Error::strerror($svn_error_t-&gt;<b>apr_err()</b>);</dd> 
<dt>SVN::Error::create($apr_err, $child, $message);</dt> 
<dd>Returns a new svn_error_t object with the error status specified in $apr_err, the child as $child, and error message of $message.</dd> 
<dt>SVN::Error::quick_wrap($child, $new_msg); or $child-&gt;quick_wrap($new_msg);</dt> 
<dd>A quick n' easy way to create a wrappered exception with your own message before throwing it up the stack. <p>$child is the svn_error_t object you want to wrap and $new_msg is the new error string you want to set.</p> </dd> 
<dt>SVN::Error::compose($chain, $new_error); or $chain-&gt;compose($new_error);</dt> 
<dd>Add new_err to the end of $chain's chain of errors. <p>The $new_err chain will be copied into $chain's pool and destroyed, so $new_err itself becomes invalid after this function.</p> </dd> 
<dt>SVN::Error::clear($svn_error_t); or $svn_error_t-&gt;<b>clear()</b>;</dt> 
<dd>Free the memory used by $svn_error_t, as well as all ancestors and descendants of $svn_error_t. <p>You must call this on every svn_error_t object you get or you will leak memory.</p> </dd> 
<dt>SVN::Error::expanded_message($svn_error_t) or $svn_error_t-&gt;<b>expanded_message()</b></dt> 
<dd>Returns the error message by tracing through the svn_error_t object and its children and concatenating the error messages. This is how the internal exception handlers get their error messages.</dd> 
<dt>SVN::Error::is_error($value)</dt> 
<dd>Returns true if value is of type svn_error. Returns false if value is anything else or undefined. This is useful for seeing if a call has returned an error.</dd> 
<dt>SVN::Error::croak_on_error</dt> 
<dd>Default error handler. It takes an svn_error_t and extracts the error messages from it and croaks with those messages. <p>It can be used in two ways. The first is detailed above as setting it as the automatic exception handler via setting $SVN::Error::handler.</p> <p>The second is if you have $SVN::Error::handler set to undef as a wrapper for calls you want to croak on when there is an error, but you don't want to write an explicit error handler. For example:</p> <p>my $rev = SVN::Error::croak_on_error($ctx-&gt;checkout($url,$path,'HEAD',1));</p> <p>If there is no error then croak_on_error will return the arguments passed to it unchanged.</p> </dd> 
<dt>SVN::Error::confess_on_error</dt> 
<dd>The same as croak_on_error except it will give a more detailed stack backtrace, including internal calls within the implementation of the perl bindings. This is useful when you are doing development work on the bindings themselves.</dd> 
<dt>SVN::Error::ignore_error</dt> 
<dd>This is useful for wrapping around calls which you wish to ignore any potential error. It checks to see if the first parameter is an error and if it is it clears it. It then returns all the other parameters.</dd>
</dl> <h3>svn_log_changed_path_t</h3>
<dl> 
<dt>$lcp-&gt;<b>action()</b></dt> 
<dd>'A'dd, 'D'elete, 'R'eplace, 'M'odify</dd> 
<dt>$lcp-&gt;<b>copyfrom_path()</b></dt> 
<dd>Source path of copy, or &quot;undef&quot; if there isn't any previous revision history.</dd> 
<dt>$lcp-&gt;<b>copyfrom_rev()</b></dt> 
<dd>Source revision of copy, or $SVN::Core::INVALID_REVNUM if there is no previous history.</dd>
</dl> <h3>svn_log_changed_path2_t</h3>
<p>An object to represent a path that changed for a log entry.</p>
<dl> 
<dt>$lcp-&gt;<b>action()</b></dt> 
<dd>'A'dd, 'D'elete, 'R'eplace, 'M'odify</dd> 
<dt>$lcp-&gt;<b>copyfrom_path()</b></dt> 
<dd>Source path of copy, or &quot;undef&quot; if there isn't any previous revision history.</dd> 
<dt>$lcp-&gt;<b>copyfrom_rev()</b></dt> 
<dd>Source revision of copy, or $SVN::Core::INVALID_REVNUM if there is no previous history.</dd> 
<dt>$lcp-&gt;<b>node_kind()</b></dt> 
<dd>The type of the node, a $SVN::Node enum; may be $SVN::Node::unknown.</dd> 
<dt>$lcp-&gt;<b>text_modified()</b></dt> 
<dd>Is the text modified, a &quot;SVN::Tristate&quot; enum, may be $SVN::Tristate::unknown.</dd> 
<dt>$lcp-&gt;<b>props_modified()</b></dt> 
<dd>Are properties modified, a &quot;SVN::Tristate&quot; enum, may be $SVN::Tristate::unknown.</dd>
</dl> <h3>svn_node_kind_t - SVN::Node</h3>
<p>An enum of the following constants:</p>
<p>$SVN::Node::none, $SVN::Node::file, $SVN::Node::dir, $SVN::Node::unknown.</p> <h3>svn_tristate_t - SVN::Tristate</h3>
<p>An enum of the following constants:</p>
<p>$SVN::Tristate::true, $SVN::Tristate::false, $SVN::Tristate::unknown</p>
<p>Note that these true/false values have nothing to do with Perl's concept of truth. In fact, each constant would evaluate to true in a boolean context.</p> <h3>svn_depth_t - SVN::Depth</h3>
<p>An enum of the following constants:</p>
<dl> 
<dt>$SVN::Depth::unknown</dt> 
<dd>Depth undetermined or ignored. In some contexts, this means the client should choose an appropriate default depth. The server will generally treat it as $SVN::Depth::infinity.</dd> 
<dt>$SVN::Depth::exclude</dt> 
<dd>Exclude (i.e., don't descend into) directory D. <p>Note: In Subversion 1.5, $SVN::Depth::exclude is <b>not</b> supported anyhwere in the client-side (Wc/Client/etc) code; it is only supported as an argument to set_path functions in the Ra and Repos reporters. (This will enable future versions of Subversion to run updates, etc, against 1.5 servers with proper $SVN::Depth::exclude behavior, once we get a chance to implement client side support for $SVN::Depth::exclude).</p> </dd> 
<dt>$SVN::Depth::empty</dt> 
<dd>Just the named directory D, no entries. <p>Updates will not pull in any files or subdirectories not already present.</p> </dd> 
<dt>$SVN::Depth::files</dt> 
<dd>D + its files children, but not subdirs. <p>Updates will pull in any files not already present, but not subdirectories.</p> </dd> 
<dt>$SVN::Depth::immediates</dt> 
<dd>D + immediate children (D and its entries). <p>Updates will pull in any files or subdirectories not already present; those subdirectories' this_dir entries will have depth-empty.</p> </dd> 
<dt>$SVN::Depth::infinity</dt> 
<dd>D + all descendants (full recursion from D). <p>Updates will pull in any files or subdirectories not already present; those subdirectories' this_dir entries will have depth-infinity. Equivalent to the pre 1.5 default update behavior.</p> </dd>
</dl> <h3>svn_opt_revision_t</h3>
<p>A revision, specified in one of &quot;SVN::Core::opt_revision_*&quot; ways.</p>
<dl> 
<dt>$rev-&gt;<b>kind()</b></dt> 
<dd>An enum denoting how the revision $rev was specified. One of $SVN::Core::opt_revision_unspecified, $SVN::Core::opt_revision_number, $SVN::Core::opt_revision_date, $SVN::Core::opt_revision_committed, $SVN::Core::opt_revision_previous, $SVN::Core::opt_revision_base, $SVN::Core::opt_revision_working or $SVN::Core::opt_revision_head.</dd> 
<dt>$rev-&gt;<b>value()</b></dt> 
<dd>Extra data about the revision. Only relevant if &quot;$rev-&gt;kind&quot; is $SVN::Core::opt_revision_number (where it contains the revision number) or $SVN::Core::opt_revision_date (where it contains a date).</dd>
</dl> <h3>svn_opt_revision_range_t</h3>
<p>An object representing a range of revisions.</p>
<dl> 
<dt>$range-&gt;<b>start()</b></dt> 
<dd>The first revision in the range, a &quot;_p_svn_opt_revision_t&quot; object.</dd> 
<dt>$range-&gt;<b>end()</b></dt> 
<dd>The last revision in the range, a &quot;_p_svn_opt_revision_t&quot; object.</dd>
</dl> <h3>svn_config_t</h3>
<p>Opaque object describing a set of configuration options.</p> <h3>svn_dirent_t</h3>
<dl> 
<dt>$dirent-&gt;<b>kind()</b></dt> 
<dd>Node kind. A number which matches one of these constants: $SVN::Node::none, $SVN::Node::file, $SVN::Node::dir, $SVN::Node::unknown.</dd> 
<dt>$dirent-&gt;<b>size()</b></dt> 
<dd>Length of file text, or 0 for directories.</dd> 
<dt>$dirent-&gt;<b>has_props()</b></dt> 
<dd>Does the node have properties?</dd> 
<dt>$dirent-&gt;<b>created_rev()</b></dt> 
<dd>Last revision in which this node changed.</dd> 
<dt>$dirent-&gt;<b>time()</b></dt> 
<dd>Time of created_rev (mod-time).</dd> 
<dt>$dirent-&gt;<b>last_author()</b></dt> 
<dd>Author of created rev.</dd>
</dl> <h3>svn_commit_info_t</h3>
<dl> 
<dt>$commit-&gt;<b>revision()</b></dt> 
<dd>Just committed revision.</dd> 
<dt>$commit-&gt;<b>date()</b></dt> 
<dd>Server-side date of the commit.</dd> 
<dt>$commit-&gt;<b>author()</b></dt> 
<dd>Author of the commit.</dd> 
<dt>$commit-&gt;<b>post_commit_err()</b></dt> 
<dd>Error message from the post-commit hook, or undef.</dd> 
<dt>$commit-&gt;<b>repos_root()</b></dt> 
<dd>Repository root, may be &quot;undef&quot; if unknown.</dd>
</dl> <h3>svn_log_entry_t</h3>
<dl> 
<dt>$entry-&gt;<b>revision()</b></dt> 
<dd>The revision of the commit.</dd> 
<dt>$entry-&gt;<b>revprops()</b></dt> 
<dd>A reference to a hash of requested revision properties, which may be &quot;undef&quot; if it would contain no revprops.</dd> 
<dt>$entry-&gt;<b>has_children()</b></dt> 
<dd>Whether or not this message has children.</dd> 
<dt>$entry-&gt;<b>changed_paths2()</b></dt> 
<dd>A reference to hash containing as keys every path committed in &quot;$entry-&gt;revision()&quot;; the values are &quot;_p_svn_log_changed_path2_t&quot; objects.</dd> 
<dt>$entry-&gt;<b>non_inheritable()</b></dt> 
<dd>Whether &quot;$entry-&gt;revision()&quot; should be interpreted as non-inheritable in the same sense of &quot;_p_svn_merge_range_t&quot;.</dd> 
<dt>$entry-&gt;<b>subtractive_merge()</b></dt> 
<dd>Whether &quot;$entry-&gt;revision()&quot; is a merged revision resulting from a reverse merge.</dd>
</dl> <h3>svn_auth_cred_simple_t</h3>
<dl> 
<dt>$simple-&gt;<b>username()</b></dt> 
<dd>Username.</dd> 
<dt>$simple-&gt;<b>password()</b></dt> 
<dd>Password.</dd> 
<dt>$simple-&gt;<b>may_save()</b></dt> 
<dd>Indicates if the credentials may be saved (to disk).</dd>
</dl> <h3>svn_auth_cred_username_t</h3>
<dl> 
<dt>$username-&gt;<b>username()</b></dt> 
<dd>Username.</dd> 
<dt>$username-&gt;<b>may_save()</b></dt> 
<dd>Indicates if the credentials may be saved (to disk).</dd>
</dl> <h3>svn_auth_cred_ssl_server_trust_t</h3>
<dl> 
<dt>$strust-&gt;<b>may_save()</b></dt> 
<dd>Indicates if the credentials may be saved (to disk).</dd> 
<dt>$strust-&gt;<b>accepted_failures()</b></dt> 
<dd>Bit mask of the accepted failures.</dd>
</dl> <h3>svn_auth_ssl_server_cert_info_t</h3>
<dl> 
<dt>$scert-&gt;<b>hostname()</b></dt> 
<dd>Primary CN.</dd> 
<dt>$scert-&gt;<b>fingerprint()</b></dt> 
<dd>ASCII fingerprint.</dd> 
<dt>$scert-&gt;<b>valid_from()</b></dt> 
<dd>ASCII date from which the certificate is valid.</dd> 
<dt>$scert-&gt;<b>valid_until()</b></dt> 
<dd>ASCII date until which the certificate is valid.</dd> 
<dt>$scert-&gt;<b>issuer_dname()</b></dt> 
<dd>DN of the certificate issuer.</dd> 
<dt>$scert-&gt;<b>ascii_cert()</b></dt> 
<dd>Base-64 encoded DER certificate representation.</dd>
</dl> <h3>svn_auth_cred_ssl_client_cert_t</h3>
<dl> 
<dt>$ccert-&gt;<b>cert_file()</b></dt> 
<dd>Full paths to the certificate file.</dd> 
<dt>$ccert-&gt;<b>may_save()</b></dt> 
<dd>Indicates if the credentials may be saved (to disk).</dd>
</dl> <h3>svn_auth_cred_ssl_client_cert_pw_t</h3>
<dl> 
<dt>$ccertpw-&gt;<b>password()</b></dt> 
<dd>Certificate password.</dd> 
<dt>$ccertpw-&gt;<b>may_save()</b></dt> 
<dd>Indicates if the credentials may be saved (to disk).</dd>
</dl> <h2>CONSTANTS</h2> <h3>SVN::Auth::SSL</h3>
<dl> 
<dt>$SVN::Auth::SSL::NOTYETVALID</dt> 
<dd>Certificate is not yet valid.</dd> 
<dt>$SVN::Auth::SSL::EXPIRED</dt> 
<dd>Certificate has expired.</dd> 
<dt>$SVN::Auth::SSL::CNMISMATCH</dt> 
<dd>Certificate's CN (hostname) does not match the remote hostname.</dd> 
<dt>$SVN::Auth::SSL::UNKNOWNCA</dt> 
<dd>Certificate authority is unknown (i.e. not trusted).</dd> 
<dt>$SVN::Auth::SSL::OTHER</dt> 
<dd>Other failure. This can happen if some unknown error condition occurs.</dd>
</dl> <h3>_p_svn_lock_t</h3>
<p>Objects of this class contain information about locks placed on files in a repository. It has the following accessor methods:</p>
<dl> 
<dt>path</dt> 
<dd>The full path to the file which is locked, starting with a forward slash (&quot;/&quot;).</dd> 
<dt>token</dt> 
<dd>A string containing the lock token, which is a unique URI.</dd> 
<dt>owner</dt> 
<dd>The username of whoever owns the lock.</dd> 
<dt>comment</dt> 
<dd>A comment associated with the lock, or undef if there isn't one.</dd> 
<dt>is_dav_comment</dt> 
<dd>True if the comment was made by a generic DAV client.</dd> 
<dt>creation_date</dt> 
<dd>Time at which the lock was created, as the number of microseconds since 00:00:00 January 1, 1970 UTC. Divide it by 1_000_000 to get a Unix time_t value.</dd> 
<dt>expiration_date</dt> 
<dd>When the lock will expire. Has the value '0' if the lock will never expire.</dd>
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
