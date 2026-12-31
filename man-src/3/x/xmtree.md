---
title: "xmtree(3)"
name: "xmtree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmtree/"
description: "XmTree – The Tree widget class"
---

<p>XmTree – The Tree widget class</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/XTree.h&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Tree widget is a container that shows the relationship of its children in a graphical tree-like format. Each child of the Tree widget is a node in the Tree. The parent-child relationships between these nodes are completely distinct from the widget hierarch.. The hierarchy of nodes is created by specifying the tree &quot;parent&quot; of each node as a constraint resource. If a node's parent is NULL then it is assumed to be a root of the tree. Although each widget can only have one parent, the Tree widget supports adding more than one &quot;root&quot; node to a single Tree.</p>
<p>Note: the Tree widget assumes that is will be totally responsible for mapping and unmapping its children. Therefore no child of this widget should ever modify its mappedWhenManaged resource. If a child does modify this resource the behavior is undefined.</p> <h2>User Interaction</h2>
<p>Each node in the tree can be in four states: open, closed, always open, and hidden. The state of a node changes how it appears to the user and what actions are available to the user.</p>
<p>Open	This node will have an open folder shown to its left that may be selected by the user to close this node. When a node is open all of its children will be visible to the user.</p>

<p>Closed	This node will have a closed folder shown to its left that may be selected by the user to open this node. When a node is closed none of its children will be visible to the user.</p>

<p>Always Open	This node will have no folder button associated with it. All of its children will be visible to the user.</p>

<p>Hidden	This node will not be shown to the user and all of its children will appear and act exactly as if they were children of this node's parent. It will appear to the user as if this node does not exist.</p>
<p>To maintain consistency of the user interface we have found that it is bestto use the node state &quot;Always Open&quot; for nodes with no children. This way the user will only see a folder button next to a node that has children to display. A folder button associated with a node that has no children has no defined semantics.</p> <h2>Normal Resources</h2>
<table> <tr> <td>Name</td> <td>Class</td> <td>Type</td> <td>Initial Value</td> </tr> <tr> <td>connectStyle</td> <td>ConnectStyle</td> <td>unsigned char</td> <td>XmTreeDirect</td> </tr> <tr> <td>horizontalNodeSpace</td> <td>Dimension</td> <td>HorizontalDimension</td> <td>20</td> </tr> <tr> <td>verticalNodeSpace</td> <td>Dimension</td> <td>VerticalDimension</td> <td>2</td> </tr>
</table>
<p>All resource names begin with XmN and all resource class names begin with XmC.</p> <h2>connectStyle</h2>
<p>The style of the lines visually connecting parent nodes to children nodes. The valid styles are XmTreeDirect or XmTreeLadder.</p>  <h2>verticalNodeSpace</h2>
<p>The amount of space between each node in the tree and it nearest neighbor.</p>
<p>The following resources are inherited from the XmHierarchy widget:</p>

<table> <tr> <td>Name</td> <td>Class</td> <td>Type</td> <td>Initial Value</td> </tr> <tr> <td>autoClose</td> <td>AutoClose</td> <td>Boolean</td> <td>True</td> </tr> <tr> <td>closeFolderPixmap</td> <td>Pixmap</td> <td>Pixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> </tr> <tr> <td>horizontalMargin</td> <td>Dimension</td> <td>HorizontalDimension</td> <td>2</td> </tr> <tr> <td>openFolderPixmap</td> <td>Pixmap</td> <td>Pixmap</td> <td>XmUNSPECIFIED_PIXMAP</td> </tr> <tr> <td>refigureMode</td> <td>Boolean</td> <td>Boolean</td> <td>True</td> </tr> <tr> <td>verticalMargin</td> <td>Dimension</td> <td>VerticalDimension</td> <td>2</td> </tr>
</table>
<p>All resource names begin with XmN and all resource class names begin with XmC.</p> <h2>Constraint Resources</h2>
<table> <tr> <td>Name</td> <td>Class</td> <td>Type</td> <td>Initial Value</td> </tr> <tr> <td>openClosePadding</td> <td>OpenClosePadding</td> <td>Int</td> <td>0</td> </tr> <tr> <td>lineColor</td> <td>Foreground</td> <td>Pixel</td> <td>&lt;dynamic&gt;</td> </tr> <tr> <td>lineWidth</td> <td>LineWidth</td> <td>Dimension</td> <td>0</td> </tr>
</table>
<p>All resource names begin with XmN and all resource class names begin with XmC. openClosePadding</p>
<p>The number of pixels between the folder button and the node it is associated with.</p> <h2>lineColor</h2>
<p>The color of the line connecting a node to its parent. The default value for this resource is the foreground color of the Tree widget.</p> <h2>lineWidth</h2>
<p>The width of a connection line between a node and its parent</p>
<p>The following constraint resources are inherited from the XmHierarchy widget:</p>

<table> <tr> <td>Name</td> <td>Class</td> <td>Type</td> <td>Initial Value</td> </tr> <tr> <td>insertBefore</td> <td>InsertBefore</td> <td>Widget</td> <td>NULL</td> </tr> <tr> <td>nodeState</td> <td>NodeState</td> <td>XmHierarchyNodeState</td> <td>Open</td> </tr> <tr> <td>parentNode</td> <td>ParentNode</td> <td>Widget</td> <td>NULL</td> </tr>
</table>
<p>All resource names begin with XmN and all resource class names begin with XmC. Geometry Management:</p>
<p>The layout is performed by assigning each node a box that is just large enough to con- tain itself and all of its children. A recursive layout is then performed that centers each node vertically in its box and at the extreme left horizontally. The children's boxes are then placed to the right of the node separated by the horizontalNodeSpace from their parent, stacked above each other and separated by verticalNodeSpace. This process is repeated recursively for each child in the tree.</p>
<p>The preferred size of the entire tree will be just large enough to contain all nodes in the hierarchy. As the state of nodes change the tree will attempt to resize itself to con- tain its current configuration. If the tree is forced larger than the desired size the nodes will be centered vertically and flush to the left edge of the tree widget. If the tree is forced smaller, some nodes may be moved or drawn outside the end of the tree. For this reason it is usually desirable to put the tree into a Scrolled Window widget.</p> <h2>SEE ALSO</h2>
<p>XmColumn(3X)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1992 by Integrated Computer Solutions, Inc.</p>
