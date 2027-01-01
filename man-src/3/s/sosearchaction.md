---
title: "SoSearchAction(3)"
name: "sosearchaction"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sosearchaction/"
description: "SoSearchAction – searches for nodes in a scene graph"
---

<p>SoSearchAction – searches for nodes in a scene graph</p> <h2>INHERITS FROM</h2>
<p>SoAction &gt; SoSearchAction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Inventor/actions/SoSearchAction.h&gt;</code></pre><p>enum LookFor { SoSearchAction::NODE Search for a particular node (by pointer) SoSearchAction::TYPE Search for a particular type of node SoSearchAction::NAME Search for a node with a particular name }</p><p>enum Interest { SoSearchAction::FIRST Return only the first path found SoSearchAction::LAST Return only the last path found SoSearchAction::ALL Return all paths found }</p><p>Methods from class SoSearchAction:</p><pre><code>SoSearchAction()
void setNode(SoNode *n)
SoNode * getNode() const
void setType(SoType t, SbBool derivedIsOk = TRUE)
SoType getType(SbBool &amp;derivedIsOk) const
void setName(const SbName &amp;n)
const SbName &amp; getName() const
void setFind(int what)
int getFind()
void setInterest(Interest interest)
Interest getInterest() const
void setSearchingAll(SbBool flag)
SbBool isSearchingAll() const
SoPath * getPath() const
SoPathList &amp; getPaths()
void reset()</code></pre><p>Methods from class SoAction:</p><pre><code>virtual void apply(SoNode *node)
virtual void apply(SoPath *path)
virtual void apply(const SoPathList &amp;pathList, SbBool obeysRules = FALSE)
static SoType getClassTypeId()
virtual SoType getTypeId()
virtual SbBool isOfType(SoType type)
virtual void invalidateState()</code></pre><h2>DESCRIPTION</h2>
<p>This class is used to search scene graphs for specific nodes, nodes of a specific type, nodes with a specific name, or any combination of these. It can search for just the first or last node satisfying the criteria or for all such nodes. The actions return paths to each node found.</p>
<p>Note that by default nodekits do not search their children when a search action is applied. The man page for <b>SoBaseKit</b> discusses the methods <b>SoBaseKit::isSearchingChildren()</b> and <b>SoBaseKit::setSearchingChildren()</b>, which allow you to query and control this behavior.</p> <h2>METHODS</h2><p><b>	</b><b></b><b>SoSearchAction</b><b>()</b> <br/> <br/> Constructor.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setNode</b><b>(SoNode *n)</b> <br/> <br/> <b>SoNode *	</b><b></b><b>getNode</b><b>() const</b> <br/> <br/> Sets/returns the node to search for.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setType</b><b>(SoType t, SbBool derivedIsOk = TRUE)</b> <br/> <br/> <b>SoType	</b><b></b><b>getType</b><b>(SbBool &amp;derivedIsOk) const</b> <br/> <br/> Sets/returns the node type to search for. If <b>derivedIsOk</b> is TRUE, a node that is of a type that is derived from <b>t</b> will pass this search criterion.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setName</b><b>(const SbName &amp;n)</b> <br/> <br/> <b>const SbName &amp;	</b><b></b><b>getName</b><b>() const</b> <br/> <br/> Sets/returns the name of the node to search for.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setFind</b><b>(int what)</b> <br/> <br/> <b>int	</b><b></b><b>getFind</b><b>()</b> <br/> <br/> Sets/returns what to look for; <b>what</b> is a bitmask of <b>LookFor</b> enum values. Default is no flags at all. Note that setting a node, type, and/or name to search for activates the relevant flag, so you may never need to call this method directly.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setInterest</b><b>(Interest interest)</b> <br/> <br/> <b>Interest	</b><b></b><b>getInterest</b><b>() const</b> <br/> <br/> Sets/returns which paths to return. Default is FIRST.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>setSearchingAll</b><b>(SbBool flag)</b> <br/> <br/> <b>SbBool	</b><b></b><b>isSearchingAll</b><b>() const</b> <br/> <br/> Sets/returns whether searching uses regular traversal or whether it traverses every single node. For example, if this flag is FALSE, an <b>SoSwitch</b> node will traverse only the child or children it would normally traverse for an action. If the flag is TRUE, the switch would always traverse all of its children. The default is FALSE.</p>
<p> <br/> <br/> <b>SoPath *	</b><b></b><b>getPath</b><b>() const</b> <br/> <br/> Returns resulting path, or NULL if no path was found. This should be used if the interest is FIRST or LAST.</p>
<p> <br/> <br/> <b>SoPathList &amp;	</b><b></b><b>getPaths</b><b>()</b> <br/> <br/> Returns resulting path list. This should be used if the interest is ALL.</p>
<p> <br/> <br/> <b>void	</b><b></b><b>reset</b><b>()</b> <br/> <br/> Resets options back to default values; clears list of returned paths. This can be used to apply the action again with a different set of search criteria.</p>
 <h2>SEE ALSO</h2>
<p><b>SoPath, SoBaseKit</b></p>
