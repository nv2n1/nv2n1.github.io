---

title: "git-cvsserver(1)"
name: "git-cvsserver"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-cvsserver/"
description: "git-cvsserver – A CVS server emulator for Git"
---

<p>git-cvsserver – A CVS server emulator for Git</p> <h2>SYNOPSIS</h2>
<p>SSH:</p><pre><code>export CVS_SERVER="git cvsserver"
cvs -d :ext:user@server/path/repo.git co &lt;HEAD_name&gt;</code></pre><p>pserver (/etc/inetd.conf):</p><pre><code>cvspserver stream tcp nowait nobody /usr/bin/git-cvsserver git-cvsserver pserver</code></pre><p>Usage:</p><pre><code>git-cvsserver [&lt;options&gt;] [pserver|server] [&lt;directory&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p>This application is a CVS emulation layer for Git.</p>
<p>It is highly functional. However, not all methods are implemented, and for those methods that are implemented, not all switches are implemented.</p>
<p>Testing has been done using both the CLI CVS client, and the Eclipse CVS plugin. Most functionality works fine with both of these clients.</p> <h2>OPTIONS</h2>
<p>All these options obviously only make sense if enforced by the server side. They have been implemented to resemble the <b><a href="/docs/linux/man/1-git-daemon/">git-daemon</a></b>(1) options as closely as possible.</p>
<p>--base-path &lt;path&gt;</p>
<p>Prepend <i>path</i> to requested CVSROOT</p>
<p>--strict-paths</p>
<p>Don’t allow recursing into subdirectories</p>
<p>--export-all</p>
<p>Don’t check for <b>gitcvs.enabled</b> in config. You also have to specify a list of allowed directories (see below) if you want to use this option.</p>
<p>-V, --version</p>
<p>Print version information and exit</p>
<p>-h, -H, --help</p>
<p>Print usage information and exit</p>
<p>&lt;directory&gt;</p>
<p>The remaining arguments provide a list of directories. If no directories are given, then all are allowed. Repositories within these directories still require the <b>gitcvs.enabled</b> config option, unless <b>--export-all</b> is specified.</p> <h2>LIMITATIONS</h2>
<p>CVS clients cannot tag, branch or perform Git merges.</p>
<p><i>git-cvsserver</i> maps Git branches to CVS modules. This is very different from what most CVS users would expect since in CVS modules usually represent one or more directories.</p> <h2>INSTALLATION</h2>
<p>1.If you are going to offer CVS access via pserver, add a line in /etc/inetd.conf like</p> <pre>   cvspserver stream tcp nowait nobody git-cvsserver pserver</pre> <p>Note: Some inetd servers let you specify the name of the executable independently of the value of argv[0] (i.e. the name the program assumes it was executed with). In this case the correct line in /etc/inetd.conf looks like</p>
 <pre>   cvspserver stream tcp nowait nobody /usr/bin/git-cvsserver git-cvsserver pserver</pre> <p>Only anonymous access is provided by pserver by default. To commit you will have to create pserver accounts, simply add a gitcvs.authdb setting in the config file of the repositories you want the cvsserver to allow writes to, for example:</p>
 <pre>   [gitcvs]
        authdb = /etc/cvsserver/passwd</pre> <p>The format of these files is username followed by the encrypted password, for example:</p>
 <pre>   myuser:sqkNi8zPf01HI
   myuser:$1$9K7FzU28$VfF6EoPYCJEYcVQwATgOP/
   myuser:$5$.NqmNH1vwfzGpV8B$znZIcumu1tNLATgV2l6e1/mY8RzhUDHMOaVOeL1cxV3</pre> <p>You can use the <i>htpasswd</i> facility that comes with Apache to make these files, but only with the -d option (or -B if your system supports it).</p>
<p>Preferably use the system specific utility that manages password hash creation in your platform (e.g. mkpasswd in Linux, encrypt in OpenBSD or pwhash in NetBSD) and paste it in the right location.</p>
<p>Then provide your password via the pserver method, for example:</p>
 <pre>   cvs -d:pserver:someuser:somepassword@server:/path/repo.git co &lt;HEAD_name&gt;</pre> <p>No special setup is needed for SSH access, other than having Git tools in the PATH. If you have clients that do not accept the CVS_SERVER environment variable, you can rename <i>git-cvsserver</i> to <b>cvs</b>.</p>
<p>Note: Newer CVS versions (&gt;= 1.12.11) also support specifying CVS_SERVER directly in CVSROOT like</p>
 <pre>   cvs -d &quot;:ext;CVS_SERVER=git cvsserver:user@server/path/repo.git&quot; co &lt;HEAD_name&gt;</pre> <p>This has the advantage that it will be saved in your <i>CVS/Root</i> files and you don’t need to worry about always setting the correct environment variable. SSH users restricted to <i>git-shell</i> don’t need to override the default with CVS_SERVER (and shouldn’t) as <i>git-shell</i> understands <b>cvs</b> to mean <i>git-cvsserver</i> and pretends that the other end runs the real <i>cvs</i> better.</p> 
<p>2.For each repo that you want accessible from CVS you need to edit config in the repo and add the following section.</p> <pre>   [gitcvs]
        enabled=1
        # optional for debugging
        logFile=/path/to/logfile</pre> <p>Note: you need to ensure each user that is going to invoke <i>git-cvsserver</i> has write access to the log file and to the database (see Database Backend. If you want to offer write access over SSH, the users of course also need write access to the Git repository itself.</p>
<p>You also need to ensure that each repository is &quot;bare&quot; (without a Git index file) for <b>cvs</b> <b>commit</b> to work. See <b><a href="/docs/linux/man/7-gitcvs-migration/">gitcvs-migration</a></b>(7).</p>
<p>All configuration variables can also be overridden for a specific method of access. Valid method names are &quot;ext&quot; (for SSH access) and &quot;pserver&quot;. The following example configuration would disable pserver access while still allowing access over SSH.</p>
 <pre>   [gitcvs]
        enabled=0
   [gitcvs &quot;ext&quot;]
        enabled=1</pre>  
<p>3.If you didn’t specify the CVSROOT/CVS_SERVER directly in the checkout command, automatically saving it in your <i>CVS/Root</i> files, then you need to set them explicitly in your environment. CVSROOT should be set as per normal, but the directory should point at the appropriate Git repo. As above, for SSH clients <i>not</i> restricted to <i>git-shell</i>, CVS_SERVER should be set to <i>git-cvsserver</i>.</p> <pre>   export CVSROOT=:ext:user@server:/var/git/project.git
   export CVS_SERVER=&quot;git cvsserver&quot;</pre>  
<p>4.For SSH clients that will make commits, make sure their server-side .ssh/environment files (or .bashrc, etc., according to their specific shell) export appropriate values for GIT_AUTHOR_NAME, GIT_AUTHOR_EMAIL, GIT_COMMITTER_NAME, and GIT_COMMITTER_EMAIL. For SSH clients whose login shell is bash, .bashrc may be a reasonable alternative.</p>

<p>5.Clients should now be able to check out the project. Use the CVS <i>module</i> name to indicate what Git <i>head</i> you want to check out. This also sets the name of your newly checked-out directory, unless you tell it otherwise with <b>-d</b> <i>&lt;dir-name&gt;</i>. For example, this checks out <i>master</i> branch to the <b>project-master</b> directory:</p> <pre>   cvs co -d project-master master</pre>  <h2>DATABASE BACKEND</h2>
<p><i>git-cvsserver</i> uses one database per Git head (i.e. CVS module) to store information about the repository to maintain consistent CVS revision numbers. The database needs to be updated (i.e. written to) after every commit.</p>
<p>If the commit is done directly by using <b>git</b> (as opposed to using <i>git-cvsserver</i>) the update will need to happen on the next repository access by <i>git-cvsserver</i>, independent of access method and requested operation.</p>
<p>That means that even if you offer only read access (e.g. by using the pserver method), <i>git-cvsserver</i> should have write access to the database to work reliably (otherwise you need to make sure that the database is up to date any time <i>git-cvsserver</i> is executed).</p>
<p>By default it uses SQLite databases in the Git directory, named <b>gitcvs.</b><i>&lt;module-name&gt;</i><b>.sqlite</b>. Note that the SQLite backend creates temporary files in the same directory as the database file on write so it might not be enough to grant the users using <i>git-cvsserver</i> write access to the database file without granting them write access to the directory, too.</p>
<p>The database cannot be reliably regenerated in a consistent form after the branch it is tracking has changed. Example: For merged branches, <i>git-cvsserver</i> only tracks one branch of development, and after a <i>git merge</i> an incrementally updated database may track a different branch than a database regenerated from scratch, causing inconsistent CVS revision numbers. <b>git-cvsserver</b> has no way of knowing which branch it would have picked if it had been run incrementally pre-merge. So if you have to fully or partially (from old backup) regenerate the database, you should be suspicious of pre-existing CVS sandboxes.</p>
<p>You can configure the database backend with the following configuration variables:</p> <h3>Configuring database backend</h3>
<p><i>git-cvsserver</i> uses the Perl DBI module. Please also read its documentation if changing these variables, especially about <b>DBI-</b>&gt;<b>connect</b>().</p>
<p>gitcvs.dbName</p>
<p>Database name. The exact meaning depends on the selected database driver, for SQLite this is a filename. Supports variable substitution (see below). May not contain semicolons (;). Default: <i>%Ggitcvs.%m.sqlite</i></p>
<p>gitcvs.dbDriver</p>
<p>Used DBI driver. You can specify any available driver for this here, but it might not work. cvsserver is tested with <i>DBD::SQLite</i>, reported to work with <i>DBD::Pg</i>, and reported <b>not</b> to work with <i>DBD::mysql</i>. Please regard this as an experimental feature. May not contain colons (<b>:</b>). Default: <i>SQLite</i></p>
<p>gitcvs.dbuser</p>
<p>Database user. Only useful if setting <b>dbDriver</b>, since SQLite has no concept of database users. Supports variable substitution (see below).</p>
<p>gitcvs.dbPass</p>
<p>Database password. Only useful if setting <b>dbDriver</b>, since SQLite has no concept of database passwords.</p>
<p>gitcvs.dbTableNamePrefix</p>
<p>Database table name prefix. Supports variable substitution (see below). Any non-alphabetic characters will be replaced with underscores.</p>
<p>All variables can also be set per access method, see above.</p>
<p><b>Variable substitution</b> <br/>
</p> <p>In <b>dbDriver</b> and <b>dbUser</b> you can use the following variables:</p>
<p>%G</p>
<p>Git directory name</p>
<p>%g</p>
<p>Git directory name, where all characters except for alphanumeric ones, ., and <b>-</b> are replaced with <b>_</b> (this should make it easier to use the directory name in a filename if wanted)</p>
<p>%m</p>
<p>CVS module/Git head name</p>
<p>%a</p>
<p>access method (one of &quot;ext&quot; or &quot;pserver&quot;)</p>
<p>%u</p>
<p>Name of the user running <i>git-cvsserver</i>. If no name can be determined, the numeric uid is used.</p> <h2>ENVIRONMENT</h2>
<p>These variables obviate the need for command-line options in some circumstances, allowing easier restricted usage through git-shell.</p>
<p>GIT_CVSSERVER_BASE_PATH</p>
<p>This variable replaces the argument to --base-path.</p>
<p>GIT_CVSSERVER_ROOT</p>
<p>This variable specifies a single directory, replacing the <i>&lt;directory&gt;</i>... argument list. The repository still requires the <b>gitcvs.enabled</b> config option, unless <b>--export-all</b> is specified.</p>
<p>When these environment variables are set, the corresponding command-line arguments may not be used.</p> <h2>ECLIPSE CVS CLIENT NOTES</h2>
<p>To get a checkout with the Eclipse CVS client:</p>

<p>1.Select &quot;Create a new project → From CVS checkout&quot;</p>

<p>2.Create a new location. See the notes below for details on how to choose the right protocol.</p>

<p>3.Browse the <i>modules</i> available. It will give you a list of the heads in the repository. You will not be able to browse the tree from there. Only the heads.</p>

<p>4.Pick <b>HEAD</b> when it asks what branch/tag to check out. Untick the &quot;launch commit wizard&quot; to avoid committing the .project file.</p>
<p>Protocol notes: If you are using anonymous access via pserver, just select that. Those using SSH access should choose the <i>ext</i> protocol, and configure <i>ext</i> access on the Preferences→Team→CVS→ExtConnection pane. Set CVS_SERVER to &quot;<b>git</b> <b>cvsserver</b>&quot;. Note that password support is not good when using <i>ext</i>, you will definitely want to have SSH keys setup.</p>
<p>Alternatively, you can just use the non-standard extssh protocol that Eclipse offer. In that case CVS_SERVER is ignored, and you will have to replace the cvs utility on the server with <i>git-cvsserver</i> or manipulate your <b>.bashrc</b> so that calling <i>cvs</i> effectively calls <i>git-cvsserver</i>.</p> <h2>CLIENTS KNOWN TO WORK</h2>
<p>•CVS 1.12.9 on Debian</p>

<p>•CVS 1.11.17 on MacOSX (from Fink package)</p>

<p>•Eclipse 3.0, 3.1.2 on MacOSX (see Eclipse CVS Client Notes)</p>

<p>•TortoiseCVS</p> <h2>OPERATIONS SUPPORTED</h2>
<p>All the operations required for normal use are supported, including checkout, diff, status, update, log, add, remove, commit.</p>
<p>Most CVS command arguments that read CVS tags or revision numbers (typically -r) work, and also support any git refspec (tag, branch, commit ID, etc). However, CVS revision numbers for non-default branches are not well emulated, and cvs log does not show tags or branches at all. (Non-main-branch CVS revision numbers superficially resemble CVS revision numbers, but they actually encode a git commit ID directly, rather than represent the number of revisions since the branch point.)</p>
<p>Note that there are two ways to checkout a particular branch. As described elsewhere on this page, the &quot;module&quot; parameter of cvs checkout is interpreted as a branch name, and it becomes the main branch. It remains the main branch for a given sandbox even if you temporarily make another branch sticky with cvs update -r. Alternatively, the -r argument can indicate some other branch to actually checkout, even though the module is still the &quot;main&quot; branch. Tradeoffs (as currently implemented): Each new &quot;module&quot; creates a new database on disk with a history for the given module, and after the database is created, operations against that main branch are fast. Or alternatively, -r doesn’t take any extra disk space, but may be significantly slower for many operations, like cvs update.</p>
<p>If you want to refer to a git refspec that has characters that are not allowed by CVS, you have two options. First, it may just work to supply the git refspec directly to the appropriate CVS -r argument; some CVS clients don’t seem to do much sanity checking of the argument. Second, if that fails, you can use a special character escape mechanism that only uses characters that are valid in CVS tags. A sequence of 4 or 5 characters of the form (underscore (&quot;_&quot;), dash (&quot;-&quot;), one or two characters, and dash (&quot;-&quot;)) can encode various characters based on the one or two letters: &quot;s&quot; for slash (&quot;/&quot;), &quot;p&quot; for period (&quot;.&quot;), &quot;u&quot; for underscore (&quot;_&quot;), or two hexadecimal digits for any byte value at all (typically an ASCII number, or perhaps a part of a UTF-8 encoded character).</p>
<p>Legacy monitoring operations are not supported (edit, watch and related). Exports and tagging (tags and branches) are not supported at this stage.</p> <h3>CRLF Line Ending Conversions</h3>
<p>By default the server leaves the <b>-k</b> mode blank for all files, which causes the CVS client to treat them as a text files, subject to end-of-line conversion on some platforms.</p>
<p>You can make the server use the end-of-line conversion attributes to set the <b>-k</b> modes for files by setting the <b>gitcvs.usecrlfattr</b> config variable. See <b><a href="/docs/linux/man/5-gitattributes/">gitattributes</a></b>(5) for more information about end-of-line conversion.</p>
<p>Alternatively, if <b>gitcvs.usecrlfattr</b> config is not enabled or the attributes do not allow automatic detection for a filename, then the server uses the <b>gitcvs.allBinary</b> config for the default setting. If <b>gitcvs.allBinary</b> is set, then file not otherwise specified will default to <i>-kb</i> mode. Otherwise the <b>-k</b> mode is left blank. But if <b>gitcvs.allBinary</b> is set to &quot;guess&quot;, then the correct <b>-k</b> mode will be guessed based on the contents of the file.</p>
<p>For best consistency with <i>cvs</i>, it is probably best to override the defaults by setting <b>gitcvs.usecrlfattr</b> to true, and <b>gitcvs.allBinary</b> to &quot;guess&quot;.</p> <h2>DEPENDENCIES</h2>
<p><i>git-cvsserver</i> depends on DBD::SQLite.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
