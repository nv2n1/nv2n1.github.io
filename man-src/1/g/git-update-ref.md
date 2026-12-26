---

title: "git-update-ref(1)"
name: "git-update-ref"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-update-ref/"
description: "git-update-ref – Update the object name stored in a ref safely"
---

<p>git-update-ref – Update the object name stored in a ref safely</p> <h2>SYNOPSIS</h2>
<pre><code>git update-ref [-m &lt;reason&gt;] [--no-deref] -d &lt;ref&gt; [&lt;old-oid&gt;]
git update-ref [-m &lt;reason&gt;] [--no-deref] [--create-reflog] &lt;ref&gt; &lt;new-oid&gt; [&lt;old-oid&gt;]
git update-ref [-m &lt;reason&gt;] [--no-deref] --stdin [-z] [--batch-updates]</code></pre><h2>DESCRIPTION</h2>
<p>Given two arguments, stores the &lt;new-oid&gt; in the &lt;ref&gt;, possibly dereferencing the symbolic refs. E.g. <b>git</b> <b>update-ref</b> <b>HEAD</b> <i>&lt;new-oid&gt;</i> updates the current branch head to the new object.</p>
<p>Given three arguments, stores the &lt;new-oid&gt; in the &lt;ref&gt;, possibly dereferencing the symbolic refs, after verifying that the current value of the &lt;ref&gt; matches &lt;old-oid&gt;. E.g. <b>git</b> <b>update-ref</b> <b>refs/heads/master</b> <i>&lt;new-oid&gt;</i> <i>&lt;old-oid&gt;</i> updates the master branch head to &lt;new-oid&gt; only if its current value is &lt;old-oid&gt;. You can specify 40 &quot;0&quot; or an empty string as &lt;old-oid&gt; to make sure that the ref you are creating does not exist.</p>
<p>The final arguments are object names; this command without any options does not support updating a symbolic ref to point to another ref (see <b><a href="/docs/linux/man/1-git-symbolic-ref/">git-symbolic-ref</a></b>(1)). But <b>git</b> <b>update-ref</b> <b>--stdin</b> does have the <b>symref-*</b> commands so that regular refs and symbolic refs can be committed in the same transaction.</p>
<p>If --no-deref is given, &lt;ref&gt; itself is overwritten, rather than the result of following the symbolic pointers.</p>
<p>With <b>-d</b>, it deletes the named &lt;ref&gt; after verifying that it still contains &lt;old-oid&gt;.</p>
<p>With <b>--stdin</b>, update-ref reads instructions from standard input and performs all modifications together. Specify commands of the form:</p>
 <pre>update SP &lt;ref&gt; SP &lt;new-oid&gt; [SP &lt;old-oid&gt;] LF
create SP &lt;ref&gt; SP &lt;new-oid&gt; LF
delete SP &lt;ref&gt; [SP &lt;old-oid&gt;] LF
verify SP &lt;ref&gt; [SP &lt;old-oid&gt;] LF
symref-update SP &lt;ref&gt; SP &lt;new-target&gt; [SP (ref SP &lt;old-target&gt; | oid SP &lt;old-oid&gt;)] LF
symref-create SP &lt;ref&gt; SP &lt;new-target&gt; LF
symref-delete SP &lt;ref&gt; [SP &lt;old-target&gt;] LF
symref-verify SP &lt;ref&gt; [SP &lt;old-target&gt;] LF
option SP &lt;opt&gt; LF
start LF
prepare LF
commit LF
abort LF</pre> <p>With <b>--create-reflog</b>, update-ref will create a reflog for each ref even if one would not ordinarily be created.</p>
<p>With <b>--batch-updates</b>, update-ref executes the updates in a batch but allows individual updates to fail due to invalid or incorrect user input, applying only the successful updates. However, system-related errors—such as I/O failures or memory issues—will result in a full failure of all batched updates. Any failed updates will be reported in the following format:</p>
 <pre>rejected SP (&lt;old-oid&gt; | &lt;old-target&gt;) SP (&lt;new-oid&gt; | &lt;new-target&gt;) SP &lt;rejection-reason&gt; LF</pre> <p>Quote fields containing whitespace as if they were strings in C source code; i.e., surrounded by double-quotes and with backslash escapes. Use 40 &quot;0&quot; characters or the empty string to specify a zero value. To specify a missing value, omit the value and its preceding SP entirely.</p>
<p>Alternatively, use <b>-z</b> to specify in NUL-terminated format, without quoting:</p>
 <pre>update SP &lt;ref&gt; NUL &lt;new-oid&gt; NUL [&lt;old-oid&gt;] NUL
