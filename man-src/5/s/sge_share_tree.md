---
title: "sge_share_tree(5)"
name: "sge_share_tree"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sge_share_tree/"
description: "share_tree – Grid Engine share tree file format"
---

<p>share_tree – Grid Engine share tree file format</p> <h2>DESCRIPTION</h2>
<p>The share tree defines the long-term resource entitlements of users/projects and of a hierarchy of arbitrary groups thereof. Note that it is normally necessary to maintain users explicitly to use a share tree, rather than use automatic creation and (specifically) destruction, or at least set <b>auto_user_delete_time</b> to 0; see <i><a href="/docs/linux/man/5-user/">user</a></i>(5).</p>
<p>The current share tree can be displayed via the <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1) <b>-sstree</b> or <b>-sst</b> options. The output follows the <i>share_tree</i> format description. A share tree can be created and an existing one can be modified via the <b>-astree</b> and <b>-mstree</b> options to <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1). The <b>-sst</b> option shows a formatted share tree (tree view). Individual share tree nodes can be created, modified, deleted, or shown via the <b>-astnode</b>, <b>-dstnode</b>, <b>-mstnode</b>, and <b>-sstnode</b> options to <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1).</p>
<p>Note, Grid Engine allows backslashes (\) be used to escape newline characters. The backslash and the newline are replaced with a space character before any interpretation.</p> <h2>FORMAT</h2>
<p>The format of a share tree file is defined as follows:</p>
<ul> <li>A new node starts with the attribute <b>id</b>, an equal sign and the numeric identification number of the node. Further attributes of that node follow until another <b>id</b> keyword is encountered.</li> <li>The attribute <b>type</b> defines whether a sharetree node references a user (type=0), or a project (type=1).</li> <li>The attribute <b>childnodes</b> contains a comma-separated list of child nodes to this node.</li> <li>The parameter <b>name</b> refers to an arbitrary name for the node, or to a corresponding user (see <i><a href="/docs/linux/man/5-user/">user</a></i>(5)) or project (see <i><a href="/docs/linux/man/5-project/">project</a></i>(5)) if the node is a leaf node of the share tree. The name of the root node of the tree is &quot;Root&quot; by convention.</li> <li>The parameter <b>shares</b> defines the share of the node among the nodes with the same parent node.</li> <li>A user leaf node named 'default' can be defined as a descendant of a <i><a href="/docs/linux/man/5-project/">project</a></i>(5) node in the share tree. The default node defines the number of shares for users who are running in the project, but who do not have a user node defined under the project. The default user node is a convenient way of specifying a single node for all users which should receive an equal share of the project resources. The default node may be specified by itself or with other <i><a href="/docs/linux/man/5-user/">user</a></i>(5) nodes at the same level below a project. All users, whether explicitly specified as a user node or those which map to the 'default' user node, must have a corresponding <i><a href="/docs/linux/man/5-user/">user</a></i>(5) object defined in order to get shares. Do not configure a <i><a href="/docs/linux/man/5-user/">user</a></i>(5) object named 'default'.  </li>
</ul> <h2>EXAMPLES</h2>
<p>Jobs of projects P1 and P2 get 50 shares, all other jobs get 10 shares.</p>

<pre>id=0
name=Root
type=0
shares=1
childnodes=1,2,3
id=1
name=P1
type=1
shares=50
childnodes=NONE
id=2
name=P2
type=1
shares=50
childnodes=NONE
id=3
name=default
type=0
shares=10
childnodes=NONE</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1), <i><a href="/docs/linux/man/1-qconf/">qconf</a></i>(1), <i><a href="/docs/linux/man/1-qmon/">qmon</a></i>(1), <i><a href="/docs/linux/man/1-sge_share_mon/">sge_share_mon</a></i>(1), <i><a href="/docs/linux/man/5-project/">project</a></i>(5), <i><a href="/docs/linux/man/5-user/">user</a></i>(5).</p> <h2>COPYRIGHT</h2>
<p>See <i><a href="/docs/linux/man/1-sge_intro/">sge_intro</a></i>(1) for a full statement of rights and permissions.</p>
