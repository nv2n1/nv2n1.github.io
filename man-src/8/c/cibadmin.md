---
title: "cibadmin(8)"
name: "cibadmin"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cibadmin/"
description: "Pacemaker – Part of the Pacemaker cluster resource manager"
---

<p>Pacemaker – Part of the Pacemaker cluster resource manager</p> <h2>SYNOPSIS</h2>
<pre><code>cibadmin &lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>query and edit the Pacemaker configuration</p> <h2>OPTIONS</h2> <h3>Help Options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-commands</b></dt> 
<dd>Show command help</dd> 
<dt><b>--help-data</b></dt> 
<dd>Show data help</dd> 
<dt><b>--help-additional</b></dt> 
<dd>Show additional options</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-u</b>, <b>--upgrade</b></dt> 
<dd>Upgrade the configuration to the latest syntax</dd> 
<dt><b>-Q</b>, <b>--query</b></dt> 
<dd>Query the contents of the CIB</dd> 
<dt><b>-E</b>, <b>--erase</b></dt> 
<dd>Erase the contents of the whole CIB</dd> 
<dt><b>-B</b>, <b>--bump</b></dt> 
<dd>Increase the CIB's epoch value by 1</dd> 
<dt><b>-C</b>, <b>--create</b></dt> 
<dd>Create an object in the CIB (will fail if object already exists)</dd> 
<dt><b>-M</b>, <b>--modify</b></dt> 
<dd>Find object somewhere in CIB's XML tree and update it (fails if object does not exist unless <b>-c</b> is also specified)</dd> 
<dt><b>-P</b>, <b>--patch</b></dt> 
<dd>Supply an update in the form of an XML diff (see <a href="/docs/linux/man/8-crm_diff/">crm_diff</a>(8))</dd> 
<dt><b>-R</b>, <b>--replace</b></dt> 
<dd>Recursively replace an object in the CIB</dd> 
<dt><b>-D</b>, <b>--delete</b></dt> 
<dd>Delete first object matching supplied criteria (for example, &lt;op id=&quot;rsc1_op1&quot; name=&quot;monitor&quot;/&gt;). The XML element name and all attributes must match in order for the element to be deleted.</dd> 
<dt><b>-d</b>, <b>--delete-all</b></dt> 
<dd>When used with <b>--xpath</b>, remove all matching objects in the configuration instead of just the first one</dd> 
<dt><b>-a</b>, <b>--empty</b>=<i>[schema]</i></dt> 
<dd>Output an empty CIB. Accepts an optional schema name argument to use as the validate-with value. If no schema is given, the latest will be used.</dd> 
<dt><b>-5</b>, <b>--md5-sum</b></dt> 
<dd>Calculate the on-disk CIB digest</dd> 
<dt><b>-6</b>, <b>--md5-sum-versioned</b></dt> 
<dd>Calculate an on-the-wire versioned CIB digest</dd>
</dl> <h3>Data:</h3>
<dl> 
<dt><b>-X</b>, <b>--xml-text</b>=<i>value</i></dt> 
<dd>Retrieve XML from the supplied string</dd> 
<dt><b>-x</b>, <b>--xml-file</b>=<i>value</i></dt> 
<dd>Retrieve XML from the named file</dd> 
<dt><b>-p</b>, <b>--xml-pipe</b></dt> 
<dd>Retrieve XML from stdin</dd>
</dl> <h3>Additional Options:</h3>
<dl> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force the action to be performed</dd> 
<dt><b>-t</b>, <b>--timeout</b>=<i>value</i></dt> 
<dd>Time (in seconds) to wait before declaring the operation failed</dd> 
<dt><b>-U</b>, <b>--user</b>=<i>value</i></dt> 
<dd>Run the command with permissions of the named user (valid only for the root and hacluster accounts)</dd> 
<dt><b>-o</b>, <b>--scope</b>=<i>value</i></dt> 
<dd>Limit scope of operation to specific section of CIB Valid values: configuration, nodes, resources, constraints, crm_config, rsc_defaults,</dd> 
<dt>op_defaults, acls, fencing-topology, tags, alerts, status</dt> 
<dd>If both <b>--scope</b>/-o and <b>--xpath</b>/-a are specified, the last one to appear takes effect</dd> 
<dt><b>-A</b>, <b>--xpath</b>=<i>value</i></dt> 
<dd>A valid XPath to use instead of <b>--scope</b>/-o If both <b>--scope</b>/-o and <b>--xpath</b>/-a are specified, the last one to appear takes effect</dd> 
<dt><b>-e</b>, <b>--node-path</b></dt> 
<dd>When performing XPath queries, return paths of any matches found (for example, &quot;/cib/configuration/resources/clone[@id='dummy-clone']/primitive[@id='dummy']&quot;)</dd> 
<dt><b>-S</b>, <b>--show-access</b>=<i>[value]</i></dt> 
<dd>Whether to use syntax highlighting for ACLs (with <b>-Q</b>/--query and <b>-U</b>/--user) Allowed values: 'color' (default for terminal), 'text' (plain text, default for non-terminal),</dd> 
<dt>'namespace', or 'auto' (use default value)</dt> 
<dd>Default value: 'auto'</dd> 
<dt><b>--score</b></dt> 
<dd>Treat new attribute values as atomic score updates where possible (with <b>--modify</b>/-M). This currently happens by default and cannot be disabled, but this default behavior is deprecated and will be removed in a future release. Set this flag if this behavior is desired. This option takes effect when updating XML attributes. For an attribute named &quot;name&quot;, if the new value is &quot;name++&quot; or &quot;name+=X&quot; for some score X, the new value is set as follows: If attribute &quot;name&quot; is not already set to some value in the element being updated, the new value is set as a literal string. If the new value is &quot;name++&quot;, then the attribute is set to its existing value (parsed as a score) plus 1. If the new value is &quot;name+=X&quot; for some score X, then the attribute is set to its existing value plus X, where the existing value and X are parsed and added as scores. Scores are integer values capped at INFINITY and <b>-INFINITY</b>. Refer to Pacemaker Explained for more details on scores, including how they are parsed and added.</dd> 
<dt><b>-c</b>, <b>--allow-create</b></dt> 
<dd>(Advanced) Allow target of <b>--modify</b>/-M to be created if it does not exist</dd> 
<dt><b>-n</b>, <b>--no-children</b></dt> 
<dd>(Advanced) When querying an object, do not include its children in the result</dd> 
<dt><b>-N</b>, <b>--node</b>=<i>value</i></dt> 
<dd>(Advanced) Send command to the specified host</dd>
</dl> <h3>Application Options:</h3>
<dl> 
<dt>-$, <b>--version</b></dt> 
<dd>Display software version and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Increase debug output (may be specified multiple times)</dd>
</dl> <h2>EXAMPLES</h2>
<p>Query the configuration:</p>
<dl> 
 
