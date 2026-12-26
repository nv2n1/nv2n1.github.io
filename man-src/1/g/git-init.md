---

title: "git-init(1)"
name: "git-init"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-init/"
description: "git-init – Create an empty Git repository or reinitialize an existing one"
---

<p>git-init – Create an empty Git repository or reinitialize an existing one</p> <h2>SYNOPSIS</h2>
<pre><code>git init [-q | --quiet] [--bare] [--template=&lt;template-directory&gt;]
         [--separate-git-dir &lt;git-dir&gt;] [--object-format=&lt;format&gt;]
         [--ref-format=&lt;format&gt;]
         [-b &lt;branch-name&gt; | --initial-branch=&lt;branch-name&gt;]
         [--shared[=&lt;permissions&gt;]] [&lt;directory&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command creates an empty Git repository - basically a <b>.git</b> directory with subdirectories for <b>objects</b>, <b>refs/heads</b>, <b>refs/tags</b>, and template files. An initial branch without any commits will be created (see the <b>--initial-branch</b> option below for its name).</p>
<p>If the <b>GIT_DIR</b> environment variable is set then it specifies a path to use instead of <b>./.git</b> for the base of the repository.</p>
<p>If the object storage directory is specified via the <b>GIT_OBJECT_DIRECTORY</b> environment variable then the sha1 directories are created underneath; otherwise, the default <b>$GIT_DIR/objects</b> directory is used.</p>
<p>Running <b>git</b> <b>init</b> in an existing repository is safe. It will not overwrite things that are already there. The primary reason for rerunning <b>git</b> <b>init</b> is to pick up newly added templates (or to move the repository to another place if <b>--separate-git-dir</b> is given).</p> <h2>OPTIONS</h2>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Only print error and warning messages; all other output will be suppressed.</p>
<p><b>--bare</b></p>
<p>Create a bare repository. If <b>GIT_DIR</b> environment is not set, it is set to the current working directory.</p>
<p><b>--object-format=</b><i>&lt;format&gt;</i></p>
<p>Specify the given object <i>&lt;format&gt;</i> (hash algorithm) for the repository. The valid values are <b>sha1</b> and (if enabled) <b>sha256</b>. <b>sha1</b> is the default.</p><p>Note: At present, there is no interoperability between SHA-256 repositories and SHA-1 repositories.</p> <p>Historically, we warned that SHA-256 repositories may later need backward incompatible changes when we introduce such interoperability features. Today, we only expect compatible changes. Furthermore, if such changes prove to be necessary, it can be expected that SHA-256 repositories created with today’s Git will be usable by future versions of Git without data loss.</p>
<p><b>--ref-format=</b><i>&lt;format&gt;</i></p>
<p>Specify the given ref storage <i>&lt;format&gt;</i> for the repository. The valid values are:</p><p><b>files</b></p>
<p>for loose files with packed-refs. This is the default.</p>
<p><b>reftable</b></p>
<p>for the reftable format.</p> <p><b>--template=</b><i>&lt;template-directory&gt;</i></p>
<p>Specify the directory from which templates will be used. (See the &quot;TEMPLATE DIRECTORY&quot; section below.)</p>
<p><b>--separate-git-dir=</b><i>&lt;git-dir&gt;</i></p>
<p>Instead of initializing the repository as a directory to either <b>$GIT_DIR</b> or <b>./.git/</b>, create a text file there containing the path to the actual repository. This file acts as a filesystem-agnostic Git symbolic link to the repository.</p><p>If this is a reinitialization, the repository will be moved to the specified path.</p> <p><b>-b</b> <i>&lt;branch-name&gt;</i>, <b>--initial-branch=</b><i>&lt;branch-name&gt;</i></p>
<p>Use <i>&lt;branch-name&gt;</i> for the initial branch in the newly created repository. If not specified, fall back to the default name (currently <b>master</b>, but this will change to <b>main</b> when Git 3.0 is released). The default name can be customized via the <b>init.defaultBranch</b> configuration variable.</p>
<p><b>--shared</b>[<b>=</b>(<b>false</b>|<b>true</b>|<b>umask</b>|<b>group</b>|<b>all</b>|<b>world</b>|<b>everybody</b>|<i>&lt;perm&gt;</i>)]</p>
<p>Specify that the Git repository is to be shared amongst several users. This allows users belonging to the same group to push into that repository. When specified, the config variable <b>core.sharedRepository</b> is set so that files and directories under <b>$GIT_DIR</b> are created with the requested permissions. When not specified, Git will use permissions reported by <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2).</p><p>The option can have the following values, defaulting to <b>group</b> if no value is given:</p>
<p><b>umask</b>, <b>false</b></p>
<p>Use permissions reported by <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2). The default, when <b>--shared</b> is not specified.</p>
<p><b>group</b>, <b>true</b></p>
<p>Make the repository group-writable, (and <b>g+sx</b>, since the git group may not be the primary group of all users). This is used to loosen the permissions of an otherwise safe <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2) value. Note that the umask still applies to the other permission bits (e.g. if umask is <b>0022</b>, using <b>group</b> will not remove read privileges from other (non-group) users). See <b>0xxx</b> for how to exactly specify the repository permissions.</p>
<p><b>all</b>, <b>world</b>, <b>everybody</b></p>
<p>Same as <b>group</b>, but make the repository readable by all users.</p>
<p><i>&lt;perm&gt;</i></p>
<p><i>&lt;perm&gt;</i> is a 3-digit octal number prefixed with ‘0` and each file will have mode <i>&lt;perm&gt;</i>. <i>&lt;perm&gt;</i> will override users’ <b><a href="/docs/linux/man/2-umask/">umask</a></b>(2) value (and not only loosen permissions as <b>group</b> and <b>all</b> do). <b>0640</b> will create a repository which is group-readable, but not group-writable or accessible to others. <b>0660</b> will create a repo that is readable and writable to the current user and group, but inaccessible to others (directories and executable files get their <b>x</b> bit from the <b>r</b> bit for corresponding classes of users).</p> <p>By default, the configuration flag <b>receive.denyNonFastForwards</b> is enabled in shared repositories, so that you cannot force a non fast-forwarding push into it.</p>
<p>If you provide a <i>&lt;directory&gt;</i>, the command is run inside it. If this directory does not exist, it will be created.</p> <h2>TEMPLATE DIRECTORY</h2>
<p>Files and directories in the template directory whose name do not start with a dot will be copied to the <b>$GIT_DIR</b> after it is created.</p>
<p>The template directory will be one of the following (in order):</p>

<p>•the argument given with the <b>--template</b> option;</p>

<p>•the contents of the <b>$GIT_TEMPLATE_DIR</b> environment variable;</p>

<p>•the <b>init.templateDir</b> configuration variable; or</p>

<p>•the default template directory: <b>/usr/share/git-core/templates</b>.</p>
<p>The default template directory includes some directory structure, suggested &quot;exclude patterns&quot; (see <b><a href="/docs/linux/man/5-gitignore/">gitignore</a></b>(5)), and sample hook files.</p>
<p>The sample hooks are all disabled by default. To enable one of the sample hooks rename it by removing its <b>.sample</b> suffix.</p>
<p>See <b><a href="/docs/linux/man/5-githooks/">githooks</a></b>(5) for more general info on hook execution.</p> <h2>EXAMPLES</h2>
<p>Start a new Git repository for an existing code base</p>  <pre>$ cd /path/to/my/codebase
$ git init      <b>(1)</b>
$ git add .     <b>(2)</b>
$ git commit    <b>(3)</b></pre> 
<table> <tr> <td style="text-align: right;"><b>1.</b></td> <td>Create a <b>/path/to/my/codebase/.git</b> directory.</td> </tr> <tr> <td style="text-align: right;"><b>2.</b></td> <td>Add all existing files to the index.</td> </tr> <tr> <td style="text-align: right;"><b>3.</b></td> <td>Record the pristine state as the first commit in the history.</td> </tr>
</table> <h2>CONFIGURATION</h2>
<p>Everything below this line in this section is selectively included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content is the same as what’s found there:</p>
<p><b>init.templateDir</b></p>
<p>Specify the directory from which templates will be copied.</p>
<p><b>init.defaultBranch</b></p>
<p>Allows overriding the default branch name e.g. when initializing a new repository.</p>
<p><b>init.defaultObjectFormat</b></p>
<p>Allows overriding the default object format for new repositories. See <b>--object-format=</b> in <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1). Both the command line option and the <b>GIT_DEFAULT_HASH</b> environment variable take precedence over this config.</p>
<p><b>init.defaultRefFormat</b></p>
<p>Allows overriding the default ref storage format for new repositories. See <b>--ref-format=</b> in <b><a href="/docs/linux/man/1-git-init/">git-init</a></b>(1). Both the command line option and the <b>GIT_DEFAULT_REF_FORMAT</b> environment variable take precedence over this config.</p>
<p>init.defaultSubmodulePathConfig</p>
<p>A boolean that specifies if <b>git</b> <b>init</b> and <b>git</b> <b>clone</b> should automatically set <b>extensions.submodulePathConfig</b> to <b>true</b>. This allows all new repositories to automatically use the submodule path extension. Defaults to <b>false</b> when unset.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
