---

title: "git-clone(1)"
name: "git-clone"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-clone/"
description: "git-clone – Clone a repository into a new directory"
---

<p>git-clone – Clone a repository into a new directory</p> <h2>SYNOPSIS</h2>
<pre><code>git clone [--template=&lt;template-directory&gt;]
          [-l] [-s] [--no-hardlinks] [-q] [-n] [--bare] [--mirror]
          [-o &lt;name&gt;] [-b &lt;name&gt;] [-u &lt;upload-pack&gt;] [--reference &lt;repository&gt;]
          [--dissociate] [--separate-git-dir &lt;git-dir&gt;]
          [--depth &lt;depth&gt;] [--[no-]single-branch] [--[no-]tags]
          [--recurse-submodules[=&lt;pathspec&gt;]] [--[no-]shallow-submodules]
          [--[no-]remote-submodules] [--jobs &lt;n&gt;] [--sparse] [--[no-]reject-shallow]
          [--filter=&lt;filter-spec&gt; [--also-filter-submodules]] [--] &lt;repository&gt;
          [&lt;directory&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Clones a repository into a newly created directory, creates remote-tracking branches for each branch in the cloned repository (visible using <b>git</b> <b>branch</b> <b>--remotes</b>), and creates and checks out an initial branch that is forked from the cloned repository’s currently active branch.</p>
<p>After the clone, a plain <b>git</b> <b>fetch</b> without arguments will update all the remote-tracking branches, and a <b>git</b> <b>pull</b> without arguments will in addition merge the remote master branch into the current master branch, if any (this is untrue when <b>--single-branch</b> is given; see below).</p>
<p>This default configuration is achieved by creating references to the remote branch heads under <b>refs/remotes/origin</b> and by initializing <b>remote.origin.url</b> and <b>remote.origin.fetch</b> configuration variables.</p> <h2>OPTIONS</h2>
<p><b>-l</b>, <b>--local</b></p>
<p>When the repository to clone from is on a local machine, this flag bypasses the normal &quot;Git aware&quot; transport mechanism and clones the repository by making a copy of <b>HEAD</b> and everything under objects and refs directories. The files under <b>.git/objects/</b> directory are hardlinked to save space when possible.</p><p>If the repository is specified as a local path (e.g., <b>/path/to/repo</b>), this is the default, and <b>--local</b> is essentially a no-op. If the repository is specified as a URL, then this flag is ignored (and we never use the local optimizations). Specifying <b>--no-local</b> will override the default when <b>/path/to/repo</b> is given, using the regular Git transport instead.</p>
<p>If the repository’s <b>$GIT_DIR/objects</b> has symbolic links or is a symbolic link, the clone will fail. This is a security measure to prevent the unintentional copying of files by dereferencing the symbolic links.</p>
<p>This option does not work with repositories owned by other users for security reasons, and <b>--no-local</b> must be specified for the clone to succeed.</p>
<p><b>NOTE</b>: this operation can race with concurrent modification to the source repository, similar to running <b>cp</b> <b>-r</b> <i>&lt;src&gt;</i> <i>&lt;dst&gt;</i> while modifying <i>&lt;src&gt;</i>.</p> <p><b>--no-hardlinks</b></p>
<p>Force the cloning process from a repository on a local filesystem to copy the files under the <b>.git/objects</b> directory instead of using hardlinks. This may be desirable if you are trying to make a back-up of your repository.</p>
<p><b>-s</b>, <b>--shared</b></p>
<p>When the repository to clone is on the local machine, instead of using hard links, automatically setup <b>.git/objects/info/alternates</b> to share the objects with the source repository. The resulting repository starts out without any object of its own.</p>
<p><br/>
<b>Note</b>
<br/>
this is a possibly dangerous operation; do <b>not</b> use it unless you understand what it does. If you clone your repository using this option and then delete branches (or use any other Git command that makes any existing commit unreferenced) in the source repository, some objects may become unreferenced (or dangling). These objects may be removed by normal Git operations (such as <b>git</b> <b>commit</b>) which automatically call <b>git</b> <b>maintenance</b> <b>run</b> <b>--auto</b>. (See <b><a href="/docs/linux/man/1-git-maintenance/">git-maintenance</a></b>(1).) If these objects are removed and were referenced by the cloned repository, then the cloned repository will become corrupt.</p>
<p>Note that running <b>git</b> <b>repack</b> without the <b>--local</b> option in a repository cloned with <b>--shared</b> will copy objects from the source repository into a pack in the cloned repository, removing the disk space savings of <b>clone</b> <b>--shared</b>. It is safe, however, to run <b>git</b> <b>gc</b>, which uses the <b>--local</b> option by default.</p><p>If you want to break the dependency of a repository cloned with <b>--shared</b> on its source repository, you can simply run <b>git</b> <b>repack</b> <b>-a</b> to copy all objects from the source repository into a pack in the cloned repository.</p> <p><b>--reference=</b><i>&lt;repository&gt;</i>, <b>--reference-if-able=</b><i>&lt;repository&gt;</i></p>
<p>If the reference <i>&lt;repository&gt;</i> is on the local machine, automatically setup <b>.git/objects/info/alternates</b> to obtain objects from the reference <i>&lt;repository&gt;</i>. Using an already existing repository as an alternate will require fewer objects to be copied from the repository being cloned, reducing network and local storage costs. When using the <b>--reference-if-able</b>, a non existing directory is skipped with a warning instead of aborting the clone.</p>
<p><br/>
<b>Note</b>
<br/>
see the NOTE for the <b>--shared</b> option, and also the <b>--dissociate</b> option.</p> <p><b>--dissociate</b></p>
<p>Borrow the objects from reference repositories specified with the <b>--reference</b> options only to reduce network transfer, and stop borrowing from them after a clone is made by making necessary local copies of borrowed objects. This option can also be used when cloning locally from a repository that already borrows objects from another repository—the new repository will borrow objects from the same repository, and this option can be used to stop the borrowing.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Operate quietly. Progress is not reported to the standard error stream.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Run verbosely. Does not affect the reporting of progress status to the standard error stream.</p>
<p><b>--progress</b></p>
<p>Report progress status on the standard error stream by default when attached to a terminal, unless <b>--quiet</b> is specified. This flag forces progress status even if the standard error stream is not directed to a terminal.</p>
<p><b>--server-option=</b><i>&lt;option&gt;</i></p>
<p>Transmit the given string to the server when communicating using protocol version 2. The given string must not contain a <i>NUL</i> or <i>LF</i> character. The server’s handling of server options, including unknown ones, is server-specific. When multiple <b>--server-option=</b><i>&lt;option&gt;</i> are given, they are all sent to the other side in the order listed on the command line. When no <b>--server-option=</b><i>&lt;option&gt;</i> is given from the command line, the values of configuration variable <b>remote.</b><i>&lt;name&gt;</i><b>.serverOption</b> are used instead.</p>
<p><b>-n</b>, <b>--no-checkout</b></p>
<p>Do not checkout <b>HEAD</b> after the clone is complete.</p>
<p><b>--no-reject-shallow</b>, <b>--reject-shallow</b></p>
<p>Fail if the source repository is a shallow repository. The <b>clone.rejectShallow</b> configuration variable can be used to specify the default.</p>
<p><b>--bare</b></p>
<p>Make a <i>bare</i> Git repository. That is, instead of creating <i>&lt;directory&gt;</i> and placing the administrative files in <i>&lt;directory&gt;</i><b>/.git</b>, make the <i>&lt;directory&gt;</i> itself the <b>$GIT_DIR</b>. This obviously implies the <b>--no-checkout</b> because there is nowhere to check out the working tree. Also the branch heads at the remote are copied directly to corresponding local branch heads, without mapping them to <b>refs/remotes/origin/</b>. When this option is used, neither remote-tracking branches nor the related configuration variables are created.</p>
<p><b>--sparse</b></p>
<p>Employ a sparse-checkout, with only files in the toplevel directory initially being present. The <b><a href="/docs/linux/man/1-git-sparse-checkout/">git-sparse-checkout</a></b>(1) command can be used to grow the working directory as needed.</p>
<p><b>--filter=</b><i>&lt;filter-spec&gt;</i></p>
<p>Use the partial clone feature and request that the server sends a subset of reachable objects according to a given object filter. When using <b>--filter</b>, the supplied <i>&lt;filter-spec&gt;</i> is used for the partial clone filter.</p><p>If <b>--filter=auto</b> is used the filter specification is determined automatically through the <i>promisor-remote</i> protocol (see <b>gitprotocol-v2</b>(5)) by combining the filter specifications advertised by the server for the promisor remotes that the client accepts (see the <b>promisor.acceptFromServer</b> configuration option in <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1)). This allows the server to suggest the optimal filter for the available promisor remotes.</p>
<p>As with other filter specifications, the &quot;auto&quot; value is persisted in the configuration. This ensures that future fetches will continue to adapt to the server’s current recommendation.</p>
<p>For details on all other available filter specifications, see the <b>--filter=</b><i>&lt;filter-spec&gt;</i> option in <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1).</p>
<p>For example, <b>--filter=blob:none</b> will filter out all blobs (file contents) until needed by Git. Also, <b>--filter=blob:limit=</b><i>&lt;size&gt;</i> will filter out all blobs of size at least <i>&lt;size&gt;</i>.</p> <p><b>--also-filter-submodules</b></p>
<p>Also apply the partial clone filter to any submodules in the repository. Requires <b>--filter</b> and <b>--recurse-submodules</b>. This can be turned on by default by setting the <b>clone.filterSubmodules</b> config option.</p>
<p><b>--mirror</b></p>
<p>Set up a mirror of the source repository. This implies <b>--bare</b>. Compared to <b>--bare</b>, <b>--mirror</b> not only maps local branches of the source to local branches of the target, it maps all refs (including remote-tracking branches, notes etc.) and sets up a refspec configuration such that all these refs are overwritten by a <b>git</b> <b>remote</b> <b>update</b> in the target repository.</p>
<p><b>-o</b><i>&lt;name&gt;</i>, <b>--origin=</b><i>&lt;name&gt;</i></p>
<p>Instead of using the remote name <b>origin</b> to keep track of the upstream repository, use <i>&lt;name&gt;</i>. Overrides <b>clone.defaultRemoteName</b> from the config.</p>
<p><b>-b</b><i>&lt;name&gt;</i>, <b>--branch=</b><i>&lt;name&gt;</i></p>
<p>Point the newly created <b>HEAD</b> to <i>&lt;name&gt;</i> branch instead of the branch pointed to by the cloned repository’s <b>HEAD</b>. In a non-bare repository, this is the branch that will be checked out. <b>--branch</b> can also take tags and detaches the <b>HEAD</b> at that commit in the resulting repository.</p>
<p><b>--revision=</b><i>&lt;rev&gt;</i></p>
<p>Create a new repository, and fetch the history leading to the given revision <i>&lt;rev&gt;</i> (and nothing else), without making any remote-tracking branch, and without making any local branch, and detach <b>HEAD</b> to <i>&lt;rev&gt;</i>. The argument can be a ref name (e.g. <b>refs/heads/main</b> or <b>refs/tags/v1.0</b>) that peels down to a commit, or a hexadecimal object name. This option is incompatible with <b>--branch</b> and <b>--mirror</b>.</p>
<p><b>-u</b><i>&lt;upload-pack&gt;</i>, <b>--upload-pack=</b><i>&lt;upload-pack&gt;</i></p>
<p>Specify a non-default path for the command run on the other end when the repository to clone from is accessed via ssh.</p>
<p><b>--template=</b><i>&lt;template-directory&gt;</i></p>
<p>Specify the directory from which templates will be used; (See the &quot;TEMPLATE DIRECTORY&quot; section of <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1).)</p>
<p><b>-c</b><i>&lt;key&gt;</i><b>=</b><i>&lt;value&gt;</i>, <b>--config=</b><i>&lt;key&gt;</i><b>=</b><i>&lt;value&gt;</i></p>
<p>Set a configuration variable in the newly-created repository; this takes effect immediately after the repository is initialized, but before the remote history is fetched or any files checked out. The <i>&lt;key&gt;</i> is in the same format as expected by <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) (e.g., <b>core.eol=true</b>). If multiple values are given for the same key, each value will be written to the config file. This makes it safe, for example, to add additional fetch refspecs to the origin remote.</p><p>Due to limitations of the current implementation, some configuration variables do not take effect until after the initial fetch and checkout. Configuration variables known to not take effect are: <b>remote.</b><i>&lt;name&gt;</i><b>.mirror</b> and <b>remote.</b><i>&lt;name&gt;</i><b>.tagOpt</b>. Use the corresponding <b>--mirror</b> and <b>--no-tags</b> options instead.</p> <p><b>--depth=</b><i>&lt;depth&gt;</i></p>
<p>Create a <i>shallow</i> clone with a history truncated to the specified number of commits. Implies <b>--single-branch</b> unless <b>--no-single-branch</b> is given to fetch the histories near the tips of all branches. If you want to clone submodules shallowly, also pass <b>--shallow-submodules</b>.</p>
<p><b>--shallow-since=</b><i>&lt;date&gt;</i></p>
<p>Create a shallow clone with a history after the specified time.</p>
<p><b>--shallow-exclude=</b><i>&lt;ref&gt;</i></p>
<p>Create a shallow clone with a history, excluding commits reachable from a specified remote branch or tag. This option can be specified multiple times.</p>
<p><b>--single-branch</b>, <b>--no-single-branch</b></p>
<p>Clone only the history leading to the tip of a single branch, either specified by the <b>--branch</b> option or the primary branch remote’s <b>HEAD</b> points at. Further fetches into the resulting repository will only update the remote-tracking branch for the branch this option was used for the initial cloning. If the <b>HEAD</b> at the remote did not point at any branch when <b>--single-branch</b> clone was made, no remote-tracking branch is created.</p>
<p><b>--tags</b>, <b>--no-tags</b></p>
<p>Control whether or not tags will be cloned. When <b>--no-tags</b> is given, the option will be become permanent by setting the <b>remote.</b><i>&lt;remote&gt;</i><b>.tagOpt=--no-tags</b> configuration. This ensures that future <b>git</b> <b>pull</b> and <b>git</b> <b>fetch</b> won’t follow any tags. Subsequent explicit tag fetches will still work (see <b><a href="/docs/linux/man/1-git-fetch/">git-fetch</a></b>(1)).</p><p>By default, tags are cloned and passing <b>--tags</b> is thus typically a no-op, unless it cancels out a previous <b>--no-tags</b>.</p>
<p>Can be used in conjunction with <b>--single-branch</b> to clone and maintain a branch with no references other than a single cloned branch. This is useful e.g. to maintain minimal clones of the default branch of some repository for search indexing.</p> <p><b>--recurse-submodules</b>[<b>=</b><i>&lt;pathspec&gt;</i>]</p>
<p>After the clone is created, initialize and clone submodules within based on the provided <i>&lt;pathspec&gt;</i>. If no <b>=</b><i>&lt;pathspec&gt;</i> is provided, all submodules are initialized and cloned. This option can be given multiple times for pathspecs consisting of multiple entries. The resulting clone has <b>submodule.active</b> set to the provided pathspec, or &quot;.&quot; (meaning all submodules) if no pathspec is provided.</p><p>Submodules are initialized and cloned using their default settings. This is equivalent to running <b>git</b> <b>submodule</b> <b>update</b> <b>--init</b> <b>--recursive</b> <i>&lt;pathspec&gt;</i> immediately after the clone is finished. This option is ignored if the cloned repository does not have a worktree/checkout (i.e. if any of <b>--no-checkout</b>/<b>-n</b>, <b>--bare</b>, or <b>--mirror</b> is given)</p> <p><b>--shallow-submodules</b>, <b>--no-shallow-submodules</b></p>
<p>All submodules which are cloned will be shallow with a depth of 1.</p>
<p><b>--remote-submodules</b>, <b>--no-remote-submodules</b></p>
<p>All submodules which are cloned will use the status of the submodule’s remote-tracking branch to update the submodule, rather than the superproject’s recorded SHA-1. Equivalent to passing <b>--remote</b> to <b>git</b> <b>submodule</b> <b>update</b>.</p>
<p><b>--separate-git-dir=</b><i>&lt;git-dir&gt;</i></p>
<p>Instead of placing the cloned repository where it is supposed to be, place the cloned repository at the specified directory, then make a filesystem-agnostic Git symbolic link to there. The result is Git repository can be separated from working tree.</p>
<p><b>--ref-format=</b><i>&lt;ref-format&gt;</i></p>
<p>Specify the given ref storage format for the repository. The valid values are:</p><p><b>files</b></p>
<p>for loose files with packed-refs. This is the default.</p>
<p><b>reftable</b></p>
<p>for the reftable format.</p> <p><b>-j</b><i>&lt;n&gt;</i>, <b>--jobs=</b><i>&lt;n&gt;</i></p>
<p>The number of submodules fetched at the same time. Defaults to the <b>submodule.fetchJobs</b> option.</p>
<p><i>&lt;repository&gt;</i></p>
<p>The (possibly remote) <i>&lt;repository&gt;</i> to clone from. See the GIT URLS section below for more information on specifying repositories.</p>
<p><i>&lt;directory&gt;</i></p>
<p>The name of a new directory to clone into. The &quot;humanish&quot; part of the source repository is used if no <i>&lt;directory&gt;</i> is explicitly given (<b>repo</b> for <b>/path/to/repo.git</b> and <b>foo</b> for <b>host.xz:foo/.git</b>). Cloning into an existing directory is only allowed if the directory is empty.</p>
<p><b>--bundle-uri=</b><i>&lt;uri&gt;</i></p>
<p>Before fetching from the remote, fetch a bundle from the given <i>&lt;uri&gt;</i> and unbundle the data into the local repository. The refs in the bundle will be stored under the hidden <b>refs/bundle/*</b> namespace. This option is incompatible with <b>--depth</b>, <b>--shallow-since</b>, and <b>--shallow-exclude</b>.</p> <h2>GIT URLS</h2>
<p>In general, URLs contain information about the transport protocol, the address of the remote server, and the path to the repository. Depending on the transport protocol, some of this information may be absent.</p>
<p>Git supports ssh, git, http, and https protocols (in addition, ftp and ftps can be used for fetching, but this is inefficient and deprecated; do not use them).</p>
<p>The native transport (i.e. <b>git://</b> URL) does no authentication and should be used with caution on unsecured networks.</p>
<p>The following syntaxes may be used with them:</p>

<p>•<b>ssh://</b>[<i>&lt;user&gt;</i><b>@</b>]<i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•<b>git://</b><i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•<b>http</b>[<b>s</b>]<b>://</b><i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•<b>ftp</b>[<b>s</b>]<b>://</b><i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/</b><i>&lt;path-to-git-repo&gt;</i></p>
<p>An alternative scp-like syntax may also be used with the ssh protocol:</p>

<p>•[<i>&lt;user&gt;</i><b>@</b>]<i>&lt;host&gt;</i><b>:/</b><i>&lt;path-to-git-repo&gt;</i></p>
<p>This syntax is only recognized if there are no slashes before the first colon. This helps differentiate a local path that contains a colon. For example the local path <b>foo:bar</b> could be specified as an absolute path or <b>./foo:bar</b> to avoid being misinterpreted as an ssh url.</p>
<p>The ssh and git protocols additionally support <b>~</b><i>&lt;username&gt;</i> expansion:</p>

<p>•<b>ssh://</b>[<i>&lt;user&gt;</i><b>@</b>]<i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/~</b><i>&lt;user&gt;</i><b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•<b>git://</b><i>&lt;host&gt;</i>[<b>:</b><i>&lt;port&gt;</i>]<b>/~</b><i>&lt;user&gt;</i><b>/</b><i>&lt;path-to-git-repo&gt;</i></p>

<p>•[<i>&lt;user&gt;</i><b>@</b>]<i>&lt;host&gt;</i><b>:~</b><i>&lt;user&gt;</i><b>/</b><i>&lt;path-to-git-repo&gt;</i></p>
<p>For local repositories, also supported by Git natively, the following syntaxes may be used:</p>

<p>•<b>/path/to/repo.git/</b></p>

<p>•<b>file:///path/to/repo.git/</b></p>
<p>These two syntaxes are mostly equivalent, except the former implies <b>--local</b> option.</p>
<p><b>git</b> <b>clone</b>, <b>git</b> <b>fetch</b> and <b>git</b> <b>pull</b>, but not <b>git</b> <b>push</b>, will also accept a suitable bundle file. See <b><a href="/docs/linux/man/1-git-bundle/">git-bundle</a></b>(1).</p>
<p>When Git doesn’t know how to handle a certain transport protocol, it attempts to use the <b>remote-</b><i>&lt;transport&gt;</i> remote helper, if one exists. To explicitly request a remote helper, the following syntax may be used:</p>

<p>•<i>&lt;transport&gt;</i><b>::</b><i>&lt;address&gt;</i></p>
<p>where <i>&lt;address&gt;</i> may be a path, a server and path, or an arbitrary URL-like string recognized by the specific remote helper being invoked. See <b><a href="/docs/linux/man/7-gitremote-helpers/">gitremote-helpers</a></b>(7) for details.</p>
<p>If there are a large number of similarly-named remote repositories and you want to use a different format for them (such that the URLs you use will be rewritten into URLs that work), you can create a configuration section of the form:</p>
 <pre>        [url &quot;<i>&lt;actual-url-base&gt;</i>&quot;]
                insteadOf = <i>&lt;other-url-base&gt;</i></pre> 
<p>For example, with this:</p>
 <pre>        [url &quot;git://git.host.xz/&quot;]
                insteadOf = host.xz:/path/to/
                insteadOf = work:</pre> 
<p>a URL like &quot;work:repo.git&quot; or like &quot;host.xz:/path/to/repo.git&quot; will be rewritten in any context that takes a URL to be &quot;git://git.host.xz/repo.git&quot;.</p>
<p>If you want to rewrite URLs for push only, you can create a configuration section of the form:</p>
 <pre>        [url &quot;<i>&lt;actual-url-base&gt;</i>&quot;]
                pushInsteadOf = <i>&lt;other-url-base&gt;</i></pre> 
<p>For example, with this:</p>
 <pre>        [url &quot;ssh://example.org/&quot;]
                pushInsteadOf = git://example.org/</pre> 
<p>a URL like &quot;git://example.org/path/to/repo.git&quot; will be rewritten to &quot;ssh://example.org/path/to/repo.git&quot; for pushes, but pulls will still use the original URL.</p> <h2>EXAMPLES</h2>
<p>•Clone from upstream:</p> <pre>$ git clone git://git.kernel.org/pub/scm/.../linux.git my-linux
$ cd my-linux
$ make</pre>  
<p>•Make a local clone that borrows from the current directory, without checking things out:</p> <pre>$ git clone -l -s -n . ../copy
$ cd ../copy
$ git show-branch</pre>  
<p>•Clone from upstream while borrowing from an existing local directory:</p> <pre>$ git clone --reference /git/linux.git \
        git://git.kernel.org/pub/scm/.../linux.git \
        my-linux
$ cd my-linux</pre>  
<p>•Create a bare repository to publish your changes to the public:</p> <pre>$ git clone --bare -l /home/proj/.git /pub/scm/proj.git</pre>  
<p>•Clone a local repository from a different user:</p> <pre>$ git clone --no-local /home/otheruser/proj.git /pub/scm/proj.git</pre>  <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>init.templateDir</b></p>
<p>Specify the directory from which templates will be copied. (See the &quot;TEMPLATE DIRECTORY&quot; section of <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1).)</p>
<p><b>init.defaultBranch</b></p>
<p>Allows overriding the default branch name e.g. when initializing a new repository.</p>
<p><b>init.defaultObjectFormat</b></p>
<p>Allows overriding the default object format for new repositories. See <b>--object-format=</b> in <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1). Both the command line option and the <b>GIT_DEFAULT_HASH</b> environment variable take precedence over this config.</p>
<p><b>init.defaultRefFormat</b></p>
<p>Allows overriding the default ref storage format for new repositories. See <b>--ref-format=</b> in <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1). Both the command line option and the <b>GIT_DEFAULT_REF_FORMAT</b> environment variable take precedence over this config.</p>
<p>init.defaultSubmodulePathConfig</p>
<p>A boolean that specifies if <b>git</b> <b>init</b> and <b>git</b> <b>clone</b> should automatically set <b>extensions.submodulePathConfig</b> to <b>true</b>. This allows all new repositories to automatically use the submodule path extension. Defaults to <b>false</b> when unset.</p>
<p><b>clone.defaultRemoteName</b></p>
<p>The name of the remote to create when cloning a repository. Defaults to <b>origin</b>. It can be overridden by passing the <b>--origin</b> command-line option.</p>
<p><b>clone.rejectShallow</b></p>
<p>Reject cloning a repository if it is a shallow one; this can be overridden by passing the <b>--reject-shallow</b> option on the command line.</p>
<p><b>clone.filterSubmodules</b></p>
<p>If a partial clone filter is provided (see <b>--filter</b> in <b><a href="/docs/linux/man/1-git-rev-list/">git-rev-list</a></b>(1)) and <b>--recurse-submodules</b> is used, also apply the filter to submodules.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
