---

title: "git-notes(1)"
name: "git-notes"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-notes/"
description: "git-notes – Add or inspect object notes"
---

<p>git-notes – Add or inspect object notes</p> <h2>SYNOPSIS</h2>
<pre><code>git notes [list [&lt;object&gt;]]
git notes add [-f] [--allow-empty] [--[no-]separator | --separator=&lt;paragraph-break&gt;] [--[no-]stripspace] [-F &lt;file&gt; | -m &lt;msg&gt; | (-c | -C) &lt;object&gt;] [-e] [&lt;object&gt;]
git notes copy [-f] ( --stdin | &lt;from-object&gt; [&lt;to-object&gt;] )
git notes append [--allow-empty] [--[no-]separator | --separator=&lt;paragraph-break&gt;] [--[no-]stripspace] [-F &lt;file&gt; | -m &lt;msg&gt; | (-c | -C) &lt;object&gt;] [-e] [&lt;object&gt;]
git notes edit [--allow-empty] [&lt;object&gt;] [--[no-]stripspace]
git notes show [&lt;object&gt;]
git notes merge [-v | -q] [-s &lt;strategy&gt; ] &lt;notes-ref&gt;
git notes merge --commit [-v | -q]
git notes merge --abort [-v | -q]
git notes remove [--ignore-missing] [--stdin] [&lt;object&gt;...]
git notes prune [-n] [-v]
git notes get-ref</code></pre><h2>DESCRIPTION</h2>
<p>Adds, removes, or reads notes attached to objects, without touching the objects themselves.</p>
<p>By default, notes are saved to and read from <b>refs/notes/commits</b>, but this default can be overridden. See the OPTIONS, CONFIGURATION, and ENVIRONMENT sections below. If this ref does not exist, it will be quietly created when it is first needed to store a note.</p>
<p>A typical use of notes is to supplement a commit message without changing the commit itself. Notes can be shown by <b>git</b> <b>log</b> along with the original commit message. To distinguish these notes from the message stored in the commit object, the notes are indented like the message, after an unindented line saying &quot;Notes (<i>&lt;refname&gt;</i>):&quot; (or &quot;Notes:&quot; for <b>refs/notes/commits</b>).</p>
<p>Notes can also be added to patches prepared with <b>git</b> <b>format-patch</b> by using the <b>--notes</b> option. Such notes are added as a patch commentary after a three dash separator line.</p>
<p>To change which notes are shown by <b>git</b> <b>log</b>, see the <b>notes.displayRef</b> discussion in CONFIGURATION.</p>
<p>See the <b>notes.rewrite.</b><i>&lt;command&gt;</i> configuration for a way to carry notes across commands that rewrite commits.</p> <h2>SUBCOMMANDS</h2>
<p><b>list</b></p>
<p>List the notes object for a given object. If no object is given, show a list of all note objects and the objects they annotate (in the format &quot;<i>&lt;note-object&gt;</i> <i>&lt;annotated-object&gt;</i>&quot;). This is the default subcommand if no subcommand is given.</p>
<p><b>add</b></p>
<p>Add notes for a given object (defaults to <b>HEAD</b>). Abort if the object already has notes (use <b>-f</b> to overwrite existing notes). However, if you’re using <b>add</b> interactively (using an editor to supply the notes contents), then - instead of aborting - the existing notes will be opened in the editor (like the <b>edit</b> subcommand). If you specify multiple <b>-m</b> and <b>-F</b>, a blank line will be inserted between the messages. Use the <b>--separator</b> option to insert other delimiters. You can use <b>-e</b> to edit and fine-tune the message(s) supplied from <b>-m</b> and <b>-F</b> options interactively (using an editor) before adding the note.</p>
<p><b>copy</b></p>
<p>Copy the notes for the first object onto the second object (defaults to <b>HEAD</b>). Abort if the second object already has notes, or if the first object has none (use <b>-f</b> to overwrite existing notes to the second object). This subcommand is equivalent to: <b>git</b> <b>notes</b> <b>add</b> [<b>-f</b>] <b>-C</b> <b>$</b>(<b>git</b> <b>notes</b> <b>list</b> <i>&lt;from-object&gt;</i>) <i>&lt;to-object&gt;</i></p><p>In <b>--stdin</b> mode, take lines in the format</p>
 <pre>&lt;from-object&gt; SP &lt;to-object&gt; [ SP &lt;rest&gt; ] LF</pre> <p>on standard input, and copy the notes from each <i>&lt;from-object&gt;</i> to its corresponding <i>&lt;to-object&gt;</i>. (The optional <i>&lt;rest&gt;</i> is ignored so that the command can read the input given to the <b>post-rewrite</b> hook.)</p>