<dd># cibadmin --query</dd>
</dl>
<p>Query just the cluster options configuration:</p>
<dl> 
 
<dd># cibadmin --query --scope crm_config</dd>
</dl>
<p>Query all 'target-role' settings:</p>
<dl> 
 
<dd># cibadmin --query --xpath &quot;//nvpair[@name='target-role']&quot;</dd>
</dl>
<p>Remove all 'is-managed' settings:</p>
<dl> 
 
<dd># cibadmin --delete-all --xpath &quot;//nvpair[@name='is-managed']&quot;</dd>
</dl>
<p>Remove the resource named 'old':</p>
<dl> 
 
<dd># cibadmin --delete --xml-text '&lt;primitive id=&quot;old&quot;/&gt;'</dd>
</dl>
<p>Remove all resources from the configuration:</p>
<dl> 
 
<dd># cibadmin --replace --scope resources --xml-text '&lt;resources/&gt;'</dd>
</dl>
<p>Replace complete configuration with contents of $HOME/pacemaker.xml:</p>
<dl> 
 
<dd># cibadmin --replace --xml-file $HOME/pacemaker.xml</dd>
</dl>
<p>Replace constraints section of configuration with contents of $HOME/constraints.xml:</p>
<dl> 
 
<dd># cibadmin --replace --scope constraints --xml-file $HOME/constraints.xml</dd>
</dl>
<p>Increase configuration version to prevent old configurations from being loaded accidentally:</p>
<dl> 
 
<dd># cibadmin --modify --score --xml-text '&lt;cib admin_epoch=&quot;admin_epoch++&quot;/&gt;'</dd>
</dl>
<p>Edit the configuration with your favorite $EDITOR:</p>
<dl> 
 
<dd># cibadmin --query &gt; $HOME/local.xml</dd> 
 
<dd># $EDITOR $HOME/local.xml</dd> 
 
<dd># cibadmin --replace --xml-file $HOME/local.xml</dd>
</dl>
<p>Assuming terminal, render configuration in color (green for writable, blue for readable, red for denied) to visualize permissions for user tony:</p>
<dl> 
 
<dd># cibadmin --show-access=color --query --user tony | less -r</dd>
</dl> <h3>SEE ALSO:</h3>
<dl> 
 
<dd>crm(8), <a href="/docs/linux/man/8-pcs/">pcs</a>(8), <a href="/docs/linux/man/8-crm_shadow/">crm_shadow</a>(8), <a href="/docs/linux/man/8-crm_diff/">crm_diff</a>(8)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Andrew Beekhof and the Pacemaker project contributors</p>