create SP &lt;ref&gt; NUL &lt;new-oid&gt; NUL
delete SP &lt;ref&gt; NUL [&lt;old-oid&gt;] NUL
verify SP &lt;ref&gt; NUL [&lt;old-oid&gt;] NUL
symref-update SP &lt;ref&gt; NUL &lt;new-target&gt; [NUL (ref NUL &lt;old-target&gt; | oid NUL &lt;old-oid&gt;)] NUL
symref-create SP &lt;ref&gt; NUL &lt;new-target&gt; NUL
symref-delete SP &lt;ref&gt; [NUL &lt;old-target&gt;] NUL
symref-verify SP &lt;ref&gt; [NUL &lt;old-target&gt;] NUL
option SP &lt;opt&gt; NUL
start NUL
prepare NUL
commit NUL
abort NUL</pre> <p>In this format, use 40 &quot;0&quot; to specify a zero value, and use the empty string to specify a missing value.</p>
<p>In either format, values can be specified in any form that Git recognizes as an object name. Commands in any other format or a repeated &lt;ref&gt; produce an error. Command meanings are:</p>
<p>update</p>
<p>Set &lt;ref&gt; to &lt;new-oid&gt; after verifying &lt;old-oid&gt;, if given. Specify a zero &lt;new-oid&gt; to ensure the ref does not exist after the update and/or a zero &lt;old-oid&gt; to make sure the ref does not exist before the update.</p>
<p>create</p>
<p>Create &lt;ref&gt; with &lt;new-oid&gt; after verifying that it does not exist. The given &lt;new-oid&gt; may not be zero.</p>
<p>delete</p>
<p>Delete &lt;ref&gt; after verifying that it exists with &lt;old-oid&gt;, if given. If given, &lt;old-oid&gt; may not be zero.</p>
<p>symref-update</p>
<p>Set &lt;ref&gt; to &lt;new-target&gt; after verifying &lt;old-target&gt; or &lt;old-oid&gt;, if given. Specify a zero &lt;old-oid&gt; to ensure that the ref does not exist before the update.</p>
<p>verify</p>
<p>Verify &lt;ref&gt; against &lt;old-oid&gt; but do not change it. If &lt;old-oid&gt; is zero or missing, the ref must not exist.</p>
<p>symref-create</p>
<p>Create symbolic ref &lt;ref&gt; with &lt;new-target&gt; after verifying that it does not exist.</p>
<p>symref-delete</p>
<p>Delete &lt;ref&gt; after verifying that it exists with &lt;old-target&gt;, if given.</p>
<p>symref-verify</p>
<p>Verify symbolic &lt;ref&gt; against &lt;old-target&gt; but do not change it. If &lt;old-target&gt; is missing, the ref must not exist. Can only be used in <b>no-deref</b> mode.</p>
<p>option</p>
<p>Modify the behavior of the next command naming a &lt;ref&gt;. The only valid option is <b>no-deref</b> to avoid dereferencing a symbolic ref.</p>
<p>start</p>
<p>Start a transaction. In contrast to a non-transactional session, a transaction will automatically abort if the session ends without an explicit commit. This command may create a new empty transaction when the current one has been committed or aborted already.</p>
<p>prepare</p>
<p>Prepare to commit the transaction. This will create lock files for all queued reference updates. If one reference could not be locked, the transaction will be aborted.</p>
<p>commit</p>
<p>Commit all reference updates queued for the transaction, ending the transaction.</p>
<p>abort</p>
<p>Abort the transaction, releasing all locks if the transaction is in prepared state.</p>
<p>If all &lt;ref&gt;s can be locked with matching &lt;old-oid&gt;s simultaneously, all modifications are performed. Otherwise, no modifications are performed. Note that while each individual &lt;ref&gt; is updated or deleted atomically, a concurrent reader may still see a subset of the modifications.</p> <h2>LOGGING UPDATES</h2>
<p>If config parameter &quot;core.logAllRefUpdates&quot; is true and the ref is one under &quot;refs/heads/&quot;, &quot;refs/remotes/&quot;, &quot;refs/notes/&quot;, or a pseudoref like HEAD or ORIG_HEAD; or the file &quot;$GIT_DIR/logs/&lt;ref&gt;&quot; exists then <b>git</b> <b>update-ref</b> will append a line to the log file &quot;$GIT_DIR/logs/&lt;ref&gt;&quot; (dereferencing all symbolic refs before creating the log name) describing the change in ref value. Log lines are formatted as:</p>
 <pre>oldsha1 SP newsha1 SP committer LF</pre> <p>Where &quot;oldsha1&quot; is the 40 character hexadecimal value previously stored in &lt;ref&gt;, &quot;newsha1&quot; is the 40 character hexadecimal value of &lt;new-oid&gt; and &quot;committer&quot; is the committer’s name, email address and date in the standard Git committer ident format.</p>
<p>Optionally with -m:</p>
 <pre>oldsha1 SP newsha1 SP committer TAB message LF</pre> <p>Where all fields are as described above and &quot;message&quot; is the value supplied to the -m option.</p>
<p>An update will fail (without changing &lt;ref&gt;) if the current user is unable to create a new log file, append to the existing log file or does not have committer information available.</p> <h2>NOTES</h2>
<p>Symbolic refs were initially implemented using symbolic links. This is now deprecated since not all filesystems support symbolic links.</p>
<p>This command follows <b>real</b> symlinks only if they start with &quot;refs/&quot;: otherwise it will just try to read them and update them as a regular file (i.e. it will allow the filesystem to follow them, but will overwrite such a symlink to somewhere else with a regular filename).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-git-symbolic-ref/">git-symbolic-ref</a></b>(1)</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