<p><b>--stdin</b> cannot be combined with object names given on the command line.</p> <p><b>append</b></p>
<p>Append new message(s) given by <b>-m</b> or <b>-F</b> options to an existing note, or add them as a new note if one does not exist, for the object (defaults to <b>HEAD</b>). When appending to an existing note, a blank line is added before each new message as an inter-paragraph separator. The separator can be customized with the <b>--separator</b> option. Edit the notes to be appended given by <b>-m</b> and <b>-F</b> options with <b>-e</b> interactively (using an editor) before appending the note.</p>
<p><b>edit</b></p>
<p>Edit the notes for a given object (defaults to <b>HEAD</b>).</p>
<p><b>show</b></p>
<p>Show the notes for a given object (defaults to <b>HEAD</b>).</p>
<p><b>merge</b></p>
<p>Merge the given notes ref into the current notes ref. This will try to merge the changes made by the given notes ref (called &quot;remote&quot;) since the merge-base (if any) into the current notes ref (called &quot;local&quot;).</p><p>If conflicts arise and a strategy for automatically resolving conflicting notes (see the &quot;NOTES MERGE STRATEGIES&quot; section) is not given, the <b>manual</b> resolver is used. This resolver checks out the conflicting notes in a special worktree (<b>.git/NOTES_MERGE_WORKTREE</b>), and instructs the user to manually resolve the conflicts there. When done, the user can either finalize the merge with <b>git</b> <b>notes</b> <b>merge</b> <b>--commit</b>, or abort the merge with <b>git</b> <b>notes</b> <b>merge</b> <b>--abort</b>.</p> <p><b>remove</b></p>
<p>Remove the notes for given objects (defaults to <b>HEAD</b>). When giving zero or one object from the command line, this is equivalent to specifying an empty note message to the <b>edit</b> subcommand.</p><p>In <b>--stdin</b> mode, also remove the object names given on standard input. In other words, <b>--stdin</b> can be combined with object names from the command line.</p> <p><b>prune</b></p>
<p>Remove all notes for non-existing/unreachable objects.</p>
<p><b>get-ref</b></p>
<p>Print the current notes ref. This provides an easy way to retrieve the current notes ref (e.g. from scripts).</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--force</b></p>
<p>When adding notes to an object that already has notes, overwrite the existing notes (instead of aborting).</p>
<p><b>-m</b> <i>&lt;msg&gt;</i>, <b>--message=</b><i>&lt;msg&gt;</i></p>
<p>Use the given note message (instead of prompting). If multiple <b>-m</b> options are given, their values are concatenated as separate paragraphs.</p>
<p><b>-F</b> <i>&lt;file&gt;</i>, <b>--file=</b><i>&lt;file&gt;</i></p>
<p>Take the note message from the given file. Use <b>-</b> to read the note message from the standard input.</p>
<p><b>-C</b> <i>&lt;object&gt;</i>, <b>--reuse-message=</b><i>&lt;object&gt;</i></p>
<p>Take the given blob object (for example, another note) as the note message. (Use <b>git</b> <b>notes</b> <b>copy</b> <i>&lt;object&gt;</i> instead to copy notes between objects.) Implies <b>--no-stripspace</b> since the default behavior is to copy the message verbatim.</p>
<p><b>-c</b> <i>&lt;object&gt;</i>, <b>--reedit-message=</b><i>&lt;object&gt;</i></p>
<p>Like <b>-C</b>, but with <b>-c</b> the editor is invoked, so that the user can further edit the note message.</p>
<p><b>--allow-empty</b></p>
<p>Allow an empty note object to be stored. The default behavior is to automatically remove empty notes.</p>
<p><b>--separator=</b><i>&lt;paragraph-break&gt;</i>, <b>--separator</b>, <b>--no-separator</b></p>
<p>Specify a string used as a custom inter-paragraph separator (a newline is added at the end as needed). If <b>--no-separator</b>, no separators will be added between paragraphs. Defaults to a blank line.</p>
<p><b>--stripspace</b>, <b>--no-stripspace</b></p>
<p>Clean up whitespace. Specifically (see <b><a href="/docs/linux/man/1-git-stripspace/">git-stripspace</a></b>(1)):</p>
<p>•remove trailing whitespace from all lines</p>

