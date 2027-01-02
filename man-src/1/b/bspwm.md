---
title: "bspwm(1)"
name: "bspwm"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bspwm/"
description: "bspwm – Binary space partitioning window manager"
---

<p>bspwm – Binary space partitioning window manager</p> <h2>SYNOPSIS</h2>
<p>bspwm [-h|-v|-c CONFIG_PATH]</p><p>bspc --print-socket-path</p><p>bspc DOMAIN [SELECTOR] COMMANDS</p><p>bspc COMMAND [OPTIONS] [ARGUMENTS]</p><h2>DESCRIPTION</h2>
<p><b>bspwm</b> is a tiling window manager that represents windows as the leaves of a full binary tree.</p>
<p>It is controlled and configured via <b>bspc</b>.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Print the synopsis and exit.</p>
<p><b>-v</b></p>
<p>Print the version and exit.</p>
<p><b>-c</b> <i>CONFIG_PATH</i></p>
<p>Use the given configuration file.</p>
<p><b>--print-socket-path</b></p>
<p>Print the <b>bspwm</b> socket path and exit.</p> <h2>COMMON DEFINITIONS</h2> <pre>DIR         := north | west | south | east
CYCLE_DIR   := next | prev</pre> <h2>SELECTORS</h2>
<p>Selectors are used to select a target node, desktop, or monitor. A selector can either describe the target relatively or name it globally.</p>
<p>Selectors consist of an optional reference, a descriptor and any number of non-conflicting modifiers as follows:</p>
 <pre>[REFERENCE#]DESCRIPTOR(.MODIFIER)*</pre> <p>The relative targets are computed in relation to the given reference (the default reference value is <b>focused</b>).</p>
<p>An exclamation mark can be prepended to any modifier in order to reverse its meaning.</p>
<p>The following characters cannot be used in monitor or desktop names: <b>#</b>, <b>:</b>, <b>.</b>.</p>
<p>The special selector <b>%&lt;name&gt;</b> can be used to select a monitor or a desktop with an invalid name.</p> <h3>Node</h3>
<p>Select a node.</p>
 <pre>NODE_SEL := [NODE_SEL#](DIR|CYCLE_DIR|PATH|any|first_ancestor|last|newest|
                        older|newer|focused|pointed|biggest|smallest|
                        &lt;node_id&gt;)[.[!]focused][.[!]active][.[!]automatic][.[!]local]
                                  [.[!]leaf][.[!]window][.[!]STATE][.[!]FLAG][.[!]LAYER][.[!]SPLIT_TYPE]
                                  [.[!]same_class][.[!]descendant_of][.[!]ancestor_of]
STATE := tiled|pseudo_tiled|floating|fullscreen
FLAG := hidden|sticky|private|locked|marked|urgent
LAYER := below|normal|above
SPLIT_TYPE := horizontal|vertical
PATH := @[DESKTOP_SEL:][[/]JUMP](/JUMP)*
JUMP := first|1|second|2|brother|parent|DIR</pre> <p><b>Descriptors</b> <br/>
</p> <p><i>DIR</i></p>
<p>Selects the window in the given (spacial) direction relative to the reference node.</p>
<p><i>CYCLE_DIR</i></p>
<p>Selects the node in the given (cyclic) direction relative to the reference node within a depth-first in-order traversal of the tree.</p>
<p><i>PATH</i></p>
<p>Selects the node at the given path.</p>
<p>any</p>
<p>Selects the first node that matches the given selectors.</p>
<p>first_ancestor</p>
<p>Selects the first ancestor of the reference node that matches the given selectors.</p>
<p>last</p>
<p>Selects the previously focused node relative to the reference node.</p>
<p>newest</p>
<p>Selects the newest node in the history of the focused node.</p>
<p>older</p>
<p>Selects the node older than the reference node in the history.</p>
<p>newer</p>
<p>Selects the node newer than the reference node in the history.</p>
<p>focused</p>
<p>Selects the currently focused node.</p>
<p>pointed</p>
<p>Selects the leaf under the pointer.</p>
<p>biggest</p>
<p>Selects the biggest leaf.</p>
<p>smallest</p>
<p>Selects the smallest leaf.</p>
<p>&lt;node_id&gt;</p>
<p>Selects the node with the given ID.</p> <p><b>Path Jumps</b> <br/>
</p> <p>The initial node is the focused node (or the root if the path starts with <i>/</i>) of the reference desktop (or the selected desktop if the path has a <i>DESKTOP_SEL</i> prefix).</p>
<p>1|first</p>
<p>Jumps to the first child.</p>
<p>2|second</p>
<p>Jumps to the second child.</p>
<p>brother</p>
<p>Jumps to the brother node.</p>
<p>parent</p>
<p>Jumps to the parent node.</p>
<p><i>DIR</i></p>
<p>Jumps to the node holding the edge in the given direction.</p> <p><b>Modifiers</b> <br/>
</p> <p>[!]focused</p>
<p>Only consider the focused node.</p>
<p>[!]active</p>
<p>Only consider nodes that are the focused node of their desktop.</p>
<p>[!]automatic</p>
<p>Only consider nodes in automatic insertion mode. See also <b>--presel-dir</b> under <b>Node</b> in the <b>DOMAINS</b> section below.</p>
<p>[!]local</p>
<p>Only consider nodes in the reference desktop.</p>
<p>[!]leaf</p>
<p>Only consider leaf nodes.</p>
<p>[!]window</p>
<p>Only consider nodes that hold a window.</p>
<p>[!](tiled|pseudo_tiled|floating|fullscreen)</p>
<p>Only consider windows in the given state.</p>
<p>[!]same_class</p>
<p>Only consider windows that have the same class as the reference window.</p>
<p>[!]descendant_of</p>
<p>Only consider nodes that are descendants of the reference node.</p>
<p>[!]ancestor_of</p>
<p>Only consider nodes that are ancestors of the reference node.</p>
<p>[!](hidden|sticky|private|locked|marked|urgent)</p>
<p>Only consider windows that have the given flag set.</p>
<p>[!](below|normal|above)</p>
<p>Only consider windows in the given layer.</p>
<p>[!](horizontal|vertical)</p>
<p>Only consider nodes with the given split type.</p> <h3>Desktop</h3>
<p>Select a desktop.</p>
 <pre>DESKTOP_SEL := [DESKTOP_SEL#](CYCLE_DIR|any|last|newest|older|newer|
                              [MONITOR_SEL:](focused|^&lt;n&gt;)|
                              &lt;desktop_id&gt;|&lt;desktop_name&gt;)[.[!]focused][.[!]active]
                                                          [.[!]occupied][.[!]urgent][.[!]local]
                                                          [.[!]LAYOUT][.[!]user_LAYOUT]
LAYOUT := tiled|monocle</pre> <p><b>Descriptors</b> <br/>
</p> <p><i>CYCLE_DIR</i></p>
<p>Selects the desktop in the given direction relative to the reference desktop.</p>
<p>any</p>
<p>Selects the first desktop that matches the given selectors.</p>
<p>last</p>
<p>Selects the previously focused desktop relative to the reference desktop.</p>
<p>newest</p>
<p>Selects the newest desktop in the history of the focused desktops.</p>
<p>older</p>
<p>Selects the desktop older than the reference desktop in the history.</p>
<p>newer</p>
<p>Selects the desktop newer than the reference desktop in the history.</p>
<p>focused</p>
<p>Selects the currently focused desktop.</p>
<p>^&lt;n&gt;</p>
<p>Selects the nth desktop. If <b>MONITOR_SEL</b> is given, selects the nth desktop on the selected monitor.</p>
<p>&lt;desktop_id&gt;</p>
<p>Selects the desktop with the given ID.</p>
<p>&lt;desktop_name&gt;</p>
<p>Selects the desktop with the given name.</p> <p><b>Modifiers</b> <br/>
</p> <p>[!]focused</p>
<p>Only consider the focused desktop.</p>
<p>[!]active</p>
<p>Only consider desktops that are the focused desktop of their monitor.</p>
<p>[!]occupied</p>
<p>Only consider occupied desktops.</p>
<p>[!]urgent</p>
<p>Only consider urgent desktops.</p>
<p>[!]local</p>
<p>Only consider desktops inside the reference monitor.</p>
<p>[!](tiled|monocle)</p>
<p>Only consider desktops with the given layout.</p>
<p>[!](user_tiled|user_monocle)</p>
<p>Only consider desktops which have the given layout as userLayout.</p> <h3>Monitor</h3>
<p>Select a monitor.</p>
 <pre>MONITOR_SEL := [MONITOR_SEL#](DIR|CYCLE_DIR|any|last|newest|older|newer|
                              focused|pointed|primary|^&lt;n&gt;|
                              &lt;monitor_id&gt;|&lt;monitor_name&gt;)[.[!]focused][.[!]occupied]</pre> <p><b>Descriptors</b> <br/>
</p> <p><i>DIR</i></p>
<p>Selects the monitor in the given (spacial) direction relative to the reference monitor.</p>
<p><i>CYCLE_DIR</i></p>
<p>Selects the monitor in the given (cyclic) direction relative to the reference monitor.</p>
<p>any</p>
<p>Selects the first monitor that matches the given selectors.</p>
<p>last</p>
<p>Selects the previously focused monitor relative to the reference monitor.</p>
<p>newest</p>
<p>Selects the newest monitor in the history of the focused monitors.</p>
<p>older</p>
<p>Selects the monitor older than the reference monitor in the history.</p>
<p>newer</p>
<p>Selects the monitor newer than the reference monitor in the history.</p>
<p>focused</p>
<p>Selects the currently focused monitor.</p>
<p>pointed</p>
<p>Selects the monitor under the pointer.</p>
<p>primary</p>
<p>Selects the primary monitor.</p>
<p>^&lt;n&gt;</p>
<p>Selects the nth monitor.</p>
<p>&lt;monitor_id&gt;</p>
<p>Selects the monitor with the given ID.</p>
<p>&lt;monitor_name&gt;</p>
<p>Selects the monitor with the given name.</p> <p><b>Modifiers</b> <br/>
</p> <p>[!]focused</p>
<p>Only consider the focused monitor.</p>
<p>[!]occupied</p>
<p>Only consider monitors where the focused desktop is occupied.</p> <h2>WINDOW STATES</h2>
<p>tiled</p>
<p>Its size and position are determined by the window tree.</p>
<p>pseudo_tiled</p>
<p>A tiled window that automatically shrinks but doesn’t stretch beyond its floating size.</p>
<p>floating</p>
<p>Can be moved/resized freely. Although it doesn’t use any tiling space, it is still part of the window tree.</p>
<p>fullscreen</p>
<p>Fills its monitor rectangle and has no borders.</p> <h2>NODE FLAGS</h2>
<p>hidden</p>
<p>Is hidden and doesn’t occupy any tiling space.</p>
<p>sticky</p>
<p>Stays in the focused desktop of its monitor.</p>
<p>private</p>
<p>Tries to keep the same tiling position/size.</p>
<p>locked</p>
<p>Ignores the <b>node --close</b> message.</p>
<p>marked</p>
<p>Is marked (useful for deferred actions). A marked node becomes unmarked after being sent on a preselected node.</p>
<p>urgent</p>
<p>Has its urgency hint set. This flag is set externally.</p> <h2>STACKING LAYERS</h2>
<p>There’s three stacking layers: BELOW, NORMAL and ABOVE.</p>
<p>In each layer, the windows are orderered as follows: tiled &amp; pseudo-tiled &lt; floating &lt; fullscreen.</p> <h2>RECEPTACLES</h2>
<p>A leaf node that doesn’t hold any window is called a receptacle. When a node is inserted on a receptacle in automatic mode, it will replace the receptacle. A receptacle can be inserted on a node, preselected and killed. Receptacles can therefore be used to build a tree whose leaves are receptacles. Using the appropriate rules, one can then send windows on the leaves of this tree. This feature is used in <i>examples/receptacles</i> to store and recreate layouts.</p> <h2>DOMAINS</h2> <h3>Node</h3>
<p><b>General Syntax</b> <br/>
</p> <p>node [<i>NODE_SEL</i>] <i>COMMANDS</i></p>
<p>If <i>NODE_SEL</i> is omitted, <b>focused</b> is assumed.</p> <p><b>Commands</b> <br/>
</p> <p><b>-f</b>, <b>--focus</b> [<i>NODE_SEL</i>]</p>
<p>Focus the selected or given node.</p>
<p><b>-a</b>, <b>--activate</b> [<i>NODE_SEL</i>]</p>
<p>Activate the selected or given node.</p>
<p><b>-d</b>, <b>--to-desktop</b> <i>DESKTOP_SEL</i> [<b>--follow</b>]</p>
<p>Send the selected node to the given desktop. If <b>--follow</b> is passed, the focused node will stay focused.</p>
<p><b>-m</b>, <b>--to-monitor</b> <i>MONITOR_SEL</i> [<b>--follow</b>]</p>
<p>Send the selected node to the given monitor. If <b>--follow</b> is passed, the focused node will stay focused.</p>
<p><b>-n</b>, <b>--to-node</b> <i>NODE_SEL</i> [<b>--follow</b>]</p>
<p>Send the selected node on the given node. If <b>--follow</b> is passed, the focused node will stay focused.</p>
<p><b>-s</b>, <b>--swap</b> <i>NODE_SEL</i> [<b>--follow</b>]</p>
<p>Swap the selected node with the given node. If <b>--follow</b> is passed, the focused node will stay focused.</p>
<p><b>-p</b>, <b>--presel-dir</b> [~]<i>DIR</i>|cancel</p>
<p>Preselect the splitting area of the selected node (or cancel the preselection). If <b>~</b> is prepended to <i>DIR</i> and the current preselection direction matches <i>DIR</i>, then the argument is interpreted as <b>cancel</b>. A node with a preselected area is said to be in &quot;manual insertion mode&quot;.</p>
<p><b>-o</b>, <b>--presel-ratio</b> <i>RATIO</i></p>
<p>Set the splitting ratio of the preselection area.</p>
<p><b>-v</b>, <b>--move</b> <i>dx</i> <i>dy</i></p>
<p>Move the selected window by <i>dx</i> pixels horizontally and <i>dy</i> pixels vertically.</p>
<p><b>-z</b>, <b>--resize</b> top|left|bottom|right|top_left|top_right|bottom_right|bottom_left <i>dx</i> <i>dy</i></p>
<p>Resize the selected window by moving the given handle by <i>dx</i> pixels horizontally and <i>dy</i> pixels vertically.</p>
<p><b>-y</b>, <b>--type</b> <i>CYCLE_DIR</i>|horizontal|vertical</p>
<p>Set or cycle the splitting type of the selected node.</p>
<p><b>-r</b>, <b>--ratio</b> <i>RATIO</i>|(+|-)(<i>PIXELS</i>|<i>FRACTION</i>)</p>
<p>Set the splitting ratio of the selected node (0 &lt; <i>RATIO</i> &lt; 1).</p>
<p><b>-R</b>, <b>--rotate</b> <i>90|270|180</i></p>
<p>Rotate the tree rooted at the selected node.</p>
<p><b>-F</b>, <b>--flip</b> <i>horizontal|vertical</i></p>
<p>Flip the tree rooted at selected node.</p>
<p><b>-E</b>, <b>--equalize</b></p>
<p>Reset the split ratios of the tree rooted at the selected node to their default value.</p>
<p><b>-B</b>, <b>--balance</b></p>
<p>Adjust the split ratios of the tree rooted at the selected node so that all windows occupy the same area.</p>
<p><b>-C</b>, <b>--circulate</b> forward|backward</p>
<p>Circulate the windows of the tree rooted at the selected node.</p>
<p><b>-t</b>, <b>--state</b> ~|[~]<i>STATE</i></p>
<p>Set the state of the selected window. If <b>~</b> is present and the current state matches <i>STATE</i>, then the argument is interpreted as its last state. If the argument is just <b>~</b> with <i>STATE</i> omitted, then the state of the selected window is set to its last state.</p>
<p><b>-g</b>, <b>--flag</b> hidden|sticky|private|locked|marked[=on|off]</p>
<p>Set or toggle the given flag for the selected node.</p>
<p><b>-l</b>, <b>--layer</b> below|normal|above</p>
<p>Set the stacking layer of the selected window.</p>
<p><b>-i</b>, <b>--insert-receptacle</b></p>
<p>Insert a receptacle node at the selected node.</p>
<p><b>-c</b>, <b>--close</b></p>
<p>Close the windows rooted at the selected node.</p>
<p><b>-k</b>, <b>--kill</b></p>
<p>Kill the windows rooted at the selected node.</p> <h3>Desktop</h3>
<p><b>General Syntax</b> <br/>
</p> <p>desktop [<i>DESKTOP_SEL</i>] <i>COMMANDS</i></p>
<p>If <i>DESKTOP_SEL</i> is omitted, <b>focused</b> is assumed.</p> <p><b>COMMANDS</b> <br/>
</p> <p><b>-f</b>, <b>--focus</b> [<i>DESKTOP_SEL</i>]</p>
<p>Focus the selected or given desktop.</p>
<p><b>-a</b>, <b>--activate</b> [<i>DESKTOP_SEL</i>]</p>
<p>Activate the selected or given desktop.</p>
<p><b>-m</b>, <b>--to-monitor</b> <i>MONITOR_SEL</i> [<b>--follow</b>]</p>
<p>Send the selected desktop to the given monitor. If <b>--follow</b> is passed, the focused desktop will stay focused.</p>
<p><b>-s</b>, <b>--swap</b> <i>DESKTOP_SEL</i> [<b>--follow</b>]</p>
<p>Swap the selected desktop with the given desktop. If <b>--follow</b> is passed, the focused desktop will stay focused.</p>
<p><b>-l</b>, <b>--layout</b> <i>CYCLE_DIR</i>|monocle|tiled</p>
<p>Set or cycle the layout of the selected desktop.</p>
<p><b>-n</b>, <b>--rename</b> &lt;new_name&gt;</p>
<p>Rename the selected desktop.</p>
<p><b>-b</b>, <b>--bubble</b> <i>CYCLE_DIR</i></p>
<p>Bubble the selected desktop in the given direction.</p>
<p><b>-r</b>, <b>--remove</b></p>
<p>Remove the selected desktop.</p> <h3>Monitor</h3>
<p><b>General Syntax</b> <br/>
</p> <p>monitor [<i>MONITOR_SEL</i>] <i>COMMANDS</i></p>
<p>If <i>MONITOR_SEL</i> is omitted, <b>focused</b> is assumed.</p> <p><b>Commands</b> <br/>
</p> <p><b>-f</b>, <b>--focus</b> [<i>MONITOR_SEL</i>]</p>
<p>Focus the selected or given monitor.</p>
<p><b>-s</b>, <b>--swap</b> <i>MONITOR_SEL</i></p>
<p>Swap the selected monitor with the given monitor.</p>
<p><b>-a</b>, <b>--add-desktops</b> &lt;name&gt;...</p>
<p>Create desktops with the given names in the selected monitor.</p>
<p><b>-o</b>, <b>--reorder-desktops</b> &lt;name&gt;...</p>
<p>Reorder the desktops of the selected monitor to match the given order.</p>
<p><b>-d</b>, <b>--reset-desktops</b> &lt;name&gt;...</p>
<p>Rename, add or remove desktops depending on whether the number of given names is equal, superior or inferior to the number of existing desktops.</p>
<p><b>-g</b>, <b>--rectangle</b> WxH+X+Y</p>
<p>Set the rectangle of the selected monitor.</p>
<p><b>-n</b>, <b>--rename</b> &lt;new_name&gt;</p>
<p>Rename the selected monitor.</p>
<p><b>-r</b>, <b>--remove</b></p>
<p>Remove the selected monitor.</p> <h3>Query</h3>
<p><b>General Syntax</b> <br/>
</p> <p>query <i>COMMANDS</i> [<i>OPTIONS</i>]</p> <p><b>Commands</b> <br/>
</p> <p>The optional selectors are references.</p>
<p><b>-N</b>, <b>--nodes</b> [<i>NODE_SEL</i>]</p>
<p>List the IDs of the matching nodes.</p>
<p><b>-D</b>, <b>--desktops</b> [<i>DESKTOP_SEL</i>]</p>
<p>List the IDs (or names) of the matching desktops.</p>
<p><b>-M</b>, <b>--monitors</b> [<i>MONITOR_SEL</i>]</p>
<p>List the IDs (or names) of the matching monitors.</p>
<p><b>-T</b>, <b>--tree</b></p>
<p>Print a JSON representation of the matching item.</p> <p><b>Options</b> <br/>
</p> <p><b>-m</b>,<b>--monitor</b> [<i>MONITOR_SEL</i>|<i>MONITOR_MODIFIERS</i>], <b>-d</b>,<b>--desktop</b> [<i>DESKTOP_SEL</i>|<i>DESKTOP_MODIFIERS</i>], <b>-n</b>,<b>--node</b> [<i>NODE_SEL</i>|<i>NODE_MODIFIERS</i>]</p>
<p>Constrain matches to the selected monitors, desktops or nodes.</p>
<p><b>--names</b></p>
<p>Print names instead of IDs. Can only be used with <i>-M</i> and <i>-D</i>.</p> <h3>Wm</h3>
<p><b>General Syntax</b> <br/>
</p> <p>wm <i>COMMANDS</i></p> <p><b>Commands</b> <br/>
</p> <p><b>-d</b>, <b>--dump-state</b></p>
<p>Dump the current world state on standard output.</p>
<p><b>-l</b>, <b>--load-state</b> &lt;file_path&gt;</p>
<p>Load a world state from the given file. The path must be absolute.</p>
<p><b>-a</b>, <b>--add-monitor</b> &lt;name&gt; WxH+X+Y</p>
<p>Add a monitor for the given name and rectangle.</p>
<p><b>-O</b>, <b>--reorder-monitors</b> &lt;name&gt;...</p>
<p>Reorder the list of monitors to match the given order.</p>
<p><b>-o</b>, <b>--adopt-orphans</b></p>
<p>Manage all the unmanaged windows remaining from a previous session.</p>
<p><b>-h</b>, <b>--record-history</b> on|off</p>
<p>Enable or disable the recording of node focus history.</p>
<p><b>-g</b>, <b>--get-status</b></p>
<p>Print the current status information.</p>
<p><b>-r</b>, <b>--restart</b></p>
<p>Restart the window manager</p> <h3>Rule</h3>
<p><b>General Syntax</b> <br/>
</p> <p>rule <i>COMMANDS</i></p> <p><b>Commands</b> <br/>
</p> <p><b>-a</b>, <b>--add</b> (&lt;class_name&gt;|*)[:(&lt;instance_name&gt;|*)[:(&lt;name&gt;|*)]] [<b>-o</b>|<b>--one-shot</b>] [monitor=MONITOR_SEL|desktop=DESKTOP_SEL|node=NODE_SEL] [state=STATE] [layer=LAYER] [honor_size_hints=(true|false|tiled|floating)] [split_dir=DIR] [split_ratio=RATIO] [(hidden|sticky|private|locked|marked|center|follow|manage|focus|border)=(on|off)] [rectangle=WxH+X+Y]</p>
<p>Create a new rule. Colons in the <i>instance_name</i>, <i>class_name</i>, or <i>name</i> fields can be escaped with a backslash.</p>
<p><b>-r</b>, <b>--remove</b> ^&lt;n&gt;|head|tail|(&lt;class_name&gt;|*)[:(&lt;instance_name&gt;|*)[:(&lt;name&gt;|*)]]...</p>
<p>Remove the given rules.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>List the rules.</p> <h3>Config</h3>
<p><b>General Syntax</b> <br/>
</p> <p>config [-m <i>MONITOR_SEL</i>|-d <i>DESKTOP_SEL</i>|-n <i>NODE_SEL</i>] &lt;setting&gt; [&lt;value&gt;]</p>
<p>Get or set the value of &lt;setting&gt;.</p> <h3>Subscribe</h3>
<p><b>General Syntax</b> <br/>
</p> <p>subscribe [<i>OPTIONS</i>] (all|report|monitor|desktop|node|...)*</p>
<p>Continuously print events. See the <b>EVENTS</b> section for the description of each event.</p> <p><b>Options</b> <br/>
</p> <p><b>-f</b>, <b>--fifo</b></p>
<p>Print a path to a FIFO from which events can be read and return.</p>
<p><b>-c</b>, <b>--count</b> <i>COUNT</i></p>
<p>Stop the corresponding <b>bspc</b> process after having received <i>COUNT</i> events.</p> <h3>Quit</h3>
<p><b>General Syntax</b> <br/>
</p> <p>quit [&lt;status&gt;]</p>
<p>Quit with an optional exit status.</p> <h2>EXIT CODES</h2>
<p>If the server can’t handle a message, <b>bspc</b> will return with a non-zero exit code.</p> <h2>SETTINGS</h2>
<p>Colors are in the form <i>#RRGGBB</i>, booleans are <i>true</i>, <i>on</i>, <i>false</i> or <i>off</i>.</p>
<p>All the boolean settings are <i>false</i> by default unless stated otherwise.</p> <h3>Global Settings</h3>
<p><i>normal_border_color</i></p>
<p>Color of the border of an unfocused window.</p>
<p><i>active_border_color</i></p>
<p>Color of the border of a focused window of an unfocused monitor.</p>
<p><i>focused_border_color</i></p>
<p>Color of the border of a focused window of a focused monitor.</p>
<p><i>presel_feedback_color</i></p>
<p>Color of the <b>node --presel-{dir,ratio}</b> message feedback area.</p>
<p><i>split_ratio</i></p>
<p>Default split ratio.</p>
<p><i>status_prefix</i></p>
<p>Prefix prepended to each of the status lines.</p>
<p><i>external_rules_command</i></p>
<p>Absolute path to the command used to retrieve rule consequences. The command will receive the following arguments: window ID, class name, instance name, and intermediate consequences. The output of that command must have the following format: <b>key1=value1 key2=value2 ...</b> (the valid key/value pairs are given in the description of the <i>rule</i> command).</p>
<p><i>automatic_scheme</i></p>
<p>The insertion scheme used when the insertion point is in automatic mode. Accept the following values: <b>longest_side</b>, <b>alternate</b>, <b>spiral</b>.</p>
<p><i>initial_polarity</i></p>
<p>On which child should a new window be attached when adding a window on a single window tree in automatic mode. Accept the following values: <b>first_child</b>, <b>second_child</b>.</p>
<p><i>directional_focus_tightness</i></p>
<p>The tightness of the algorithm used to decide whether a window is on the <i>DIR</i> side of another window. Accept the following values: <b>high</b>, <b>low</b>.</p>
<p><i>removal_adjustment</i></p>
<p>Adjust the brother when unlinking a node from the tree in accordance with the automatic insertion scheme.</p>
<p><i>presel_feedback</i></p>
<p>Draw the preselection feedback area. Defaults to <i>true</i>.</p>
<p><i>borderless_monocle</i></p>
<p>Remove borders of tiled windows for the <b>monocle</b> desktop layout.</p>
<p><i>gapless_monocle</i></p>
<p>Remove gaps of tiled windows for the <b>monocle</b> desktop layout.</p>
<p><i>top_monocle_padding</i>, <i>right_monocle_padding</i>, <i>bottom_monocle_padding</i>, <i>left_monocle_padding</i></p>
<p>Padding space added at the sides of the screen for the <b>monocle</b> desktop layout.</p>
<p><i>single_monocle</i></p>
<p>Set the desktop layout to <b>monocle</b> if there’s only one tiled window in the tree.</p>
<p><i>borderless_singleton</i></p>
<p>Remove borders of the only window on the only monitor regardless its layout.</p>
<p><i>pointer_motion_interval</i></p>
<p>The minimum interval, in milliseconds, between two motion notify events.</p>
<p><i>pointer_modifier</i></p>
<p>Keyboard modifier used for moving or resizing windows. Accept the following values: <b>shift</b>, <b>control</b>, <b>lock</b>, <b>mod1</b>, <b>mod2</b>, <b>mod3</b>, <b>mod4</b>, <b>mod5</b>.</p>
<p><i>pointer_action1</i>, <i>pointer_action2</i>, <i>pointer_action3</i></p>
<p>Action performed when pressing <i>pointer_modifier</i> + <i>button&lt;n&gt;</i>. Accept the following values: <b>move</b>, <b>resize_side</b>, <b>resize_corner</b>, <b>focus</b>, <b>none</b>.</p>
<p><i>click_to_focus</i></p>
<p>Button used for focusing a window (or a monitor). The possible values are: <b>button1</b>, <b>button2</b>, <b>button3</b>, <b>any</b>, <b>none</b>. Defaults to <b>button1</b>.</p>
<p><i>swallow_first_click</i></p>
<p>Don’t replay the click that makes a window focused if <i>click_to_focus</i> isn’t <b>none</b>.</p>
<p><i>focus_follows_pointer</i></p>
<p>Focus the window under the pointer.</p>
<p><i>pointer_follows_focus</i></p>
<p>When focusing a window, put the pointer at its center.</p>
<p><i>pointer_follows_monitor</i></p>
<p>When focusing a monitor, put the pointer at its center.</p>
<p><i>mapping_events_count</i></p>
<p>Handle the next <b>mapping_events_count</b> mapping notify events. A negative value implies that every event needs to be handled.</p>
<p><i>ignore_ewmh_focus</i></p>
<p>Ignore EWMH focus requests coming from applications.</p>
<p><i>ignore_ewmh_fullscreen</i></p>
<p>Block the fullscreen state transitions that originate from an EWMH request. The possible values are: <b>none</b>, <b>all</b>, or a comma separated list of the following values: <b>enter</b>, <b>exit</b>.</p>
<p><i>ignore_ewmh_struts</i></p>
<p>Ignore strut hinting from clients requesting to reserve space (i.e. task bars).</p>
<p><i>center_pseudo_tiled</i></p>
<p>Center pseudo tiled windows into their tiling rectangles. Defaults to <i>true</i>.</p>
<p><i>remove_disabled_monitors</i></p>
<p>Consider disabled monitors as disconnected.</p>
<p><i>remove_unplugged_monitors</i></p>
<p>Remove unplugged monitors.</p>
<p><i>merge_overlapping_monitors</i></p>
<p>Merge overlapping monitors (the bigger remains).</p> <h3>Monitor and Desktop Settings</h3>
<p><i>top_padding</i>, <i>right_padding</i>, <i>bottom_padding</i>, <i>left_padding</i></p>
<p>Padding space added at the sides of the monitor or desktop.</p> <h3>Desktop Settings</h3>
<p><i>window_gap</i></p>
<p>Size of the gap that separates windows.</p> <h3>Node Settings</h3>
<p><i>border_width</i></p>
<p>Window border width.</p>
<p><i>honor_size_hints</i></p>
<p>If <i>true</i>, apply ICCCM window size hints to all windows. If <i>floating</i>, only apply them to floating and pseudo tiled windows. If <i>tiled</i>, only apply them to tiled windows. If <i>false</i>, don’t apply them. Defaults to <i>false</i>.</p> <h2>POINTER BINDINGS</h2>
<p><i>click_to_focus</i></p>
<p>Focus the window (or the monitor) under the pointer if the value isn’t <b>none</b>.</p>
<p><i>pointer_modifier</i> + <i>button1</i></p>
<p>Move the window under the pointer.</p>
<p><i>pointer_modifier</i> + <i>button2</i></p>
<p>Resize the window under the pointer by dragging the nearest side.</p>
<p><i>pointer_modifier</i> + <i>button3</i></p>
<p>Resize the window under the pointer by dragging the nearest corner.</p>
<p>The behavior of <i>pointer_modifier</i> + <i>button&lt;n&gt;</i> can be modified through the <i>pointer_action&lt;n&gt;</i> setting.</p> <h2>EVENTS</h2>
<p><i>report</i></p>
<p>See the next section for the description of the format.</p>
<p><i>monitor_add &lt;monitor_id&gt; &lt;monitor_name&gt; &lt;monitor_geometry&gt;</i></p>
<p>A monitor is added.</p>
<p><i>monitor_rename &lt;monitor_id&gt; &lt;old_name&gt; &lt;new_name&gt;</i></p>
<p>A monitor is renamed.</p>
<p><i>monitor_remove &lt;monitor_id&gt;</i></p>
<p>A monitor is removed.</p>
<p><i>monitor_swap &lt;src_monitor_id&gt; &lt;dst_monitor_id&gt;</i></p>
<p>A monitor is swapped.</p>
<p><i>monitor_focus &lt;monitor_id&gt;</i></p>
<p>A monitor is focused.</p>
<p><i>monitor_geometry &lt;monitor_id&gt; &lt;monitor_geometry&gt;</i></p>
<p>The geometry of a monitor changed.</p>
<p><i>desktop_add &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;desktop_name&gt;</i></p>
<p>A desktop is added.</p>
<p><i>desktop_rename &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;old_name&gt; &lt;new_name&gt;</i></p>
<p>A desktop is renamed.</p>
<p><i>desktop_remove &lt;monitor_id&gt; &lt;desktop_id&gt;</i></p>
<p>A desktop is removed.</p>
<p><i>desktop_swap &lt;src_monitor_id&gt; &lt;src_desktop_id&gt; &lt;dst_monitor_id&gt; &lt;dst_desktop_id&gt;</i></p>
<p>A desktop is swapped.</p>
<p><i>desktop_transfer &lt;src_monitor_id&gt; &lt;src_desktop_id&gt; &lt;dst_monitor_id&gt;</i></p>
<p>A desktop is transferred.</p>
<p><i>desktop_focus &lt;monitor_id&gt; &lt;desktop_id&gt;</i></p>
<p>A desktop is focused.</p>
<p><i>desktop_activate &lt;monitor_id&gt; &lt;desktop_id&gt;</i></p>
<p>A desktop is activated.</p>
<p><i>desktop_layout &lt;monitor_id&gt; &lt;desktop_id&gt; tiled|monocle</i></p>
<p>The layout of a desktop changed.</p>
<p><i>node_add &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;ip_id&gt; &lt;node_id&gt;</i></p>
<p>A node is added.</p>
<p><i>node_remove &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;node_id&gt;</i></p>
<p>A node is removed.</p>
<p><i>node_swap &lt;src_monitor_id&gt; &lt;src_desktop_id&gt; &lt;src_node_id&gt; &lt;dst_monitor_id&gt; &lt;dst_desktop_id&gt; &lt;dst_node_id&gt;</i></p>
<p>A node is swapped.</p>
<p><i>node_transfer &lt;src_monitor_id&gt; &lt;src_desktop_id&gt; &lt;src_node_id&gt; &lt;dst_monitor_id&gt; &lt;dst_desktop_id&gt; &lt;dst_node_id&gt;</i></p>
<p>A node is transferred.</p>
<p><i>node_focus &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;node_id&gt;</i></p>
<p>A node is focused.</p>
<p><i>node_activate &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;node_id&gt;</i></p>
<p>A node is activated.</p>
<p><i>node_presel &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;node_id&gt; (dir DIR|ratio RATIO|cancel)</i></p>
<p>A node is preselected.</p>
<p><i>node_stack &lt;node_id_1&gt; below|above &lt;node_id_2&gt;</i></p>
<p>A node is stacked below or above another node.</p>
<p><i>node_geometry &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;node_id&gt; &lt;node_geometry&gt;</i></p>
<p>The geometry of a window changed.</p>
<p><i>node_state &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;node_id&gt; tiled|pseudo_tiled|floating|fullscreen on|off</i></p>
<p>The state of a window changed.</p>
<p><i>node_flag &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;node_id&gt; hidden|sticky|private|locked|marked|urgent on|off</i></p>
<p>One of the flags of a node changed.</p>
<p><i>node_layer &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;node_id&gt; below|normal|above</i></p>
<p>The layer of a window changed.</p>
<p><i>pointer_action &lt;monitor_id&gt; &lt;desktop_id&gt; &lt;node_id&gt; move|resize_corner|resize_side begin|end</i></p>
<p>A pointer action occurred.</p>
<p>Please note that <b>bspwm</b> initializes monitors before it reads messages on its socket, therefore the initial monitor events can’t be received.</p> <h2>REPORT FORMAT</h2>
<p>Each report event message is composed of items separated by colons.</p>
<p>Each item has the form <i>&lt;type&gt;&lt;value&gt;</i> where <i>&lt;type&gt;</i> is the first character of the item.</p>
<p><i>M&lt;monitor_name&gt;</i></p>
<p>Focused monitor.</p>
<p><i>m&lt;monitor_name&gt;</i></p>
<p>Unfocused monitor.</p>
<p><i>O&lt;desktop_name&gt;</i></p>
<p>Occupied focused desktop.</p>
<p><i>o&lt;desktop_name&gt;</i></p>
<p>Occupied unfocused desktop.</p>
<p><i>F&lt;desktop_name&gt;</i></p>
<p>Free focused desktop.</p>
<p><i>f&lt;desktop_name&gt;</i></p>
<p>Free unfocused desktop.</p>
<p><i>U&lt;desktop_name&gt;</i></p>
<p>Urgent focused desktop.</p>
<p><i>u&lt;desktop_name&gt;</i></p>
<p>Urgent unfocused desktop.</p>
<p><i>L(T|M)</i></p>
<p>Layout of the focused desktop of a monitor.</p>
<p><i>T(T|P|F|=|@)</i></p>
<p>State of the focused node of a focused desktop.</p>
<p><i>G(S?P?L?M?)</i></p>
<p>Active flags of the focused node of a focused desktop.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p><i>BSPWM_SOCKET</i></p>
<p>The path of the socket used for the communication between <b>bspc</b> and <b>bspwm</b>. If it isn’t defined, then the following path is used: <i>/tmp/bspwm&lt;host_name&gt;_&lt;display_number&gt;_&lt;screen_number&gt;-socket</i>.</p> <h2>CONTRIBUTORS</h2>
<p>•Steven Allen &lt;steven at stebalien.com&gt;</p>

<p>•Thomas Adam &lt;thomas at xteddy.org&gt;</p>

<p>•Ivan Kanakarakis &lt;ivan.kanak at gmail.com&gt;</p> <h2>AUTHOR</h2>
<p>Bastien Dejean &lt;nihilhill at gmail.com&gt;</p>
