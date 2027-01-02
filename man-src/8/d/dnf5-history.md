---
title: "dnf5-history(8)"
name: "dnf5-history"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-history/"
description: "dnf5-history – History Command"
---

<p>dnf5-history – History Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 history &lt;subcommand&gt; [options] [&lt;transaction-spec&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>history</b> command in <b>DNF5</b> allows the user to view what has happened in past transactions and offers several operations on these transactions, like undoing and redoing them. In order to use the transactions in these commands, it is assumed that they were committed while using the <b>history_record</b> configuration option.</p>
<p>For more information about <b>&lt;transaction-spec&gt;</b> see <b>dnf5-specs(7)</b>, Patterns specification.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>list</b></b></dt> 
<dd> <pre>List info about recorded transactions in the system.
If no <b>&lt;transaction-spec&gt;</b> is specified it uses all transactions.</pre>  </dd> 
<dt><b><b>info</b></b></dt> 
<dd> <pre>Print details about specific transactions.
If no <b>&lt;transaction-spec&gt;</b> is specified it uses the last transaction.</pre>  </dd> 
<dt><b><b>undo</b></b></dt> 
<dd> <pre>Revert all actions from the specified transaction.
Exactly one transaction must be specified by <b>&lt;transaction-spec&gt;</b>.</pre>  </dd> 
<dt><b><b>redo</b></b></dt> 
<dd> <pre>Repeat the specified transaction.
Automatically uses <b>--ignore-extras</b> and <b>--ignore-installed</b>.
Unlike the rest of history commands it overrides reasons for transaction packages that are already installed.
This command is useful to finish interrupted transactons.
Exactly one transaction must be specified by <b>&lt;transaction-spec&gt;</b>.</pre>  </dd> 
<dt><b><b>rollback</b></b></dt> 
<dd> <pre>Undo all transactions performed after the specified transaction.
Exactly one transaction must be specified by <b>&lt;transaction-spec&gt;</b>.</pre>  </dd> 
<dt><b><b>store</b></b></dt> 
<dd> <pre>Store the transaction into a directory.
If no <b>&lt;transaction-spec&gt;</b> is specified it uses the last transaction.</pre>  </dd>
</dl><h2>OPTIONS FOR LIST AND INFO</h2> <dl> 
<dt><b><b>--reverse</b></b></dt> 
<dd> <pre>Reverse the order of transactions in the output.</pre>  </dd> 
<dt><b><b>--contains-pkgs=PACKAGE_NAME,...</b></b></dt> 
<dd> <pre>Show only transactions containing packages with specified names.
This is a list option. Globs are supported.</pre>  </dd> 
<dt><b><b>--json</b></b></dt> 
<dd> <pre>Request JSON output format for machine-readable results.
Available for <b>list</b> and <b>info</b> subcommands only.</pre>  </dd>
</dl><h2>OPTIONS FOR UNDO, ROLLBACK AND REDO</h2> <dl> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages actions that are not possible perform.</pre>  </dd>
</dl><dl> 
<dt><b><b>--offline</b></b></dt> 
<dd> <pre>Store the transaction to be performed offline. See offline command, <b>dnf5-offline(8)</b>.</pre>  </dd>
</dl><dl> 
<dt><b><b>--transient</b></b></dt> 
<dd>Applicable only on bootc (bootable containers) systems. Perform transactions using a transient overlay which will be lost on the next reboot. See also the persistence configuration option.</dd> 
<dt><b><b>--store=PATH</b></b></dt> 
<dd> <pre>Store the current transaction in a directory at the specified <b>PATH</b> instead of running it.
The stored transaction can be performed by the replay command, <b>dnf5-replay(8)</b>.
Note that repository ids in the stored transaction are mangled to <b>@stored_transaction(repo_id)</b> this is required
because during replaying the stored repositories are recreated and they might collide with already present repositories
(this doesn't apply to the special @System repository).</pre>  </dd>
</dl><h2>OPTIONS FOR UNDO AND ROLLBACK</h2> <dl> 
<dt><b><b>--ignore-extras</b></b></dt> 
<dd> <pre>Don't consider extra packages pulled into the transaction as errors.
They will still be reported as warnings.</pre>  </dd> 
<dt><b><b>--ignore-installed</b></b></dt> 
<dd> <pre>Don't consider mismatches between installed and stored transaction packages as errors.
They will still be reported as warnings.
Using this option can result in an empty transaction.
For install actions skip already installed packages.
For upgrade actions skip groups or environments that are not installed.
For remove actions skip not installed packages/groups/environments.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 history list</b></b></dt> 
<dd> <pre>List all transactions, where the most recent transaction is printed first.</pre>  </dd> 
<dt><b><b>dnf5 history info 4</b></b></dt> 
<dd> <pre>Show detailed info about the fourth transaction.</pre>  </dd> 
<dt><b><b>dnf5 history info last</b></b></dt> 
<dd> <pre>Show detailed info about the last transaction.</pre>  </dd> 
<dt><b><b>dnf5 history info last-1</b></b></dt> 
<dd> <pre>Show detailed info about the second to last transaction.</pre>  </dd> 
<dt><b><b>dnf5 history list 4..8</b></b></dt> 
<dd> <pre>List transactions with id in 4 to 8 range.</pre>  </dd> 
<dt><b><b>dnf5 history undo last</b></b></dt> 
<dd> <pre>Undo the last transaction.</pre>  </dd> 
<dt><b><b>dnf5 history undo 4 --ignore-extras</b></b></dt> 
<dd> <pre>Undo the fourth transaction ignoring extra packages pulled into the reverting transaction.</pre>  </dd> 
<dt><b><b>dnf5 history list --json</b></b></dt> 
<dd> <pre>List all transactions in JSON format for programmatic processing.</pre>  </dd> 
<dt><b><b>dnf5 history info last --json</b></b></dt> 
<dd> <pre>Show detailed info about the last transaction in JSON format with complete package details.</pre>  </dd>
</dl><h2>JSON OUTPUT</h2> <dl> 
<dt>•</dt> 
<dd><b>dnf5 history list --json</b></dd>
</dl><p>The command returns a JSON array, each element describing one transaction. Each transaction object contains the following fields:</p> <ul> <li><b>id</b> (integer) - Transaction ID.</li> <li><b>command_line</b> (string) - Command line that initiated the transaction.</li> <li><b>start_time</b> (integer) - Transaction start time, UNIX time.</li> <li><b>end_time</b> (integer) - Transaction end time, UNIX time.</li> <li><b>user_id</b> (integer) - User ID who initiated the transaction.</li> <li><b>status</b> (string) - Transaction status, typically &quot;Ok&quot;.</li> <li><b>releasever</b> (string) - System release version when transaction occurred.</li> <li><b>altered_count</b> (integer) - Number of packages altered in the transaction.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd><b>dnf5 history info --json</b></dd>
</dl><p>The command returns a JSON array, each element describing one transaction. Each transaction object contains the following fields:</p> <ul> <li><b>id</b> (integer) - Transaction ID.</li> <li><b>start_time</b> (integer) - Transaction start time, UNIX time.</li> <li><b>end_time</b> (integer) - Transaction end time, UNIX time.</li> <li><b>rpmdb_version_begin</b> (string) - RPM database version before the transaction.</li> <li><b>rpmdb_version_end</b> (string) - RPM database version after the transaction.</li> <li><b>user_id</b> (integer) - User ID who initiated the transaction.</li> <li><b>user_name</b> (string) - User name and details who initiated the transaction.</li> <li><b>status</b> (string) - Transaction status, typically &quot;Ok&quot;.</li> <li><b>releasever</b> (string) - System release version when transaction occurred.</li> <li><b>description</b> (string) - Command line that initiated the transaction.</li> <li><b>comment</b> (string) - User comment for the transaction (usually empty).</li> <li><b>packages</b> (array) - List of packages altered in the transaction. Each package object contains:</li>
</ul>
 <ul> <li><b>nevra</b> (string) - Package name-epoch:version-release.architecture.</li> <li><b>action</b> (string) - Action performed (Install, Remove, Upgrade, etc.).</li> <li><b>reason</b> (string) - Reason for the action (User, Dependency, etc.).</li> <li><b>repository</b> (string) - Repository from which the package came.</li>
</ul>

<ul> <li><b>groups</b> (array) - List of package groups altered (only present if groups were modified).</li> <li><b>environments</b> (array) - List of package environments altered (only present if environments were modified).</li>
</ul>
<p>For empty results, both commands return <b>[]</b>.</p> <h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