<p>•collapse multiple consecutive empty lines into one empty line</p>

<p>•remove empty lines from the beginning and end of the input</p>

<p>•add a missing <b>\n</b> to the last line if necessary.</p>
<p><b>--stripspace</b> is the default except for <b>-C</b>/<b>--reuse-message</b>. However, keep in mind that this depends on the order of similar options. For example, for <b>-C</b> <i>&lt;object&gt;</i> <b>-m</b><i>&lt;message&gt;</i>, <b>--stripspace</b> will be used because the default for <b>-m</b> overrides the previous <b>-C</b>. This is a known limitation that may be fixed in the future.</p> <p><b>--ref=</b><i>&lt;ref&gt;</i></p>
<p>Manipulate the notes tree in <i>&lt;ref&gt;</i>. This overrides <b>GIT_NOTES_REF</b> and the <b>core.notesRef</b> configuration. The ref specifies the full refname when it begins with <b>refs/notes/</b>; when it begins with <b>notes/</b>, <b>refs/</b> and otherwise <b>refs/notes/</b> is prefixed to form a full name of the ref.</p>
<p><b>--ignore-missing</b></p>
<p>Do not consider it an error to request removing notes from an object that does not have notes attached to it.</p>
<p><b>--stdin</b></p>
<p>Only valid for <b>remove</b> and <b>copy</b>. See the respective subcommands.</p>
<p><b>-n</b>, <b>--dry-run</b></p>
<p>Do not remove anything; just report the object names whose notes would be removed.</p>
<p><b>-s</b> <i>&lt;strategy&gt;</i>, <b>--strategy=</b><i>&lt;strategy&gt;</i></p>
<p>When merging notes, resolve notes conflicts using the given strategy. The following strategies are recognized: <b>manual</b> (default), <b>ours</b>, <b>theirs</b>, <b>union</b> and <b>cat_sort_uniq</b>. This option overrides the <b>notes.mergeStrategy</b> configuration setting. See the &quot;NOTES MERGE STRATEGIES&quot; section below for more information on each notes merge strategy.</p>
<p><b>--commit</b></p>
<p>Finalize an in-progress <b>git</b> <b>notes</b> <b>merge</b>. Use this option when you have resolved the conflicts that <b>git</b> <b>notes</b> <b>merge</b> stored in <b>.git/NOTES_MERGE_WORKTREE</b>. This amends the partial merge commit created by <b>git</b> <b>notes</b> <b>merge</b> (stored in <b>.git/NOTES_MERGE_PARTIAL</b>) by adding the notes in <b>.git/NOTES_MERGE_WORKTREE</b>. The notes ref stored in the <b>.git/NOTES_MERGE_REF</b> symref is updated to the resulting commit.</p>
<p><b>--abort</b></p>
<p>Abort/reset an in-progress <b>git</b> <b>notes</b> <b>merge</b>, i.e. a notes merge with conflicts. This simply removes all files related to the notes merge.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>When merging notes, operate quietly.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>When merging notes, be more verbose. When pruning notes, report all object names whose notes are removed.</p> <h2>DISCUSSION</h2>
<p>Commit notes are blobs containing extra information about an object (usually information to supplement a commit’s message). These blobs are taken from notes refs. A notes ref is usually a branch which contains &quot;files&quot; whose paths are the object names for the objects they describe, with some directory separators included for performance reasons [1].</p>
<p>Every notes change creates a new commit at the specified notes ref. You can therefore inspect the history of the notes by invoking, e.g., <b>git</b> <b>log</b> <b>-p</b> <b>notes/commits</b>. Currently the commit message only records which operation triggered the update, and the commit authorship is determined according to the usual rules (see <b><a href="/docs/linux/man/1-git-commit/">git-commit</a></b>(1)). These details may change in the future.</p>
<p>It is also permitted for a notes ref to point directly to a tree object, in which case the history of the notes can be read with <b>git</b> <b>log</b> <b>-p</b> <b>-g</b> <i>&lt;refname&gt;</i>.</p> <h2>NOTES MERGE STRATEGIES</h2>
<p>The default notes merge strategy is <b>manual</b>, which checks out conflicting notes in a special work tree for resolving notes conflicts (<b>.git/NOTES_MERGE_WORKTREE</b>), and instructs the user to resolve the conflicts in that work tree. When done, the user can either finalize the merge with <b>git</b> <b>notes</b> <b>merge</b> <b>--commit</b>, or abort the merge with <b>git</b> <b>notes</b> <b>merge</b> <b>--abort</b>.</p>
<p>Users may select an automated merge strategy from among the following using either <b>-s</b>/<b>--strategy</b> option or configuring <b>notes.mergeStrategy</b> accordingly:</p>
<p><b>ours</b> automatically resolves conflicting notes in favor of the local version (i.e. the current notes ref).</p>
<p><b>theirs</b> automatically resolves notes conflicts in favor of the remote version (i.e. the given notes ref being merged into the current notes ref).</p>
<p><b>union</b> automatically resolves notes conflicts by concatenating the local and remote versions.</p>
<p><b>cat_sort_uniq</b> is similar to <b>union</b>, but in addition to concatenating the local and remote versions, this strategy also sorts the resulting lines, and removes duplicate lines from the result. This is equivalent to applying the &quot;cat | sort | uniq&quot; shell pipeline to the local and remote versions. This strategy is useful if the notes follow a line-based format where one wants to avoid duplicated lines in the merge result. Note that if either the local or remote version contain duplicate lines prior to the merge, these will also be removed by this notes merge strategy.</p> <h2>EXAMPLES</h2>
<p>You can use notes to add annotations with information that was not available at the time a commit was written.</p>
 <pre>$ git notes add -m 'Tested-by: Johannes Sixt &lt;j6t@kdbg.org&gt;' 72a144e2
