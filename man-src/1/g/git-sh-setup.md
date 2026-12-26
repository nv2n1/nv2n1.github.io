---

title: "git-sh-setup(1)"
name: "git-sh-setup"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-sh-setup/"
description: "git-sh-setup – Common Git shell script setup code"
---

<p>git-sh-setup – Common Git shell script setup code</p> <h2>SYNOPSIS</h2>
<pre><code>. "$(git --exec-path)/git-sh-setup"</code></pre><h2>DESCRIPTION</h2>
<p>This is not a command the end user would want to run. Ever. This documentation is meant for people who are studying the Porcelain-ish scripts and/or are writing new ones.</p>
<p>The <i>git sh-setup</i> scriptlet is designed to be sourced (using .) by other shell scripts to set up some variables pointing at the normal Git directories and a few helper shell functions.</p>
<p>Before sourcing it, your script should set up a few variables; <b>USAGE</b> (and <b>LONG_USAGE</b>, if any) is used to define the message given by <b>usage</b>() shell function. <b>SUBDIRECTORY_OK</b> can be set if the script can run from a subdirectory of the working tree (some commands do not).</p>
<p>The scriptlet sets <b>GIT_DIR</b> and <b>GIT_OBJECT_DIRECTORY</b> shell variables, but does <b>not</b> export them to the environment.</p> <h2>FUNCTIONS</h2>
<p>die</p>
<p>exit after emitting the supplied error message to the standard error stream.</p>
<p>usage</p>
<p>die with the usage message.</p>
<p>set_reflog_action</p>
<p>Set <b>GIT_REFLOG_ACTION</b> environment to a given string (typically the name of the program) unless it is already set. Whenever the script runs a <b>git</b> command that updates refs, a reflog entry is created using the value of this string to leave the record of what command updated the ref.</p>
<p>git_editor</p>
<p>runs an editor of user’s choice (GIT_EDITOR, core.editor, VISUAL or EDITOR) on a given file, but error out if no editor is specified and the terminal is dumb.</p>
<p>is_bare_repository</p>
<p>outputs <b>true</b> or <b>false</b> to the standard output stream to indicate if the repository is a bare repository (i.e. without an associated working tree).</p>
<p>cd_to_toplevel</p>
<p>runs chdir to the toplevel of the working tree.</p>
<p>require_work_tree</p>
<p>checks if the current directory is within the working tree of the repository, and otherwise dies.</p>
<p>require_work_tree_exists</p>
<p>checks if the working tree associated with the repository exists, and otherwise dies. Often done before calling cd_to_toplevel, which is impossible to do if there is no working tree.</p>
<p>require_clean_work_tree &lt;action&gt; [&lt;hint&gt;]</p>
<p>checks that the working tree and index associated with the repository have no uncommitted changes to tracked files. Otherwise it emits an error message of the form <b>Cannot</b> <i>&lt;action&gt;</i><b>:</b> <i>&lt;reason&gt;</i>. <i>&lt;hint&gt;</i>, and dies. Example:</p> <pre>require_clean_work_tree rebase &quot;Please commit or stash them.&quot;</pre>  <p>get_author_ident_from_commit</p>
<p>outputs code for use with eval to set the GIT_AUTHOR_NAME, GIT_AUTHOR_EMAIL and GIT_AUTHOR_DATE variables for a given commit.</p>
<p>create_virtual_base</p>
<p>modifies the first file so only lines in common with the second file remain. If there is insufficient common material, then the first file is left empty. The result is suitable as a virtual base input for a 3-way merge.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