$ git show -s 72a144e
[...]
    Signed-off-by: Junio C Hamano &lt;gitster@pobox.com&gt;
Notes:
    Tested-by: Johannes Sixt &lt;j6t@kdbg.org&gt;</pre> 
<p>In principle, a note is a regular Git blob, and any kind of (non-)format is accepted. You can binary-safely create notes from arbitrary files using <b>git</b> <b>hash-object</b>:</p>
 <pre>$ cc *.c
$ blob=$(git hash-object -w a.out)
$ git notes --ref=built add --allow-empty -C &quot;$blob&quot; HEAD</pre> 
<p>(You cannot simply use <b>git</b> <b>notes</b> <b>--ref=built</b> <b>add</b> <b>-F</b> <b>a.out</b> <b>HEAD</b> because that is not binary-safe.) Of course, it doesn’t make much sense to display non-text-format notes with <b>git</b> <b>log</b>, so if you use such notes, you’ll probably need to write some special-purpose tools to do something useful with them.</p> <h2>CONFIGURATION</h2>
<p><b>core.notesRef</b></p>
<p>Notes ref to read and manipulate instead of <b>refs/notes/commits</b>. Must be an unabbreviated ref name. This setting can be overridden through the environment and command line.</p>
<p>Everything above this line in this section isn’t included from the <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1) documentation. The content that follows is the same as what’s found there:</p>
<p><b>notes.mergeStrategy</b></p>
<p>Which merge strategy to choose by default when resolving notes conflicts. Must be one of <b>manual</b>, <b>ours</b>, <b>theirs</b>, <b>union</b>, or <b>cat_sort_uniq</b>. Defaults to <b>manual</b>. See the &quot;NOTES MERGE STRATEGIES&quot; section of <b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1) for more information on each strategy.</p><p>This setting can be overridden by passing the <b>--strategy</b> option to <b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1).</p> <p><b>notes.</b><i>&lt;name&gt;</i><b>.mergeStrategy</b></p>
<p>Which merge strategy to choose when doing a notes merge into <b>refs/notes/</b><i>&lt;name&gt;</i>. This overrides the more general <b>notes.mergeStrategy</b>. See the &quot;NOTES MERGE STRATEGIES&quot; section in <b><a href="/docs/linux/man/1-git-notes/">git-notes</a></b>(1) for more information on the available strategies.</p>
<p><b>notes.displayRef</b></p>
<p>Which ref (or refs, if a glob or specified more than once), in addition to the default set by <b>core.notesRef</b> or <b>GIT_NOTES_REF</b>, to read notes from when showing commit messages with the <b>git</b> <b>log</b> family of commands.</p><p>This setting can be overridden with the <b>GIT_NOTES_DISPLAY_REF</b> environment variable, which must be a colon separated list of refs or globs.</p>
<p>A warning will be issued for refs that do not exist, but a glob that does not match any refs is silently ignored.</p>
<p>This setting can be disabled by the <b>--no-notes</b> option to the <b><a href="/docs/linux/man/1-git-log/">git-log</a></b>(1) family of commands, or by the <b>--notes=</b><i>&lt;ref&gt;</i> option accepted by those commands.</p>
<p>The effective value of <b>core.notesRef</b> (possibly overridden by <b>GIT_NOTES_REF</b>) is also implicitly added to the list of refs to be displayed.</p> <p><b>notes.rewrite.</b><i>&lt;command&gt;</i></p>
<p>When rewriting commits with <i>&lt;command&gt;</i> (currently <b>amend</b> or <b>rebase</b>), if this variable is <b>false</b>, git will not copy notes from the original to the rewritten commit. Defaults to <b>true</b>. See also <b>notes.rewriteRef</b> below.</p><p>This setting can be overridden with the <b>GIT_NOTES_REWRITE_REF</b> environment variable, which must be a colon separated list of refs or globs.</p> <p><b>notes.rewriteMode</b></p>
<p>When copying notes during a rewrite (see the <b>notes.rewrite.</b><i>&lt;command&gt;</i> option), determines what to do if the target commit already has a note. Must be one of <b>overwrite</b>, <b>concatenate</b>, <b>cat_sort_uniq</b>, or <b>ignore</b>. Defaults to <b>concatenate</b>.</p><p>This setting can be overridden with the <b>GIT_NOTES_REWRITE_MODE</b> environment variable.</p> <p><b>notes.rewriteRef</b></p>
<p>When copying notes during a rewrite, specifies the (fully qualified) ref whose notes should be copied. May be a glob, in which case notes in all matching refs will be copied. You may also specify this configuration several times.</p><p>Does not have a default value; you must configure this variable to enable note rewriting. Set it to <b>refs/notes/commits</b> to enable rewriting for the default commit notes.</p>
<p>Can be overridden with the <b>GIT_NOTES_REWRITE_REF</b> environment variable. See <b>notes.rewrite.</b><i>&lt;command&gt;</i> above for a further description of its format.</p> <h2>ENVIRONMENT</h2>
<p><b>GIT_NOTES_REF</b></p>
<p>Which ref to manipulate notes from, instead of <b>refs/notes/commits</b>. This overrides the <b>core.notesRef</b> setting.</p>
<p><b>GIT_NOTES_DISPLAY_REF</b></p>
<p>Colon-delimited list of refs or globs indicating which refs, in addition to the default from <b>core.notesRef</b> or <b>GIT_NOTES_REF</b>, to read notes from when showing commit messages. This overrides the <b>notes.displayRef</b> setting.</p><p>A warning will be issued for refs that do not exist, but a glob that does not match any refs is silently ignored.</p> <p><b>GIT_NOTES_REWRITE_MODE</b></p>
<p>When copying notes during a rewrite, what to do if the target commit already has a note. Must be one of <b>overwrite</b>, <b>concatenate</b>, <b>cat_sort_uniq</b>, or <b>ignore</b>. This overrides the <b>core.rewriteMode</b> setting.</p>
<p><b>GIT_NOTES_REWRITE_REF</b></p>
<p>When rewriting commits, which notes to copy from the original to the rewritten commit. Must be a colon-delimited list of refs or globs.</p><p>If not set in the environment, the list of notes to copy depends on the <b>notes.rewrite.</b><i>&lt;command&gt;</i> and <b>notes.rewriteRef</b> settings.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Permitted pathnames have the form <i>bf</i><b>/</b><i>fe</i><b>/</b><i>30</i><b>/</b><i>...</i><b>/</b><i>680d5a...</i>: a sequence of directory names of two hexadecimal digits each followed by a filename with the rest of the object ID.  </dd>
</dl>
