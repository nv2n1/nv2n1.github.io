---
title: "herbstluftwm(1)"
name: "herbstluftwm"
section: "1"
letter: "h"
url: "/docs/linux/man/1-herbstluftwm/"
description: "herbstluftwm – a manual tiling window manager for X"
---

<p>herbstluftwm – a manual tiling window manager for X</p> <h2>SYNOPSIS</h2>
<pre><code>herbstluftwm [OPTION ...]</code></pre><h2>DESCRIPTION</h2>
<p>Starts the <b>herbstluftwm</b> window manager on <i>DISPLAY</i>. It also listens for calls from <b>herbstclient</b>(1) and executes them. The list of available <b>COMMANDS</b> is listed below.</p>
<p><i>OPTION</i> can be:</p>
<p><b>-v</b>, <b>--version</b></p>
<p>print version and exit</p>
<p><b>-h</b>, <b>--help</b></p>
<p>print a short help and exit</p>
<p><b>-c</b>, <b>--autostart</b> <i>PATH</i></p>
<p>use <i>PATH</i> as autostart file instead of the one in <i>$XDG_CONFIG_HOME</i></p>
<p><b>--replace</b></p>
<p>Replace existing window manager.</p>
<p><b>-l</b>, <b>--locked</b></p>
<p>Initially set the monitors_locked setting to 1</p>
<p><b>--exit-on-xerror</b></p>
<p>Make herbstluftwm exit whenever xlib reports an error. This may only be activated for automated testing and never for actual sessions.</p>
<p><b>--no-transparency</b></p>
<p>Disable true transparency.</p>
<p><b>--no-tag-import</b></p>
<p>Do not preserve the tags (virtual desktops) from a previous running window manager.</p>
<p><b>--verbose</b></p>
<p>print verbose information to stderr. This can be switched at run-time by the <i>verbose</i> setting.</p>
<p>This manual documents the scripting and configuration interface. For a more verbose introduction see <b>herbstluftwm-tutorial</b>(7).</p> <h2>TILING ALGORITHM</h2>
<p>The basic tiling concept is that the layout is represented by a binary tree. On startup you see one big frame across the entire screen. A frame fulfills exactly one of the following conditions:</p>

<p>1.Frame contains windows:</p><p>It shows some clients and arranges them. The available layout algorithms are:</p>

<p>•<i>vertical</i> - clients are placed below each other</p>

<p>•<i>horizontal</i> - clients are placed next to each other</p>

<p>•<i>max</i> - all clients are maximized in this frame</p>

<p>•<i>grid</i> - clients are arranged in an almost quadratic grid</p> 
<p>2.Frame is split into subframes:</p><p>It is split into exactly two <b>subframes</b> in a configurable <i>fraction</i> either in a vertical or horizontal way. So it produces two <b>frames</b> which fulfill the same conditions (new frames always are about to contain <b>windows</b>). If you split a frame that already contains windows, the windows are inherited by the first new child frame.</p> <p>If a new window appears, it is put in the currently focused frame. Only the leaves of the frame tree can be focused.</p>
<p>A frame can be removed, it is then merged with its neighbour frame. Due to the layout structure of a binary tree, each frame (i.e. node in binary tree) has exactly one neighbour.</p>
<p>The analogy to a binary tree is explained the best way with a small example: On startup you have a simple binary tree, with one frame that can contain clients:</p>
 <pre>C</pre> <p>When splitting it (e.g. with the command <i>split vertical 0.5</i>) you will get this:</p>
 <pre>  V
 / \
C   C</pre> <p>You also can split the left frame horizontally and you will get:</p>
 <pre>    V
   / \
  H   C
 / \
C   C</pre> <p>If you change the focus to the client on the right and remove this frame, it will be merged with the left subtree and you will get:</p>
 <pre>  H
 / \
C   C</pre> <p>The <i>layout</i> command prints the current layout of all tags as a tree.</p> <h2>FRAME INDEX</h2>
<p>The exact position of a frame in the layout tree may be described by its <b>index</b> which is just a string of characters. The lookup algorithm starts at the root frame and interprets the <b>index</b> string character by character as follows:</p>

<p>•<b>0</b>: select the first subtree</p>

<p>•<b>1</b>: select the second subtree</p>

<p>•<b>.</b>: select the subtree having the focus</p>

<p>•<b>/</b>: select the subtree not having the focus</p>

<p>•<b>@</b>: select the frame having the focus. In contrast to <b>.</b>, this passes multiple layers all down to the focused leaf of the frame tree.</p>

<p>•<b>p</b>: select the parent tree</p>

<p>•<b>e</b>: finds a suitable empty frame: if the focused frame is not empty, this selects the closest frame that is empty (in any subtree)</p>
<p>For example:</p>

<p>•An empty string refers to the root frame</p>

<p>•<b>00</b> refers to the first subtree of the first subtree of the root frame.</p>

<p>•<b>1e</b> refers to the first empty frame in the second subtree.</p>

<p>•<b>/@</b> refers to the focused frame within the unfocused &quot;half&quot; of the frame tree</p>

<p>•<b>@p/</b> refers to the sibling of the focused frame</p> <h2>TAGS</h2>
<p>Tags are very similar to workspaces, virtual desktops or window groups. Each tag has one layout. There is a list of tags. You can add or remove tags dynamically.</p> <h2>MONITORS</h2>
<p>Monitors in <b>herbstluftwm</b> are totally independent of the actual physical screens. This means you can for example split your screen in two virtual monitors to view two tags at once on a big screen.</p>
<p>Each monitor displays exactly one tag on a specified rectangle on the screen.</p>
<p>Each monitor may have a name, which can be set via <b>add_monitor</b> and <b>rename_monitor</b>. It can be unset with the <b>rename_monitor</b> command. A monitor name is an arbitrary non-empty string which must not start with <b>+</b>, <b>-</b> or any digit.</p>
<p>A monitor can be referenced in different ways:</p>

<p>•by its absolute index as listed in the <b>list_monitors</b> command.</p>

<p>•by its relative index: a <b>+</b> or <b>-</b> followed by a delta, e.g.: +3</p>

<p>•by its relative position to the focused monitor. <b>-l</b> denotes the monitor left of the focused monitor, <b>-r</b> right of, <b>-u</b> above of, and <b>-d</b> below of, respectively.</p>

<p>•by &quot;&quot; (an empty string) which represents the current monitor.</p>

<p>•by its name.</p> <h2>COMMANDS</h2>
<p><b>herbstluftwm</b> is controlled by internal commands, which can be executed via <b>herbstclient</b>(1) or via keybindings.</p>
<p>quit</p>
<p>Quits herbstluftwm.</p>
<p>reload</p>
<p>Executes the autostart file.</p>
<p>version</p>
<p>Prints the version of the running herbstluftwm instance.</p>
<p>echo [<i>ARGS</i> ...]</p>
<p>Prints all given <i>ARGS</i> separated by a single space and a newline afterwards.</p>
<p>true</p>
<p>Ignores all arguments and always returns success, i.e. 0.</p>
<p>false</p>
<p>Ignores all arguments and always returns failure, i.e. 1.</p>
<p>help [<i>OBJECT</i>|<i>ATTRIBUTE</i>]</p>
<p>Print help on a given object or attribute. For example:</p>
<p>•help clients.focus</p>

<p>•help monitors</p>

<p>•help types.color</p> <p>list_commands</p>
<p>Lists all available commands.</p>
<p>list_monitors</p>
<p>List currently configured monitors with their index, area (as rectangle), name (if named) and currently viewed tag.</p>
<p>list_rules</p>
<p>Lists all active rules. Each line consists of all the parameters the rule was called with, plus its label, separated by tabs.</p>
<p>list_keybinds</p>
<p>Lists all bound keys with their associated command. Each line consists of one key combination and the command with its parameters separated by tabs.</p>

<p><br/>
<b>Warning</b></p><p>Tabs within command parameters are not escaped!</p>
 <p>list_clients [<b>--tag=</b><i>TAG</i>|<b>--monitor=</b><i>MONITOR</i>] [<b>--frame=</b><i>FRAME_PATH</i>|<b>--floating</b>|<b>--tiling</b>] [<b>--title</b>]</p>
<p>Lists the window ids of all clients on the given <i>TAG</i> or <i>MONITOR</i> (or the current if unspecified). In addition to that, one can restrict to clients in a specific frame (<b>--frame=</b>) or to tiled or floated clients. The output is one line per client; if <b>--title</b> is given, then in addition to every client’s window id, its window title is printed in the same line.</p>
<p>lock</p>
<p>Increases the <i>monitors_locked</i> setting. Use this if you want to do multiple window actions at once (i.e. without repainting between the single steps). See also: <b>unlock</b></p>
<p>unlock</p>
<p>Decreases the <i>monitors_locked</i> setting. If <i>monitors_locked</i> is changed to 0, then all monitors are repainted again. See also: <b>lock</b></p>
<p>keybind <i>KEY</i> <i>COMMAND</i> [<i>ARGS ...</i>]</p>
<p>Adds a key binding. If there is already a binding for this <i>KEY</i>, it will be overwritten. When <i>KEY</i> is pressed, the internal <i>COMMAND</i> (with its <i>ARGS</i>) is executed. A key binding is a (possibly empty) list of modifiers (Mod1, Mod2, Mod3, Mod4, Mod5, Alt, Super, Control/Ctrl, Shift) and one key (see keysymdef.h for a list of keys). Modifiers and the key are concatenated with <i>-</i> or <i>+</i> as separator. If <i>KEY</i> is prefixed with <i>Release-</i> then the keybinding is only active during the corresponding key release event: that is, in order to run the key binding for <i>Release-Mod1-Shift-p</i> one needs to first press <i>Mod1-Shift-p</i> and then release <i>p</i>. Examples:</p>
<p>•keybind Mod4+Ctrl+q quit</p>

<p>•keybind Mod4-Shift-d attr clients.focus.decorated toggle</p>

<p>•keybind Mod1-Shift-space cycle_layout -1</p>

<p>•<b>keybind Release-Mod4-Shift-p spawn scrot</b> takes a screenshot when the <b>p</b> is released while Mod4 and Shift are still pressed.</p> <p>keyunbind <i>KEY</i>|<b>-F</b>|<b>--all</b></p>
<p>Removes the key binding for <i>KEY</i>. The syntax for <i>KEY</i> is defined in <b>keybind</b>. If <b>-F</b> or <b>--all</b> is given, then all key bindings will be removed.</p>
<p>mousebind <i>BUTTON</i> <i>ACTION</i> [<i>COMMAND</i> ...]</p>
<p>Adds a mouse binding for the floating mode. When <i>BUTTON</i> is pressed, the specified <i>ACTION</i> will be performed. <i>BUTTON</i> has a similar syntax to the <i>KEY</i> argument of keybind: It consists of a list of modifiers (separated by <i>-</i> or <i>+</i>, valid modifiers are listed in the description of <i>keybind</i>) and exactly one button name:</p>
<p>•<b>B1</b> or <b>Button1</b></p>

<p>•<b>B2</b> or <b>Button2</b></p>

<p>•<b>B3</b> or <b>Button3</b></p>

<p>•<b>B4</b> or <b>Button4</b></p>

<p>•<b>B5</b> or <b>Button5</b></p> 
<p><i>ACTION</i> must be one of the following actions:</p>
<p>•<b>move</b>: Moves the window by dragging the cursor.</p>

<p>•<b>resize</b>: Resizes the window by dragging a corner.</p>

<p>•<b>zoom</b>: Resizes the window into all four directions while keeping the center of the window constant.</p>

<p>•<b>call</b>: Only calls the specified <i>COMMAND</i> while <b>client.dragged</b> links to the client on which the <i>BUTTON</i> has been performed.</p> 
<p>While an <i>ACTION</i> is performed, <b>client.dragged</b> is the client which is dragged. E.g.:</p>
<p>•<b>mousebind Mod1-Button3 zoom</b></p>

<p>•<b>mousebind Mod1-B4 call substitute WID clients.dragged.winid spawn transset-df --inc -i WID 0.05</b></p>

<p>•<b>mousebind Mod1-B5 call substitute WID clients.dragged.winid spawn transset-df --dec -i WID -m 0.2 0.05</b></p> <p>drag <i>WINID</i> <i>ACTION</i></p>
<p>Starts dragging the specified client window <i>WINID</i> with the specified <i>ACTION</i> (see <i>mousebind</i>). E.g. <b>drag '' resize</b> starts resizing the focused window.</p>
<p>mouseunbind</p>
<p>Removes all mouse bindings.</p>
<p>spawn <i>EXECUTABLE</i> [<i>ARGS ...</i>]</p>
<p>Spawns an <i>EXECUTABLE</i> with its <i>ARGS</i>. For details see <i>man 3 execvp</i>. Example:</p>
<p>•spawn xterm -e man 3 execvp</p> <p>wmexec [<i>WINDOWMANAGER</i> [<i>ARGS ...</i>]]</p>
<p>Executes the <i>WINDOWMANAGER</i> with its <i>ARGS</i>. This is useful to switch the window manager in the running session without restarting the session. If no or an invalid <i>WINDOWMANAGER</i> is given, then herbstluftwm is restarted. For details see <i>man 3 execvp</i>. Example:</p>
<p>•wmexec openbox</p> <p>chain <i>SEPARATOR</i> [<i>COMMANDS</i> ...]</p>
<p>chain expects a <i>SEPARATOR</i> and a list of <i>COMMANDS</i> with arguments. The commands have to be separated by the specified <i>SEPARATOR</i>. The <i>SEPARATOR</i> can by any word and only is recognized as the separator between commands if it exactly matches <i>SEPARATOR</i>. &quot;chain&quot; outputs the appended outputs of all commands and returns the exit code of the last executed command. Examples are:</p>
<p>•Create a tag called &quot;foo&quot; and directly use it:</p><p>chain , add foo , use foo</p> 
<p>•Rotate the layout clockwise:</p><p>chain .-. lock .-. rotate .-. rotate .-. rotate .-. unlock</p> 
<p>Counterexamples are:</p>
<p>•This will only create a tag called &quot;foo,&quot;:</p><p>chain , add foo, use foo</p> 
<p>•Separator &quot;.&quot; defined, but &quot;,&quot; is used:</p><p>chain . add foo , use foo</p> <p>and <i>SEPARATOR</i> [<i>COMMANDS</i> ...]</p>
<p>&quot;and&quot; behaves like the chain command but only executes the specified <i>COMMANDS</i> while the commands return the exit code 0.</p>
<p>or <i>SEPARATOR</i> [<i>COMMANDS</i> ...]</p>
<p>&quot;or&quot; behaves like the chain command but only executes the specified <i>COMMANDS</i> until one command returns the exit code 0.</p>
<p>! <i>COMMAND</i></p>
<p>&quot;!&quot; executes the provided command, but inverts its return value. If the provided command returns a nonzero, &quot;!&quot; returns a 0, if the command returns a zero, &quot;!&quot; returns a 1.</p>
<p>try <i>COMMAND</i></p>
<p>&quot;try&quot; executes the provided command, prints its output, but always returns success, i.e. 0.</p>
<p>silent <i>COMMAND</i></p>
<p>&quot;silent&quot; executes the provided command, but discards its output and only returns its exit code.</p>
<p>focus_nth <i>INDEX</i></p>
<p>Focuses the nth window in a frame. The first window has <i>INDEX</i> 0. If <i>INDEX</i> is negative or greater than the last window index, then the last window is focused.</p>
<p>cycle [<i>DELTA</i>]</p>
<p>Cycles the selection within the current frame by <i>DELTA</i> or cycles through the clients in the floating layer if that is focused. If <i>DELTA</i> is omitted, <i>DELTA</i> = 1 will be used. <i>DELTA</i> can be negative; <i>DELTA</i> = -1 means: cycle in the opposite direction by 1.</p>
<p>cycle_all [<b>--skip-invisible</b>] [<i>DIRECTION</i>]</p>
<p>Cycles through all non-minimized windows and frames on the current tag. <i>DIRECTION</i> = 1 means forward (default value), <i>DIRECTION</i> = -1 means backward, <i>DIRECTION</i> = 0 has no effect. If there are multiple windows within one frame, then it acts similar to the <i>cycle</i> command. If <b>--skip-invisible</b> is given, then this only cycles through all visible windows and skips invisible windows in the max layout (the flag only affects invisible windows in the max layout; minimized windows are always skipped). After each focus change, the focused window is raised.</p>
<p>cycle_frame [<i>DIRECTION</i>]</p>
<p>Cycles through all frames on the current tag. <i>DIRECTION</i> = 1 means forward, <i>DIRECTION</i> = -1 means backward, <i>DIRECTION</i> = 0 has no effect. <i>DIRECTION</i> defaults to 1.</p>
<p>cycle_layout [<i>DELTA</i> [<i>LAYOUTS</i> ...]]</p>
<p>Cycles the layout algorithm in the current frame by <i>DELTA</i>. <i>DELTA</i> defaults to 1. You can find a list of layout algorithms above. If a list of <i>LAYOUTS</i> is given, cycle_layout will cycle through those instead of the default layout algorithm list. This is done by finding the first occurrence of the current layout in <i>LAYOUTS</i> and picking the next layout according to <i>DELTA</i>. If the current layout doesn’t occur in <i>LAYOUTS</i>, the first entry is picked. Example:</p>
<p>•cycle_layout -1</p>

<p>•cycle_layout 1 vertical grid</p> <p>set_layout <i>LAYOUT</i></p>
<p>Sets the layout algorithm in the current frame to <i>LAYOUT</i>. For the list of layouts, check the list of layout algorithms above.</p>
<p>close <i>WINID</i></p>
<p>Closes the specified window gracefully or the focused window if none is given explicitly. See the section on WINDOW IDS how to reference a certain window.</p>
<p>close_or_remove</p>
<p>Closes the focused window or removes the current frame if no window is focused. In floating mode, this acts as the close command.</p>
<p>close_and_remove</p>
<p>Closes the focused window and removes the current frame if no other window is present in that frame. In floating mode, this acts as the close command.</p>
<p>split <i>ALIGN</i> [<i>FRACTION</i> [<i>FRAMEINDEX</i>]]</p>
<p>Splits the focused frame (or the frame specified by <i>FRAMEINDEX</i>, see the section <b>frame index</b>) into two subframes with a specified <i>FRACTION</i> between 0 and 1 which defaults to 0.5. <i>ALIGN</i> is one of</p>

<p>•<i>top</i></p>

<p>•<i>bottom</i> (= <i>vertical</i>)</p>

<p>•<i>left</i></p>

<p>•<i>right</i> (= <i>horizontal</i>)</p>

<p>•<i>explode</i></p>

<p>•<i>auto</i> (split along longest side)</p><p>It specifies which of the two halves will be empty after the split. The other half will be occupied by the currently focused frame. After splitting, the originally focused frame will stay focused. One special <i>ALIGN</i> mode is <i>explode</i>, which splits the frame in such a way that the window focus, window sizes, and positions are kept as much as possible (so the default <i>FRACTION</i> is not always 0.5, unlike for the other <i>ALIGN</i> modes). Example:</p> 
<p>•split explode</p>

<p>•split bottom 0.5</p>

<p>•split horiz 0.3</p>

<p>•split vertical 0.5</p>

<p>•split h</p>

<p>•split top 0.2 '' (splits the root frame)</p> <p>focus [<i>-i</i>|<i>-e</i>|<b>--level=</b><i>LEVEL</i>] <i>DIRECTION</i></p>
<p>Moves the focus from current frame to the next frame or client in <i>DIRECTION</i> which is in:</p>

<p>•l[eft]</p>

<p>•r[ight]</p>

<p>•u[p]</p>

<p>•d[own]</p> 
<p>If there is no client within this frame or <i>LEVEL</i> is <i>frame</i>, then the next frame in specified <i>DIRECTION</i> will be focused. If <i>LEVEL</i> is <i>visible</i> or default_direction_external_only is unset, then the next client in <i>DIRECTION</i> can also be within the same frame, but has to be visible. For <i>tabs</i> <i>LEVEL</i>, the next client may be hidden in a tabbed_max layout. With <i>all</i> any client within a max layout maybe selected before focusing the next frame. The flag <i>-i</i> is an alias for <i>--level=visible</i> and <i>-e</i> for <i>--level=frame</i>.</p>
<p>The direction between frames is defined as follows: The focus is in a leaf of the binary tree. Each inner node in the tree remembers the last focus direction (child 0 or child 1). The algorithm uses the shortest possible way from the leaf (the currently focused frame) to the root until it is possible to change focus in the specified <i>DIRECTION</i>. From there the focus goes back to the leaf.</p>

<p>Example: The focus is at frame A. After executing <i>focus right</i> focus will be at frame C.</p>
 <pre> Tree:  H,0     Screen: ┌─────┐┌─────┐ (before)
        ╱ ╲             │  B  ││  C  │
       ╱   ╲            └─────┘└─────┘
     V,1   V,0          ┌─────┐┌─────┐
     ╱ ╲   ╱ ╲          │  A* ││  D  │
    B  A* C   D         └─────┘└─────┘
 Tree:  H,1     Screen: ┌─────┐┌─────┐ (after focus right)
        ╱ ╲             │  B  ││  C* │
       ╱   ╲            └─────┘└─────┘
     V,1   V,0          ┌─────┐┌─────┐
     ╱ ╲   ╱ ╲          │  A  ││  D  │
    B   A C*  D         └─────┘└─────┘</pre> 
<p>If the currently focused client is floated, then the next floating window in the specified direction is focused and raised.</p>

<p>If <i>focus_crosses_monitor_boundaries</i> is set and no client or frame is found in the specified <i>DIRECTION</i>, then the next monitor in that <i>DIRECTION</i> is focused.</p>
<p>focus_edge [<i>-i</i>|<i>-e</i>] <i>DIRECTION</i></p>
<p>Focuses the window on the edge of the tag in the specified <i>DIRECTION</i>. The <i>DIRECTIONS</i> and <i>-e</i> behave as specified at the <i>focus</i> command.</p>
<p>If <i>-i</i> (internal) is given or default_direction_external_only is unset, then the window on the edge of the tag will be focused. Else, only the frame on the edge of the tag will be focused, and the window that was last focused in that frame will be focused.</p> <p>raise <i>WINID</i></p>
<p>Raises the specified managed or unmanaged window. Managed windows are only moved within the tag’s stack (as reported by the <i>stack</i> command), and unmanaged windows are raised globally, i.e. are raised above all managed windows. See the section on WINDOW IDS on how to reference a certain window. Its result is only visible for floating windows and unmanaged windows.</p>
<p>lower <i>WINID</i></p>
<p>Lowers the specified managed or unmanaged window, analogously to the <i>raise</i> command: managed windows are lowered within the stack of floating windows (with no effect for tiled windows) and unmanaged windows are moved below all managed windows (for example, it can be used to lower desktop windows).</p>
<p>jumpto <i>WINID</i></p>
<p>Puts the focus to the specified window. See the section on WINDOW IDS on how to reference a certain window.</p>
<p>bring <i>WINID</i></p>
<p>Moves the specified window to the current frame and focuses it. Floating windows are brought to the current tag, but keep their floating state. See the section on WINDOW IDS on how to reference a certain window.</p>
<p>resize <i>DIRECTION</i> [<i>FRACTIONDELTA</i>]</p>
<p>Changes the size of the focused frame in the specified <i>DIRECTION</i> by <i>FRACTIONDELTA</i> (which defaults to 0.02 if none is supplied). <i>DIRECTION</i> behaves as specified at the <i>focus</i> command. If a floating window is focused, it grows towards next edge, i.e. either the edge of the next window or the monitor edge in the specified <i>DIRECTION</i> (<i>FRACTIONDELTA</i> is ignored in that case). Example:</p>
<p>•resize right +0.05</p>

<p>•resize down -0.1</p> <p>shift_edge [<i>-i</i>|<i>-e</i>] <i>DIRECTION</i></p>
<p>Shifts the focused window to the the edge of a tag in the specified <i>DIRECTION</i>. The <i>DIRECTIONS</i> behave as specified at the <i>focus</i> command and <i>-i</i> and <i>-e</i> behave as specified at the <i>focus_edge</i> command.</p>
<p>shift [<i>-i</i>|<i>-e</i>] <i>DIRECTION</i></p>
<p>Shifts the focused window to the next frame in the specified <i>DIRECTION</i>. The <i>DIRECTIONS</i> and <i>-i</i>|<i>-e</i> behave as specified at the <i>focus</i> command. If the focused client is floated instead of being tiled, then client is shifted to the next window or screen edge. If the window cannot be moved and the setting <i>focus_crosses_monitor_boundaries</i> is activated, then the window is moved to the monitor in the specified <i>DIRECTION</i>.</p>
<p>shift_to_monitor <i>MONITOR</i></p>
<p>Moves the focused window to the tag on the specified <i>MONITOR</i>. See the MONITORS section, how to address a monitor.</p>
<p>remove</p>
<p>Removes focused frame and merges its windows to its closest neighbour frame.</p>
<p>rotate</p>
<p>Rotates the layout on the focused tag counterclockwise by 90 degrees. This only manipulates the alignment of frames, not the content of them.</p>
<p>mirror [<i>vertical</i>|<i>horizontal</i>|<i>both</i>]</p>
<p>Mirrors the layout on the focused tag vertically, horizontally, or both; the default is <i>horizontal</i>. This command only manipulates the alignment of frames, not the content of them.</p>
<p>set <i>NAME</i> <i>VALUE</i></p>
<p>Sets the specified setting <i>NAME</i> to <i>VALUE</i>. Allowed values for boolean settings are <i>on</i> or <i>true</i> for on, <i>off</i> or <i>false</i> for off, <i>toggle</i> to toggle its value. All <b>settings</b> are listed in the section below.</p>
<p>get <i>NAME</i></p>
<p>Prints the value of setting <i>NAME</i>. All <b>settings</b> are listed in the section below.</p>
<p>toggle <i>NAME</i></p>
<p>Toggles the setting <i>NAME</i> if it’s a boolean setting.</p>
<p>cycle_value <i>PATH</i> <i>VALUES</i> ...</p>
<p>Cycles value of the attribute <i>PATH</i> through <i>VALUES</i>: I.e. it searches the first occurrence of the current value in <i>VALUES</i> and changes the value to the next in the list or to the first one if the end is reached or current value wasn’t found. For compatibility reasons, <i>PATH</i> can also be the name of a setting. Examples:</p>
<p>•cycle_value settings.frame_gap 0 5 10 15</p>

<p>•cycle_value theme.active.inner_color red green blue</p>

<p>•the command <i>cycle_layout +1</i> is equivalent to <i>cycle_value tags.focus.tiling.focused_frame.algorithm</i></p> <p>cycle_monitor [<i>DELTA</i>]</p>
<p>Cycles monitor focused by <i>DELTA</i>. <i>DELTA</i> defaults to 1.</p>
<p>focus_monitor <i>MONITOR</i></p>
<p>Puts focus to the specified monitor. See the MONITORS section, how to address a monitor.</p>
<p>add <i>TAG</i></p>
<p>Creates a new empty tag named <i>TAG</i>.</p>
<p>use <i>TAG</i></p>
<p>Switches the focused monitor to specified <i>TAG</i>.</p>
<p>use_index <i>INDEX</i> [<b>--skip-visible</b>]</p>
<p>Switches the focused monitor to the <i>TAG</i> with the specified <i>INDEX</i>. If <i>INDEX</i> starts with <b>+</b> or <b>-</b>, then <i>INDEX</i> is treated relative to the current <i>TAG</i>. If <b>--skip-visible</b> is passed and <i>INDEX</i> is relative, then tags that are already visible on a monitor are skipped. E.g. this cycles backwards through the tags:</p>
<p>•use_index -1 --skip-visible</p> <p>use_previous</p>
<p>Switches the focused monitor to the previously viewed tag.</p>
<p>merge_tag <i>TAG</i> [<i>TARGET</i>]</p>
<p>Removes tag named <i>TAG</i> and moves all its windows to tag <i>TARGET</i>. If <i>TARGET</i> is omitted, the focused tag will be used.</p>
<p>rename <i>OLDTAG</i> <i>NEWTAG</i></p>
<p>Renames tag named <i>OLDTAG</i> to <i>NEWTAG</i>.</p>
<p>move <i>TAG</i></p>
<p>Moves the focused window to the tag named <i>TAG</i>.</p>
<p>move_index <i>INDEX</i> [<b>--skip-visible</b>]</p>
<p>Moves the focused window to the tag specified by <i>INDEX</i>. Analogical to the argument for <b>use_index</b>: If <i>INDEX</i> starts with <b>+</b> or <b>-</b>, then it is treated relative. If <b>--skip-visible</b> is passed with a relative index, then already visible tags are skipped.</p>
<p>lock_tag [<i>MONITOR</i>]</p>
<p>Lock the tag switching on the specified monitor. If no argument is given, the currently focused monitor is used. When the tag switching is disabled for a monitor, the commands <b>use</b> and <b>use_index</b> have no effect when executed there. When <i>swap_monitors_to_get_tag</i> is enabled, switching to a tag which is located on a locked monitor, switches to that monitor instead of stealing it from there. The lock state of a monitor is indicated by &quot;[LOCKED]&quot; in the <b>list_monitors</b> output.</p>
<p>unlock_tag [<i>MONITOR</i>]</p>
<p>Re-enables the tag switching on the specified monitor. If no argument is given, the currently focused monitor is used. This is the reverse operation to <b>lock_tag</b> and has no further side effects but removing this lock.</p>
<p>disjoin_rects <i>RECTS</i> ...</p>
<p>Takes a list of rectangles and splits them into smaller pieces until all rectangles are disjoint, the result rectangles are printed line by line. This command does not modify the current list of monitors! So this can be useful in combination with the set_monitors command.</p>
<p>•E.g. <b>disjoin_rects 600x400+0+0 600x400+300+250</b> prints this:</p> <pre>300x150+300+250
600x250+0+0
300x150+0+250
300x150+600+250
600x250+300+400</pre> 
<p>•In the above example two monitors are split into 5 monitors, which graphically means:</p> <pre>┌──────┐                  ┌──────┐
│      │                  └──────┘
│  ┌───┼───┐              ┌─┐┌───┐┌──┐
│  │   │   │   disjoin    │ ││   ││  │
└──┼───┘   │  ─────────&gt;  └─┘└───┘└──┘
   │       │                 ┌───────┐
   └───────┘                 └───────┘</pre> <p>set_monitors <i>RECTS</i> ...</p>
<p>Sets the list of monitors <b>exactly</b> to the list of given rectangles:</p>
<p>•The i’th existing monitor is moved to the i’th given <i>RECT</i></p>

<p>•New monitors are created if there are more <i>RECTS</i> than monitors</p>

<p>•Existing monitors are deleted if there are more monitors than <i>RECTS</i></p> <p>detect_monitors <i>-l</i>|<i>--list</i>|<i>--list-all</i>|<i>--no-disjoin</i></p>
<p>Sets the list of monitors to the physically available monitors. If both Xinerama and xrandr are missing, it will fall back to one monitor across the entire screen. If the detected monitors overlap, the will be split into more monitors that are disjoint but cover the same area using <b>disjoin_rects</b>.</p><p>If <i>-l</i> or <i>--list</i> is passed, the list of rectangles of detected physical monitors is printed. So <b>hc detect_monitors</b> is equivalent to the bash command <b>hc set_monitors $(hc disjoin_rects $(hc detect_monitors -l))</b>.</p>
<p>If <i>--list-all</i> is passed, then it is printed which multimonitor detection (xinerama, xrandr) has which set of physical monitors.</p> <p>add_monitor <i>RECT</i> [<i>TAG</i> [<i>NAME</i>]]</p>
<p>Adds a monitor on the specified rectangle <i>RECT</i> and displays <i>TAG</i> on it. <i>TAG</i> currently must not be displayed on any other monitor. <i>RECT</i> is a string of the form <i>WxH±X±Y</i>. If no or an empty <i>TAG</i> is given, then any free tag will be chosen. If a <i>NAME</i> is given, you can reference to this monitor by its name instead of using an index. Example:</p>
<p>•add_monitor 1024x768-20+0 mynewtag main</p> <p>remove_monitor <i>MONITOR</i></p>
<p>Removes the specified monitor.</p>
<p>move_monitor <i>MONITOR</i> <i>RECT</i> [<i>PADUP</i> [<i>PADRIGHT</i> [<i>PADDOWN</i> [<i>PADLEFT</i>]]]]</p>
<p>Moves the specified monitor to rectangle <i>RECT</i>. <i>RECT</i> is defined as in <i>add_monitor</i>. If no or an empty pad is given, it is not changed.</p>
<p>raise_monitor [<i>MONITOR</i>]</p>
<p>Raises the specified monitor or the current one if <i>MONITOR</i> is omitted.</p>
<p>rename_monitor <i>MONITOR</i> <i>NAME</i></p>
<p>(Re)names an already existing monitor. If <i>NAME</i> is empty, it removes the monitor’s name.</p>
<p>stack</p>
<p>Prints the stack of monitors with the visible tags and their layers as a tree. The order of the printed stack is top to bottom. The style is configured by the <i>tree_style</i> setting.</p>
<p>monitor_rect [[-p] <i>MONITOR</i>]</p>
<p>Prints the rectangle of the specified monitor in the format: <b>X Y W H</b> If no <i>MONITOR</i> or <i>cur</i> is given, then the current monitor is used. If <i>-p</i> is supplied, then the remaining rect without the pad around this monitor is printed.</p>
<p>pad <i>MONITOR</i> [<i>PADUP</i> [<i>PADRIGHT</i> [<i>PADDOWN</i> [<i>PADLEFT</i>]]]]</p>
<p>Sets the pad of specified monitor to the specified padding. If no or an empty padding is given, it is not changed.</p>
<p>list_padding [<i>MONITOR</i>]</p>
<p>Lists the padding of the specified monitor, or the currently focused monitor if no monitor is given.</p>
<p>layout [<i>TAG</i> [<i>INDEX</i>]]</p>
<p>Prints the layout of frame with <i>INDEX</i> on <i>TAG</i>, in a nice tree style. Its style is defined by the <i>tree_style</i> setting. If no <i>TAG</i> is given, the current tag is used. If no <i>INDEX</i> is given, the root frame is used. To specify <i>INDEX</i> without specifying <i>TAG</i> (i.e. use current tag), pass an empty string as <i>TAG</i>.</p><p>An example output is:</p>
 <pre>╾─┐ horizontal 50% selection=1
  ├─╼ vertical: 0xe00009
  └─┐ vertical 50% selection=0
    ├─╼ vertical: 0xa00009 [FOCUS]
    └─╼ vertical: 0x1000009</pre> <p>dump [<i>TAG</i> [<i>INDEX</i>]]</p>
<p>Prints the same information as the <i>layout</i> command but in a machine readable format. Its output can be read back with the <i>load</i> command.</p><p>An example output (formatted afterwards) is:</p>
 <pre>(split horizontal:0.500000:1
    (clients vertical:0 0xe00009)
    (split vertical:0.500000:1
        (clients vertical:0 0xa00009)
        (clients vertical:0 0x1000009)))</pre> <p>load [<i>TAG</i>] <i>LAYOUT</i></p>
<p>Loads a given <i>LAYOUT</i> description to specified <i>TAG</i> or current tag if no <i>TAG</i> is given.</p>

<p><br/>
<b>Caution</b></p><p><i>LAYOUT</i> is exactly one parameter. If you are calling it manually from your shell or from a script, quote it properly!</p>
 <p>complete <i>POSITION</i> [<i>COMMAND</i> <i>ARGS ...</i>]</p>
<p>Prints the result of tab completion for the partial <i>COMMAND</i> with optional <i>ARGS</i>. You usually do not need this, because there is already tab completion for bash, zsh and fish. Example:</p>
<p>•complete 0 m</p><p>prints all commands beginning with m</p> 
<p>•complete 1 toggle fra</p><p>prints all settings beginning with fra that can be toggled</p> <p>complete_shell <i>POSITION</i> [<i>COMMAND</i> <i>ARGS ...</i>]</p>
<p>Behaves like <b>complete</b> with the following extras, useful for completion on posix shells:</p>
<p>•Escape sequences are removed in <i>COMMAND</i> and <i>ARGS</i>.</p>

<p>•A space is appended to each full completion result.</p>

<p>•Special characters will be escaped in the output.</p> <p>emit_hook <i>NAME</i> <i>ARGS ...</i></p>
<p>Emits a custom hook <i>NAME</i> to all idling herbstclients.</p>
<p>tag_status [<i>MONITOR</i>]</p>
<p>Print a tab separated list of all tags for the specified <i>MONITOR</i> index. If no <i>MONITOR</i> index is given, the focused monitor is used. Each tag name is prefixed with one char, which indicates its state:</p>
<p>•<b>.</b> the tag is empty</p>

<p>•<b>:</b> the tag is not empty</p>

<p>•<b>+</b> the tag is viewed on the specified <i>MONITOR</i>, but this monitor is not focused.</p>

<p>•<b>#</b> the tag is viewed on the specified <i>MONITOR</i> and it is focused.</p>

<p>•<b>-</b> the tag is viewed on a different <i>MONITOR</i>, but this monitor is not focused.</p>

<p>•<b>%</b> the tag is viewed on a different <i>MONITOR</i> and it is focused.</p>

<p>•<b>!</b> the tag contains an urgent window</p> 
<p><br/>
<b>Warning</b></p><p>If you use a tab in one of the tag names, then tag_status is probably quite useless for you.</p>
 <p>floating [[<i>TAG</i>] <b>on</b>|<b>off</b>|<b>toggle</b>|<b>status</b>]</p>
<p>Changes specified <i>TAG</i> to floating/tiling mode or prints its current status. If no <i>TAG</i> is given, the current tag is used. If no argument is given, floating mode is toggled. If <b>status</b> is given, then <b>on</b> or <b>off</b> is printed, depending of the floating state of <i>TAG</i>.</p>
<p>rule [[--]<i>FLAG</i>|[--]<i>LABEL</i>|[--]<i>CONDITION</i>|[--]<i>CONSEQUENCE</i> ...]</p>
<p>Defines a rule which will be applied to all new clients. Its behaviour is described in the <b>RULES section</b>.</p>
<p>unrule <i>LABEL</i>|<b>--all</b>|<b>-F</b></p>
<p>Removes all rules named <i>LABEL</i>. If --all or -F is passed, then all rules are removed.</p>
<p>apply_rules <i>WINID</i>|<b>--all</b></p>
<p>Apply the rules to the specified window <i>WINID</i>. If <b>--all</b> is passed, then the rules are applied to all clients.</p>
<p>apply_tmp_rule <i>WINID</i>|<b>--all</b> [<i>RULEDESCRIPTION</i>...]</p>
<p>Apply the rule <i>RULEDESCRIPTION</i> to one particular client <i>WINID</i> or all clients (<b>--all</b>) without adding the rule to the rule list. The <i>RULEDESCRIPTION</i> specifies a rule consisting of conditions and consequences as one would pass it to the <b>rule</b> command as described in the <b>RULES section</b>. This allows testing rules before adding them. Running <b>apply_tmp_rule</b> only applies the particular rule given in the arguments and ignores the existing rules.</p>
<p>fullscreen [<b>on</b>|<b>off</b>|<b>toggle</b>]</p>
<p>Sets or toggles the fullscreen state of the focused client. If no argument is given, fullscreen mode is toggled.</p>
<p>pseudotile [<b>on</b>|<b>off</b>|<b>toggle</b>]</p>
<p>Sets or toggles the pseudotile state of the focused client. If a client is pseudotiled, then in tiling mode the client is only moved but not resized - the client size will stay the floating size. The only reason to resize the client is to ensure that it fits into its tile. If no argument is given, pseudotile mode is toggled.</p>
<p>object_tree [<i>PATH</i>]</p>
<p>Prints the tree of objects. If the object path <i>PATH</i> is given, only the subtree starting at <i>PATH</i> is printed. See the <b>OBJECTS section</b> for more details.</p>
<p>attr [<i>PATH</i> [<i>NEWVALUE</i>]</p>
<p>Prints the children and attributes of the given object addressed by <i>PATH</i>. If <i>PATH</i> is an attribute, then print the attribute value. If <i>NEWVALUE</i> is given, assign <i>NEWVALUE</i> to the attribute given by <i>PATH</i>. See the <b>OBJECTS section</b> for more details.</p>
<p>get_attr <i>ATTRIBUTE</i></p>
<p>Print the value of the specified <i>ATTRIBUTE</i> as described in the <b>OBJECTS section</b>.</p>
<p>set_attr <i>ATTRIBUTE</i> <i>NEWVALUE</i></p>
<p>Assign <i>NEWVALUE</i> to the specified <i>ATTRIBUTE</i> as described in the <b>OBJECTS section</b>.</p>
<p>attr_type <i>ATTRIBUTE</i></p>
<p>Print the type of the specified <i>ATTRIBUTE</i>.</p>
<p>new_attr <b>bool</b>|<b>color</b>|<b>int</b>|<b>string</b>|<b>uint</b> <i>PATH</i> [<i>VALUE</i>]</p>
<p>Creates a new attribute with the name and in the object specified by <i>PATH</i>. Its type is specified by the first argument. The attribute name has to begin with <b>my_</b>. If <i>VALUE</i> is supplied, then it is written to the attribute (if this fails the attribute still remains).</p>
<p>watch <i>PATH</i></p>
<p>Watch the value of the given attribute <i>PATH</i>. Whenever the value changes from <i>OLDVALUE</i> to <i>NEWVALUE</i>, a hook is emitted:</p><p><b>attribute_changed</b> <i>PATH</i> <i>OLDVALUE</i> <i>NEWVALUE</i></p> <p>remove_attr <i>PATH</i></p>
<p>Removes the user defined attribute <i>PATH</i>.</p>
<p>substitute <i>IDENTIFIER</i> <i>ATTRIBUTE</i> <i>COMMAND</i> [<i>ARGS</i> ...]</p>
<p>Replaces all exact occurrences of <i>IDENTIFIER</i> in <i>COMMAND</i> and its <i>ARGS</i> by the value of the <i>ATTRIBUTE</i>. Note that the <i>COMMAND</i> also is replaced by the attribute value if it equals <i>IDENTIFIER</i>. The replaced command with its arguments then is executed. Example:</p>
<p>•<b>substitute MYTITLE clients.focus.title echo MYTITLE</b></p><p>Prints the title of the currently focused window.</p> <p>sprintf <i>IDENTIFIER</i> <i>FORMAT</i> [<i>FORMATARG</i> ...] <i>COMMAND</i> [<i>CMDARGS</i> ...]</p>
<p>Replaces all exact occurrences of <i>IDENTIFIER</i> in <i>COMMAND</i> and its <i>CMDARGS</i> by the string specified by <i>FORMAT</i>. The <i>FORMAT</i> string may contain several placeholders, similar to the <b><a href="/docs/linux/man/1-printf/">printf</a></b>(1) command:</p>
<p>•<b>%s</b> inserts an attribute value whose path is given by the string value of the next <i>FORMATARG</i></p>

<p>•<b>%c</b> (&quot;constant&quot;) inserts the next <i>FORMATARG</i> without modification.</p>

<p>•<b>%{ATTR}</b> inserts the current value of the attribute <i>ATTR</i>. The path <i>ATTR</i> can itself contain format placeholders. This can be used to compose attribute paths at run time, e.g. in a <b>foreach</b> loop.</p>

<p>•<b>%%</b> stands for a plain <b>%</b></p> 
<p>The replaced command with its arguments then is executed. Examples:</p>
<p>•<b>sprintf STR title=%s clients.focus.title echo STR</b></p><p>Prints the title of the currently focused window prepended by <b>title=</b>.</p> 
<p>•<b>sprintf X &quot;%c %s tags&quot; &quot;there are&quot; tags.count echo X</b></p><p>Prints <b>there are N tags</b> with <b>N</b> replaced by the number of tags.</p> 
<p>•<b>sprintf X tag=%s tags.focus.name rule once X</b></p><p>Moves the next client that appears to the tag that is currently focused.</p> 
<p>•<b>sprintf X %s/%s tags.focus.index tags.count echo X</b></p><p>Tells which tag is focused and how many tags there are</p> 
<p>•<b>sprintf l somelongstring echo l l l</b></p><p>Prints <b>somelongstring</b> three times, separated by spaces.</p> 
<p>•<b>sprintf VALUE &quot;%{%c.client_count}&quot; tags.0 echo VALUE</b></p><p>Prints the number of clients on the tag with index 0</p> 
<p>•<b>foreach --filter-name=&quot;[0-9]*&quot; T tags. sprintf S &quot;%{%c.client_count}&quot; T echo T S</b></p><p>Prints the number of clients for each tag.</p> 
<p>•<b>substitute X tags.count sprintf Y &quot;number=%c&quot; X echo Y</b></p><p>has the same output as</p>
<p><b>sprintf Y &quot;number=%s&quot; tags.count echo Y</b></p>
<p>(Note how the <b>%c</b> changes to <b>%s</b>)</p> <p>foreach <i>IDENTIFIER</i> <i>OBJECT</i> [<b>--recursive</b>] [<b>--unique</b>] [<b>--filter-name=</b><i>REGEX</i>] <i>COMMAND</i> [<i>ARGS</i> ...]</p>
<p>For each child of the given <i>OBJECT</i> the <i>COMMAND</i> is called with its <i>ARGS</i>, where the <i>IDENTIFIER</i> is replaced by the path of the child. The options are:</p>
<p>•<b>--filter-name=</b><i>REGEX</i> consider children whose name match the specified <i>REGEX</i>.</p>

<p>•<b>--unique</b> do not print duplicates (some objects can be reached via multiple paths, such as <b>clients.focus</b>)</p>

<p>•<b>--recursive</b> print <i>OBJECT</i> and all its children of arbitrary depth in breadth-first search order. This implicitly activates <b>--unique</b>.</p> 
<p>The exit code is the exit code of the command executed last. Examples:</p>
<p>•<b>foreach T tags.by-name. echo T</b></p><p>Prints:</p>
 <pre>tags.by-name.1
tags.by-name.2
tags.by-name.3
[...]</pre> 
<p>•Note that <b>foreach</b> only iterates over children, but not over attributes, so <b>foreach S settings echo S</b> prints nothing, since the settings object has only attributes but no child objects.</p>

<p>•<b>foreach C clients. echo C</b> prints the object paths of all clients, but the focused client twice, because it is mentioned in <b>clients.</b> twice: by window id and as <b>clients.focus</b>.</p>

<p>•<b>foreach F tags.focus.tiling.root. --recursive echo F</b> prints the object paths of all frames on the focused tag.</p> <p>mktemp [<b>bool</b>|<b>int</b>|<b>string</b>|<b>uint</b>] <i>IDENTIFIER</i> <i>COMMAND</i> [<i>ARGS</i> ...]</p>
<p>Creates a temporary attribute with the given type and replaces all occurrences of <i>IDENTIFIER</i> in <i>COMMAND</i> and <i>ARGS</i> by the path of the temporary attribute. The replaced command with its arguments is executed then. The exit status of <i>COMMAND</i> is returned.</p>
<p>compare <i>ATTRIBUTE</i> <i>OPERATOR</i> <i>VALUE</i></p>
<p>Compares the value of <i>ATTRIBUTE</i> with <i>VALUE</i> using the comparison method <i>OPERATOR</i>. If the comparison succeeds, it returns 0, else 1. The operators are:</p>
<p>•<b>=</b>: <i>ATTRIBUTE</i>'s value equals <i>VALUE</i></p>

<p>•<b>!=</b>: <i>ATTRIBUTE</i>'s value does not equal <i>VALUE</i></p>

<p>•<b>le</b>: <i>ATTRIBUTE</i>'s value &lt;= <i>VALUE</i></p>

<p>•<b>lt</b>: <i>ATTRIBUTE</i>'s value &lt; <i>VALUE</i></p>

<p>•<b>ge</b>: <i>ATTRIBUTE</i>'s value &gt;= <i>VALUE</i></p>

<p>•<b>gt</b>: <i>ATTRIBUTE</i>'s value &gt; <i>VALUE</i></p> 
<p>The <i>OPERATORs</i> <b>le</b>,<b>lt</b>,<b>ge</b>,<b>gt</b> can only be used if <i>ATTRIBUTE</i> is of the type integer or unsigned integer. Note that the first parameter must always be an attribute and the second a constant value. If you want to compare two attributes, use the substitute command:</p> <pre>substitute FC tags.focus.frame_count \
    compare tags.focus.client_count gt FC</pre> <p>It returns success if there are more clients on the focused tag than frames.</p> <p>getenv <i>NAME</i></p>
<p>Gets the value of the environment variable <i>NAME</i>.</p>
<p>setenv <i>NAME</i> <i>VALUE</i></p>
<p>Set the value of the environment variable <i>NAME</i> to <i>VALUE</i>. See the export command for a convenience wrapper.</p>
<p>unsetenv <i>NAME</i></p>
<p>Unsets the environment variable <i>NAME</i>.</p>
<p>export <i>NAME</i>=<i>VALUE</i></p>
<p>Set the value of the environment variable <i>NAME</i> to <i>VALUE</i>. The syntax is the same as for <b>export</b> in unix shells (notice that there is a <b>=</b>). Intuitively, if you forgot to run <b>export FOO=BAR</b> before starting herbstluftwm, you can run <b>herbstclient export FOO=BAR</b> from within your herbstluftwm session for the same effect. The <b>export</b> command is the same as the setenv command with different syntax.</p> <h2>RULES</h2>
<p>Rules are used to change default properties for certain clients when they appear or when the <i>apply_rules</i> command is called. Each rule matches against a certain subset of all clients and defines a set of properties for them (called <i>CONSEQUENCE</i>s). A rule can be defined with this command:</p>
<p><b>rule</b> [[--]<i>FLAG</i>|[--]<i>LABEL</i>|[--]<i>CONDITION</i>|[--]<i>CONSEQUENCE</i> ...]</p>
<p>Each rule consists of a list of <i>FLAG</i>s, <i>CONDITION</i>s, <i>CONSEQUENCE</i>s and, optionally, a <i>LABEL</i>. (each of them can be optionally prefixed with two dashes (<b>--</b>) to provide a more <b><a href="/docs/linux/man/8-iptables/">iptables</a></b>(8)-like feeling).</p>
<p>Each rule can be given a custom label by specifying the <i>LABEL</i> property:</p>

<p>•<b>[--]label</b>=<i>VALUE</i></p>
<p>If multiple labels are specified, the last one in the list will be applied. If no label is given, then the rule will be given an integer name that represents the index of the rule since the last <i>unrule -F</i> command (which is triggered in the default autostart).</p>

<p><br/>
<b>Tip</b></p><p>Rule labels default to an incremental index. These default labels are unique, unless you assign a different rule a custom integer <i>LABEL</i>. Default labels can be captured with the <i>printlabel</i> flag.</p>
 <p>If a new client appears, herbstluftwm tries to apply each rule to this new client as follows: If each <i>CONDITION</i> of this rule matches against this client, then every <i>CONSEQUENCE</i> is executed. (If there are no conditions given, then this rule is executed for each client)</p>
<p>Each <i>CONDITION</i> consists of a <i>property</i> name, an operator and a <i>value</i>. Valid operators are:</p>

<p>•<b>~</b> matches if client’s <i>property</i> is matched by the regex <i>value</i>.</p>

<p>•<b>=</b> matches if client’s <i>property</i> string is equal to <i>value</i>.</p>
<p>Valid <i>properties</i> are:</p>
<p><b>instance</b></p>
<p>the first entry in client’s <b>WM_CLASS</b>.</p>
<p><b>class</b></p>
<p>the second entry in client’s <b>WM_CLASS</b>.</p>
<p><b>title</b></p>
<p>client’s window title.</p>
<p><b>pid</b></p>
<p>the client’s process id (Warning: the pid is not available for every client. This only matches if the client sets _NET_WM_PID to the pid itself).</p>
<p><b>pgid</b></p>
<p>this client’s process group id. Since the pgid of a window is derived from its <b>pid</b> the same restrictions apply as above.</p>
<p><b>maxage</b></p>
<p>matches if the age of the rule measured in seconds does not exceed <i>value</i>. This condition only can be used with the <b>=</b> operator. If maxage already is exceeded (and never will match again), then this rule is removed. (With this you can build rules that only live for a certain time.)</p>
<p><b>windowtype</b></p>
<p>matches the _NET_WM_WINDOW_TYPE property of a window. If _NET_WM_WINDOW_TYPE has multiple entries, then only the first entry is used here.</p>
<p><b>windowrole</b></p>
<p>matches the WM_WINDOW_ROLE property of a window if it is set by the window.</p>
<p><b>fixedsize</b> (no parameter)</p>
<p>matches if the window does not allow being resized (i.e. if the minimum size matches the maximum size). This condition does <b>not</b> take a parameter. Example:</p>
 <pre>hc rule fixedsize floating=on</pre> <p>Each <i>CONSEQUENCE</i> consists of a <i>NAME</i>=<i>VALUE</i> pair. Valid <i>NAMES</i> are:</p>
<p><b>tag</b></p>
<p>moves the client to tag <i>VALUE</i>.</p>
<p><b>monitor</b></p>
<p>moves the client to the tag on monitor <i>VALUE</i>. If the tag consequence was also specified, and switchtag is set for the client, move the client to that tag, then display that tag on monitor <i>VALUE</i>. If the tag consequence was specified, but switchtag was not, ignore this consequence.</p>
<p><b>focus</b></p>
<p>decides whether the client gets the input focus in its tag. The default is <b>off</b>. <i>VALUE</i> is a boolean (<b>on</b> or <b>off</b>).</p>
<p><b>switchtag</b></p>
<p>if <b>focus</b> is activated and the client is put to a not focused tag, then <b>switchtag</b> tells whether the client’s tag will be shown or not. If the tag is shown on any monitor but is not focused, the client’s tag only is brought to the current monitor if <b>swap_monitors_to_get_tag</b> is activated. <i>VALUE</i> is a boolean (<b>on</b> or <b>off</b>).</p>
<p><b>manage</b></p>
<p>decides whether the client will be managed or not. The default is <b>on</b>. <i>VALUE</i> is a boolean (<b>on</b> or <b>off</b>).</p>
<p><b>index</b></p>
<p>moves the window to a specified index in the tree. <i>VALUE</i> is a <b>frame index</b>.</p>
<p><b>floating</b></p>
<p>sets the floating state of the client. <i>VALUE</i> is a boolean.</p>
<p><b>pseudotile</b></p>
<p>sets the pseudotile state of the client. <i>VALUE</i> is a boolean.</p>
<p><b>ewmhrequests</b></p>
<p>sets whether the window state (the fullscreen state and the demands attention flag) can be changed by the application via ewmh itself. This does not affect the initial fullscreen state requested by the window. <i>VALUE</i> is a boolean; it defaults to <b>on</b>.</p>
<p><b>ewmhnotify</b></p>
<p>sets whether hlwm should let the client know about EMWH changes (currently only the fullscreen state). If this is set, applications do not change to their fullscreen-mode while still being fullscreen. <i>VALUE</i> is a boolean, it defaults to <b>on</b>.</p>
<p><b>fullscreen</b></p>
<p>sets the fullscreen flag of the client. <i>VALUE</i> is a boolean.</p>
<p><b>hook</b></p>
<p>emits the custom hook <b>rule</b> <i>VALUE</i> <i>WINID</i> when this rule is triggered by a new window with the id <i>WINID</i>. This consequence can be used multiple times, which will cause a hook to be emitted for each occurrence of a hook consequence.</p>
<p><b>keymask</b></p>
<p>sets the keymask for a client (see the <b>keymask</b> attribute documentation).</p>
<p><b>keys_inactive</b></p>
<p>sets a regex that determines which key bindings are inactive for a client (see the <b>keys_inactive</b> attribute documentation).</p>
<p><b>floatplacement</b></p>
<p>changes the floating position of a window. The <i>VALUE</i> can be one of the following:</p>
<p>•<b>none</b> does not change the placement at all</p>

<p>•<b>center</b> centers the window on the monitor</p>

<p>•<b>smart</b> tries to place it with as little overlap to other floating windows as possible. If there are multiple options with the least overlap, then the position with the least overlap to tiling windows is chosen.</p> <p><b>floating_geometry</b></p>
<p>Sets the client’s <b>floating_geometry</b> attribute. The <i>VALUE</i> is a rectangle, interpreted relatively to the monitor. If <b>floatplacement</b> is also specified for the client (possibly by another rule), then only the size of the <b>floating_geometry</b> is used. In order to force the position from the geometry, it is necessary to add <b>floatplacement=none</b>.</p>
<p>A rule’s behaviour can be configured by some special <i>FLAGS</i>:</p>

<p>•<b>not</b>: negates the next <i>CONDITION</i>.</p>

<p>•<b>!</b>: same as <b>not</b>.</p>

<p>•<b>once</b>: only apply this rule once (and delete it afterwards).</p>

<p>•<b>printlabel</b>: prints the label of the newly created rule to stdout.</p>

<p>•<b>prepend</b>: prepend the rule to the list of rules instead of appending it. So its consequences may be overwritten by already existing rules.</p>
<p>Examples:</p>

<p>•<b>rule --class=Netscape --tag=6 --focus=off</b></p><p>Moves all Netscape instances to tag 6, but doesn’t give focus to them.</p> 
<p>•<b>rule not class~.*[Tt]erm tag=2</b></p><p>Moves all clients to tag 2, if their class does not end with <b>term</b> or <b>Term</b>.</p> 
<p>•<b>rule class=Thunderbird index=/0</b></p><p>Insert all Thunderbird instances in the tree that has no focus and there in the first child.</p> 
<p>•<b>rule --windowtype=_NET_WM_WINDOW_TYPE_DIALOG --focus=on</b></p><p>Sets focus to new dialogs which set their <b>_NET_WM_WINDOW_TYPE</b> correctly.</p> <h2>WINDOW IDS</h2>
<p>Several commands accept a window as reference, e.g. <b>close</b>. The syntax is as follows:</p>

<p>•an empty string — or missing argument — references the currently focused window.</p>

<p>•<b>urgent</b> references some window that is urgent.</p>

<p>•<b>0x</b><i>HEXID</i> — where <i>HEXID</i> is some hexadecimal number — references the window with hexadecimal X11 window id <i>HEXID</i>.</p>

<p>•<b>longest-minimized</b> references the minimized window on the focused tag that has been minimized for the longest time.</p>

<p>•<b>latest-minimized</b> references the minimized window on the focused tag that has been minimized most recently.</p>

<p>•<i>DECID</i> — where <i>DECID</i> is some decimal number — references the window with the decimal X11 window id <i>DECID</i>.</p> <h2>OBJECTS</h2>
<p>The object tree is a collection of objects with attributes similar to <b>/sys</b> known from the Linux kernel. Many entities (like tags, monitors, clients, ...) have objects to access their attributes directly. The tree is printed by the <b>object_tree</b> command and looks more or less as follows:</p>
 <pre>$ herbstclient object_tree
╾─┐
  ├─┐ tags
  │ ├─┐ by-name
  │ │ ├─╼ 1
  │ │ ...
  │ │ └─╼ 9
  │ └─╼ focus
  ├─┐ clients
  │ ├─╼ 0x1400022
  │ └─╼ focus
  └─┐ monitors
    ├─╼ by-name
    └─╼ focus</pre> <p>To print a subtree starting at a certain object, pass the <i>PATH</i> of the object to <b>object_tree</b>. The object <i>PATH</i> is the path using the separator <b>.</b> (dot), e.g. <b>tags.by-name</b>:</p>
 <pre>$ herbstclient object_tree tags.by-name.
╾─┐ tags.by-name.
  ├─╼ 1
  ├─╼ 2
  ...
  └─╼ 9</pre> <p>To query all attributes and children of a object, pass its <i>PATH</i> to <b>attr</b>:</p>
 <pre>$ herbstclient attr tags.
2 children:
  by-name.
  focus.
1 attributes:
 .---- type
 | .-- writable
 V V
 u - count                = 9
$ herbstclient attr tags.focus.
0 children.
6 attributes:
 .---- type
 | .-- writable
 V V
 s w name                 = &quot;1&quot;
 b w floating             = false
 i - frame_count          = 2
 i - client_count         = 1
 i - curframe_windex      = 0
 i - curframe_wcount      = 1</pre> <p>This already gives an intuition of the output: <b>attr</b> first lists the names of the child objects and then all attributes, telling for each attribute:</p>

<p>•its type</p>
<p>•<b>b</b> for boolean</p>

<p>•<b>c</b> for color</p>

<p>•<b>i</b> for integer</p>

<p>•<b>r</b> for regex</p>

<p>•<b>s</b> for string</p>

<p>•<b>u</b> for unsigned integer</p> 
<p>•if it is writable by the user: <b>w</b> if yes, <b>-</b> else.</p>

<p>•the name of the attribute</p>

<p>•its current value (only quoted for strings)</p>
<p>To get the unquoted value of a certain attribute, address the attribute using the same syntax as for object paths and pass it to <b>attr</b> or <b>get_attr</b>:</p>
 <pre>$ herbstclient attr clients.focus.title
herbstluftwm.txt = (~/dev/c/herbstluftwm/doc) - VIM
$ herbstclient get_attr  clients.focus.title
herbstluftwm.txt = (~/dev/c/herbstluftwm/doc) - VIM</pre> <p>To change a writable attribute value pass the new value to <b>attr</b> or to <b>set_attr</b>:</p>
 <pre>$ herbstclient attr tags.focus.floating
false
$ herbstclient attr tags.focus.floating true
$ herbstclient attr tags.focus.floating
true
$ herbstclient set_attr tags.focus.floating false
$ herbstclient attr tags.focus.floating
false</pre> <p>More information on an attribute or object is given by the <b>help</b> command:</p>
 <pre>$ herbstclient help clients.focus</pre> <p>Just look around to get a feeling what is there. The entry point is a root object that has the following child objects:</p> <h3>autostart:</h3>
<p>•<i>string</i> <b></b><b>global_path</b> = globalAutostart: Path of the system-wide autostart, used as a fallback.</p>

<p>•<i>int</i> <b></b><b>last_status</b> = 0: the exit status of the last autostart run. if the autostart is still <i>running</i>, then this status corresponds to the exit status of the previous autostart invocation.</p>

<p>•<i>string</i> <b></b><b>path</b> = autostartFromCmdLine: Custom path to the user’s autostart path. If it is empty, then the autostart in $XDG_CONFIG_HOME or $HOME is used.</p>

<p>•<i>uint</i> <b></b><b>pid</b> = 0: the process id of the last autostart invocation. Even if the autostart is not running anymore, its pid is still present here.</p>

<p>•<i>bool</i> <b></b><b>running</b> = false: whether the autostart process (with <i>pid</i>) is still running.</p> <h3>clients:</h3>
<p>The managed windows. For every (managed) window id there is an entry here.</p>

<p>•<b></b><b>dragged</b>: the object of a client which is currently dragged by the mouse, if any. See the documentation of the mousebind command for examples. For attributes and children, see <b>clients.focus</b></p>

<p>•<b></b><b>focus</b>: the focused client (only exists if a client is focused). a managed window</p>
<p>•<i>string</i> <b></b><b>class</b>: the class of it (second entry in WM_CLASS)</p>

<p>•<i>Rectangle</i> <b></b><b>content_geometry</b>: the geometry of the application content, that is, not taking the decoration into account. Also, this is the last window geometry that was reported to the client application.</p>

<p>•<i>bool</i> <b></b><b>decorated</b> = true: whether window border and title are drawn</p>

<p>•<i>Rectangle</i> <b></b><b>decoration_geometry</b>: the geometry of the client, taking the window decoration into account. The position is the global window position, that is, relative to the top left corner of the entire screen</p>

<p>•<i>bool</i> <b></b><b>ewmhnotify</b> = true: if the client is told about its state via ewmh</p>

<p>•<i>bool</i> <b></b><b>ewmhrequests</b> = true: if ewmh requests are permitted for this client</p>

<p>•<i>bool</i> <b></b><b>floating</b> = false: whether this client is set as a (single-window) floating client. If set, the client is floated above the tiled clients.</p>

<p>•<i>bool</i> <b></b><b>floating_effectively</b> = false: whether this client is in the floating state currently. This is the case if the client’s tag is set to floating mode or if the client itself is set as floating. Its value is also indicated via the X11 properties HLWM_FLOATING_WINDOW and HLWM_TILING_WINDOW.</p>

<p>•<i>Rectangle</i> <b></b><b>floating_geometry</b> = 0: the geometry of the client content if the client is in floating mode. The position is relative to the monitor and does not take the window decoration into account.</p>

<p>•<i>bool</i> <b></b><b>fullscreen</b> = false: whether this client covers all other windows and panels on its monitor.</p>

<p>•<i>string</i> <b></b><b>instance</b>: the instance of it (first entry in WM_CLASS)</p>

<p>•<i>regex</i> <b></b><b>keymask</b> = &quot;&quot;: A regular expression that is matched against the string representation of all key bindings (as they are printed by list_keybinds). While this client is focused, only bindings that match the expression will be active. Any other bindings will be disabled. The default keymask is an empty string (), which does not disable any keybinding.</p>

<p>•<i>regex</i> <b></b><b>keys_inactive</b> = &quot;&quot;: A regular expression that describes which keybindings are inactive while the client is focused. If a key combination is pressed and its string representation (as given by list_keybinds) matches the regex, then the key press is propagated to the client.</p>

<p>•<i>bool</i> <b></b><b>minimized</b> = false: whether this client is minimized (also called iconified).</p>

<p>•<i>int</i> <b></b><b>pgid</b> = -1</p>

<p>•<i>int</i> <b></b><b>pid</b> = -1: the process id of it (-1 if unset).</p>

<p>•<i>bool</i> <b></b><b>pseudotile</b> = false: if activated, the client always has its floating window size, even if it is in tiling mode.</p>

<p>•<i>bool</i> <b></b><b>sizehints_floating</b> = true: if sizehints for this client should be respected in floating mode</p>

<p>•<i>bool</i> <b></b><b>sizehints_tiling</b> = false: if sizehints for this client should be respected in tiling mode</p>

<p>•<i>string</i> <b></b><b>tag</b>: the name of the tag it’s currently on.</p>

<p>•<i>string</i> <b></b><b>title</b> = &quot;&quot;: its window title</p>

<p>•<i>bool</i> <b></b><b>urgent</b> = false: the urgency state (also known as: demands attention). The focused client can not be urgent.</p>

<p>•<i>bool</i> <b></b><b>visible</b> = visible_already: whether this client is rendered currently</p>

<p>•<i>string</i> <b></b><b>winid</b> = &quot;&quot;: its window id (as a hexadecimal number with 0x prefix)</p>

<p>•<b></b><b>parent_frame</b>: the frame contaning this client if the client is tiled. For attributes and children, see <b>tags.focus.tiling.root</b></p> <h3>monitors:</h3>
<p>Every monitor is a rectangular part of the screen on which a tag is shown. These monitors may or may not match the actual outputs. This has an entry <i>INDEX</i> for each monitor with index <i>INDEX</i>.</p>

<p>•<i>uint</i> <b></b><b>count</b></p>

<p>•<b></b><b>by-name</b>: This has an entry <i>name</i> for every object with the given <i>name</i>. If an object has an empty name then it is not listed here.</p>

<p>•<b></b><b>focus</b>: the focused monitor. The monitor is a rectangular part on the screen that holds precisely one tag at a time. The pad attributes reserve space on the monitor’s edge for panels, so this space (given in number of pixels) is never occupied by tiled clients.</p>
<p>•<i>Rectangle</i> <b></b><b>content_geometry</b>: the inner geometry of the monitor, i.e. the geometry with the pads deducted from all sides. This is the area floating and tiled client windows are placed.</p>

<p>•<i>Rectangle</i> <b></b><b>geometry</b> = rect_: the outer geometry of the monitor</p>

<p>•<i>uint</i> <b></b><b>index</b> = 0: the monitor’s index (starts at index 0)</p>

<p>•<i>bool</i> <b></b><b>lock_tag</b> = false: if activated, then it it is not possible to switch this monitor to a different tag.</p>

<p>•<i>string</i> <b></b><b>name</b> = &quot;&quot;: the monitor’s name (can be empty)</p>

<p>•<i>int</i> <b></b><b>pad_down</b> = 0: space for panels at the monitor’s lower edge</p>

<p>•<i>int</i> <b></b><b>pad_left</b> = 0: space for panels at the monitor’s left edge</p>

<p>•<i>int</i> <b></b><b>pad_right</b> = 0: space for panels at the monitor’s right edge</p>

<p>•<i>int</i> <b></b><b>pad_up</b> = 0: space for panels at the monitor’s upper edge</p>

<p>•<i>string</i> <b></b><b>tag</b>: the name of the tag viewed here</p> <h3>panels:</h3>
<p>For every panel window, there is an entry with the panel’s window id here.</p>

<p>•<i>uint</i> <b></b><b>count</b></p>

<p>•<i>0xWindowID</i>: a panel is an unmanaged window that reserves space at the edge of the monitor it is on. The space depends on the _NET_WM_STRUT defined by the panel. If it is however not defined explicitly, then the amount of reserved space is inferred from the window geometry.</p>
<p>•<i>string</i> <b></b><b>class</b>: the window class (second entry of WM_CLASS)</p>

<p>•<i>Rectangle</i> <b></b><b>geometry</b>: the size and position of the window</p>

<p>•<i>string</i> <b></b><b>instance</b>: the window instance (first entry of WM_CLASS)</p>

<p>•<i>WindowID</i> <b></b><b>winid</b> = winid: the ID of the panel window</p> <h3>settings:</h3>
<p>Settings configure the general behaviour of herbstluftwm and can be controlled via the <i>set</i>, <i>get</i> and <i>toggle</i> commands. The settings. object has an attribute for each setting. Many settings are wrappers around attributes and only remain for compatibility.</p>

<p>•<i>bool</i> <b></b><b>always_show_frame</b> = false: DEPRECATED, use <b>show_frame_decorations</b> instead. Setting this corresponds to <i>focused</i> in <i>show_frame_decorations</i>.</p>

<p>•<i>bool</i> <b></b><b>auto_detect_monitors</b> = false: If set, detect_monitors is automatically executed every time a monitor is connected, disconnected or resized.</p>

<p>•<i>bool</i> <b></b><b>auto_detect_panels</b> = true: If set, EWMH panels are automatically detected and reserve space at the side of the monitors they are on (via pad attributes of each monitor). This setting is activated per default.</p>

<p>•<i>bool</i> <b></b><b>default_direction_external_only</b> = false: This setting controls the behaviour of focus and shift if no <i>-e</i> or <i>-i</i> argument is given. If set, then focus and shift changes the focused frame even if there are other clients in this frame in the specified <i>DIRECTION</i>. Else, a client within current frame is selected if it is in the specified <i>DIRECTION</i>.</p>

<p>•<i>LayoutAlgorithm</i> <b></b><b>default_frame_layout</b> = vertical: Name of the layout algorithm, which is used if a new frame is created (on a new tag or by a non-trivial split). See above for the list of layout algorithms.</p>

<p>•<i>string</i> <b></b><b>ellipsis</b> = ...: string to append when window or tab titles are shortened to fit in the available space.</p>

<p>•<i>bool</i> <b></b><b>focus_crosses_monitor_boundaries</b> = true: If set, commands <b>focus</b> and <b>shift</b> cross monitor boundaries. If there is no client in the direction given to <b>focus</b>, then the monitor in the specified direction is focused. Similarly, if <b>shift</b> cannot move a window within a tag, the window is moved to the neighbour monitor in the desired direction.</p>

<p>•<i>bool</i> <b></b><b>focus_follows_mouse</b> = false: If set and a window is focused by mouse cursor, this window is focused (this feature is also known as sloppy focus). If unset, you need to click to change the window focus by mouse.</p>
<p>If another window is hidden by the focus change (e.g. when having pseudotiled windows in the max layout) then an extra click is required to change the focus.</p> 
<p>•<i>bool</i> <b></b><b>focus_stealing_prevention</b> = true: If set, only pagers and taskbars are allowed to change the focus. If unset, all applications can request a focus change.</p>

<p>•<i>int</i> <b></b><b>frame_active_opacity</b> = 100: Focused frame opacity in percent. Requires a running compositing manager to take actual effect.</p>

<p>•<i>color</i> <b></b><b>frame_bg_active_color</b> = black: The fill color of a focused frame.</p>

<p>•<i>color</i> <b></b><b>frame_bg_normal_color</b> = black: The fill color of an unfocused frame (It is only visible if non-focused frames are configured to be visible, see <i>show_frame_decorations</i>).</p>

<p>•<i>bool</i> <b></b><b>frame_bg_transparent</b> = false: If set, the background of frames are transparent. That means a rectangle is cut out from the inner such that only the frame border and a stripe of width <i>frame_transparent_width</i> can be seen. Use <i>frame_active_opacity</i> and <i>frame_normal_opacity</i> for real transparency.</p>

<p>•<i>color</i> <b></b><b>frame_border_active_color</b> = red: The border color of a focused frame.</p>

<p>•<i>color</i> <b></b><b>frame_border_inner_color</b> = black: The color of the inner border of a frame.</p>

<p>•<i>int</i> <b></b><b>frame_border_inner_width</b> = 0: The width of the inner border of a frame. Must be less than <i>frame_border_width</i>, since it does not add to the frame border width but is a part of it.</p>

<p>•<i>color</i> <b></b><b>frame_border_normal_color</b> = blue: The border color of an unfocused frame.</p>

<p>•<i>int</i> <b></b><b>frame_border_width</b> = 2: Border width of a frame.</p>

<p>•<i>int</i> <b></b><b>frame_gap</b> = 5: The gap between frames in the tiling mode.</p>

<p>•<i>int</i> <b></b><b>frame_normal_opacity</b> = 100: Unfocused frame opacity in percent. Requires a running compositing manager to take actual effect.</p>

<p>•<i>int</i> <b></b><b>frame_padding</b> = 0: The padding within a frame in the tiling mode, i.e. the space between the border of a frame and the windows within it.</p>

<p>•<i>int</i> <b></b><b>frame_transparent_width</b> = 0: Specifies the width of the remaining frame colored with <i>frame_bg_active_color</i> if <i>frame_bg_transparent</i> is set.</p>

<p>•<i>bool</i> <b></b><b>gapless_grid</b> = true: This setting affects the size of the last client in a frame that is arranged by grid layout. If set, then the last client always fills the gap within this frame. If unset, then the last client has the same size as all other clients in this frame.</p>

<p>•<i>bool</i> <b></b><b>hide_covered_windows</b> = false: If activated, windows are explicitly hidden when they are covered by another window in a frame with max layout. This only has a visible effect if a compositor is used. If activated, shadows do not stack up and transparent windows show the wallpaper behind them instead of the other clients in the max layout.</p>

<p>•<i>uint</i> <b></b><b>monitors_locked</b> = 0: If greater than 0, then the clients on all monitors aren’t moved or resized anymore. If it is set to 0, then the arranging of monitors is enabled again, and all monitors are rearranged if their content has changed in the meantime. You should not change this setting manually due to concurrency issues; use the commands <b>lock</b> and <b>unlock</b> instead.</p>

<p>•<i>int</i> <b></b><b>mouse_recenter_gap</b> = 0: Specifies the gap around a monitor. If the monitor is selected and the mouse position would be restored into this gap, it is set to the center of the monitor. This is useful, when the monitor was left via mouse movement, but is reselected by keyboard. If the gap is 0 (default), the mouse is never recentered.</p>

<p>•<i>int</i> <b></b><b>pseudotile_center_threshold</b> = 10: If greater than 0, it specifies the least distance between a centered pseudotile window and the border of the frame or tile it is assigned to. If this distance is lower than <i>pseudotile_center_threshold</i>, it is aligned to the top left of the client’s tile.</p>

<p>•<i>bool</i> <b></b><b>raise_on_click</b> = true: If set, a window is raised if it is clicked. The value of this setting is only noticed in floating mode.</p>

<p>•<i>bool</i> <b></b><b>raise_on_focus</b> = false: If set, a window is raised if it is focused. The value of this setting is only used in floating mode.</p>

<p>•<i>bool</i> <b></b><b>raise_on_focus_temporarily</b> = false: If set, a window is raised temporarily if it is focused on its tag. Temporarily in this case means that the window will return to its previous stacking position if another window is focused.</p>

<p>•<i>ShowFrameDecorations</i> <b></b><b>show_frame_decorations</b> = focused_if_multiple: This controls, which frame decorations are shown at all.</p>
<p>•<i>none</i> shows no frame decorations at all,</p>

<p>•<i>nonempty</i> shows decorations of frames that have client windows,</p>

<p>•<i>if_multiple</i> shows decorations on the tags with at least two frames,</p>

<p>•<i>if_empty</i> shows decorations of frames that have no client windows,</p>

<p>•<i>focused</i> shows the decoration of focused and nonempty frames,</p>

<p>•<i>focused_if_multiple</i> shows decorations of focused and non-empty frames on tags with at least two frames.</p> 
<p>•<i>SmartFrameSurroundings</i> <b></b><b>smart_frame_surroundings</b> = off: If set to <i>hide_all</i>, frame borders and gaps will be removed when there is no ambiguity regarding the focused frame. If set to <i>hide_gaps</i>, only frame gaps will be removed when there is no ambiguity regarding the focused frame. Turn <i>off</i> to always show frame borders and gaps.</p>

<p>•<i>bool</i> <b></b><b>smart_window_surroundings</b> = false: If set, window borders and gaps will be removed and minimal when there’s no ambiguity regarding the focused window. This minimal window decoration can be configured by the <b>theme.minimal</b> object.</p>

<p>•<i>int</i> <b></b><b>snap_distance</b> = 10: If a client is dragged in floating mode, then it snaps to neighbour clients if the distance between them is smaller than snap_distance.</p>

<p>•<i>int</i> <b></b><b>snap_gap</b> = 5: Specifies the remaining gap if a dragged client snaps to an edge in floating mode. If snap_gap is set to 0, no gap will remain.</p>

<p>•<i>bool</i> <b></b><b>swap_monitors_to_get_tag</b> = true: If set: If you want to view a tag, that already is viewed on another monitor, then the monitor contents will be swapped and you see the wanted tag on the focused monitor. If not set, the other monitor is focused if it shows the desired tag.</p>

<p>•<i>bool</i> <b></b><b>tabbed_max</b> = true: if activated, multiple windows in a frame with the <i>max</i> layout algorithm are drawn as tabs.</p>

<p>•<i>string</i> <b></b><b>tree_style</b> = &quot;*| +`--.&quot;: It contains the chars that are used to print a nice ascii tree. It must contain at least 8 characters. e.g. <b>X|:#+*-.</b> produces a tree like:</p> <pre>X-.
  #-. child 0
  | #-* child 00
  | +-* child 01
  +-. child 1
  : #-* child 10
  : +-* child 11</pre> <p>Useful values for <i>tree_style</i> are: <b>╾│ ├└╼─┐</b> or <b>-| |'--.</b> or <b>╾│ ├╰╼─╮</b>.</p> 
<p>•<i>bool</i> <b></b><b>update_dragged_clients</b> = false: If set, a client's window content is resized immediately during resizing it with the mouse. If unset, the client's content is resized after the mouse button is released.</p>

<p>•<i>bool</i> <b></b><b>verbose</b> = false: If set, verbose output is logged to herbstluftwm’s stderr. The default value is controlled by the <b>--verbose</b> command line flag.</p>

<p>•<i>color</i> <b></b><b>window_border_active_color</b>: Border color of a focused window.</p>
<p><b>Warning:</b> This only exists for compatibility reasons; it is only an alias for the attribute <b>theme.active.color</b>.</p> 
<p>•<i>color</i> <b></b><b>window_border_inner_color</b>: Color of the inner border of a window. <b>Warning:</b> This only exists for compatibility reasons; it is only an alias for the attribute <b>theme.inner_color</b>.</p>

<p>•<i>int</i> <b></b><b>window_border_inner_width</b>: The width of the inner border of a window. Must be less than window_border_width, since it does not add to the window border width but is a part of it.</p>
<p><b>Warning:</b> This only exists for compatibility reasons; it is only an alias for the attribute <b>theme.inner_width</b>.</p> 
<p>•<i>color</i> <b></b><b>window_border_normal_color</b>: Border color of an unfocused window.</p>
<p><b>Warning:</b> This only exists for compatibility reasons; it is only an alias for the attribute <b>theme.normal.color</b>.</p> 
<p>•<i>color</i> <b></b><b>window_border_urgent_color</b>: Border color of an unfocused but urgent window.</p>
<p><b>Warning:</b> This only exists for compatibility reasons; it is only an alias for the attribute <b>theme.urgent.color</b>.</p> 
<p>•<i>int</i> <b></b><b>window_border_width</b>: Border width of a window.</p>
<p><b>Warning:</b> This only exists for compatibility reasons; it is only an alias for the attribute <b>theme.border_width</b>.</p> 
<p>•<i>int</i> <b></b><b>window_gap</b> = 0: The gap between windows within one frame in the tiling mode.</p>

<p>•<i>string</i> <b></b><b>wmname</b> = herbstluftwm: It controls the value of the <b>_NET_WM_NAME</b> property on the root window, which specifies the name of the running window manager. The value of this setting is not updated if the actual <b>_NET_WM_NAME</b> property on the root window is changed externally. Example usage:</p>

<p>•<b>cycle_value wmname herbstluftwm LG3D</b></p> <h3>tags:</h3>
<p>The tags (or virtual desktops or workspaces). This contains an entry <i>index</i> for each tag with the given <i>index</i>.</p>

<p>•<i>uint</i> <b></b><b>count</b></p>

<p>•<b></b><b>by-name</b>: For attributes and children, see <b>monitors.by-name</b></p>

<p>•<b></b><b>focus</b>: the object of the focused tag, equivalently, the tag on the focused monitor.</p>

<p>•<i>bool</i> <b></b><b>at_end</b> = false: all tags with this property activated will be kept at the end of the tag list. Usually, this property is set for special purpose tags like scratchpads.</p>

<p>•<i>int</i> <b></b><b>client_count</b>: the number of clients on this tag</p>

<p>•<i>int</i> <b></b><b>curframe_wcount</b>: number of clients in the selected frame</p>

<p>•<i>int</i> <b></b><b>curframe_windex</b>: index of the focused client in the selected frame</p>

<p>•<i>bool</i> <b></b><b>floating</b> = false: if the entire tag is set to floating mode</p>

<p>•<i>bool</i> <b></b><b>floating_focused</b> = false: if the floating layer is focused (otherwise the tiling layer is)</p>

<p>•<i>int</i> <b></b><b>frame_count</b>: the number of frames on this tag</p>

<p>•<i>uint</i> <b></b><b>index</b> = 0: index of this tag (the first index is 0)</p>

<p>•<i>string</i> <b></b><b>name</b> = name_: name of the tag (must be non-empty)</p>

<p>•<i>int</i> <b></b><b>urgent_count</b>: the number of urgent clients on this tag</p>

<p>•<i>bool</i> <b></b><b>visible</b> = false: if this tag is shown on some monitor</p>

<p>•<b></b><b>focused_client</b>: For attributes and children, see <b>clients.focus</b></p>

<p>•<b></b><b>tiling</b>:</p>

<p>•<b></b><b>focused_frame</b>: The focused frame (leaf) in this frame tree. For attributes and children, see <b>tags.focus.tiling.root</b></p>

<p>•<b></b><b>root</b> can be a frame leaf.</p>

<p>•<i>LayoutAlgorithm</i> <b></b><b>algorithm</b></p>

<p>•<i>int</i> <b></b><b>client_count</b></p>

<p>•<i>Rectangle</i> <b></b><b>content_geometry</b>: the geometry of the frame’s contents, i.e. of the area filled by child frames or client windows.</p>

<p>•<i>string</i> <b></b><b>index</b>: A string containing only <i>0</i> and <i>1</i> that describes the position of the frame in the tree. The empty string denotes the root frame. Appending <i>0</i> (respectively <i>1</i>) to a frame index yields the frame index of the first (respectively second) subtree.</p>

<p>•<i>int</i> <b></b><b>selection</b></p> 
<p>•<b></b><b>root</b> can be a frame split.</p>

<p>•<i>Rectangle</i> <b></b><b>content_geometry</b>: the geometry of the frame’s contents, i.e. of the area filled by child frames or client windows.</p>

<p>•<i>decimal</i> <b></b><b>fraction</b></p>

<p>•<i>string</i> <b></b><b>index</b>: A string containing only <i>0</i> and <i>1</i> that describes the position of the frame in the tree. The empty string denotes the root frame. Appending <i>0</i> (respectively <i>1</i>) to a frame index yields the frame index of the first (respectively second) subtree.</p>

<p>•<i>int</i> <b></b><b>selection</b></p>

<p>•<i>SplitAlign</i> <b></b><b>split_type</b></p>

<p>•<b></b><b>0</b> can be a frame leaf. For attributes and children, see <b>tags.focus.tiling.root</b></p>

<p>•<b></b><b>0</b> can be a frame split. For attributes and children, see <b>tags.focus.tiling.root</b></p>

<p>•<b></b><b>1</b> can be a frame leaf. For attributes and children, see <b>tags.focus.tiling.root</b></p>

<p>•<b></b><b>1</b> can be a frame split. For attributes and children, see <b>tags.focus.tiling.root</b></p> <h3>theme:</h3> <pre>inner_color/inner_width
      ╻        outer_color/outer_width
      │                  ╻
      │                  │
┌────╴│╶─────────────────┷─────┐ ⎫ border_width
│     │      color             │ ⎬ + title_height + title_depth
│  ┌──┷─────────────────────┐  │ ⎭ + padding_top
│  │====================....│  │
│  │== window content ==....│  │
│  │====================..╾──────── background_color
│  │........................│  │
│  └────────────────────────┘  │ ⎱ border_width +
└──────────────────────────────┘ ⎰ padding_bottom</pre> <p>Setting an attribute of the theme object just propagates the value to the respective attribute of the <b>tiling</b> and the <b>floating</b> object. If the title area is divided into tabs, then the not selected tabs can be styled using the <b>tab_...</b> attributes. If these attributes are empty, then the colors are taken from the theme of the client to which the tab refers to.</p>

<p>•<i>color</i> <b></b><b>background_color</b> = black: color behind window contents visible on resize</p>

<p>•<i>uint</i> <b></b><b>border_width</b> = 0: the base width of the border</p>

<p>•<i>color</i> <b></b><b>color</b> = black: the basic background color of the border</p>

<p>•<i>color</i> <b></b><b>inner_color</b> = black: color of the inner border</p>

<p>•<i>uint</i> <b></b><b>inner_width</b> = 0: width of the border around the clients content</p>

<p>•<i>color</i> <b></b><b>outer_color</b> = black: color of the outer border</p>

<p>•<i>uint</i> <b></b><b>outer_width</b> = 0: width of an border close to the edge</p>

<p>•<i>uint</i> <b></b><b>padding_bottom</b> = 0: additional border width on the bottom</p>

<p>•<i>uint</i> <b></b><b>padding_left</b> = 0: additional border width on the left</p>

<p>•<i>uint</i> <b></b><b>padding_right</b> = 0: additional border width on the right</p>

<p>•<i>uint</i> <b></b><b>padding_top</b> = 0: additional border width on the top</p>

<p>•<i>string</i> <b></b><b>reset</b>: writing this resets all attributes to a default value</p>

<p>•<i>MaybeColor</i> <b></b><b>tab_color</b> = Inherit: if non-empty, the color of non-urgent and unfocused tabs</p>

<p>•<i>MaybeColor</i> <b></b><b>tab_outer_color</b> = Inherit: if non-empty, the outer border color of non-urgent and unfocused tabs; if empty, the colors are taken from the tab’sclient decoration settings.</p>

<p>•<i>MaybeULong</i> <b></b><b>tab_outer_width</b> = Inherit: if non-empty, the outer border width of non-urgent and unfocused tabs</p>

<p>•<i>MaybeColor</i> <b></b><b>tab_title_color</b> = Inherit: if non-empty, the title color of non-urgent and unfocused tabs</p>

<p>•<i>bool</i> <b></b><b>tight_decoration</b> = false: specifies whether the size hints also affect the window decoration or only the window contents of tiled clients (requires enabled sizehints_tiling)</p>

<p>•<i>TextAlign</i> <b></b><b>title_align</b> = left: the horizontal alignment of the title within the tab or title bar. The value is one of: left, center, right</p>

<p>•<i>color</i> <b></b><b>title_color</b> = black</p>

<p>•<i>int</i> <b></b><b>title_depth</b> = 0: the space below the baseline of the window title</p>

<p>•<i>font</i> <b></b><b>title_font</b> = fixed</p>

<p>•<i>uint</i> <b></b><b>title_height</b> = 0</p>

<p>•<i>TitleWhen</i> <b></b><b>title_when</b> = always: when to show the window title: always, never, if the the client is in a tabbed scenario like a max frame (<b>one_tab</b>), if there are <b>multiple_tabs</b> to be shown.</p>

<p>•<b></b><b>active</b>: configures the decoration of the focused client.</p>

<p>•<i>color</i> <b></b><b>background_color</b> = black: color behind window contents visible on resize</p>

<p>•<i>uint</i> <b></b><b>border_width</b> = 0: the base width of the border</p>

<p>•<i>color</i> <b></b><b>color</b> = black: the basic background color of the border</p>

<p>•<i>color</i> <b></b><b>inner_color</b> = black: color of the inner border</p>

<p>•<i>uint</i> <b></b><b>inner_width</b> = 0: width of the border around the clients content</p>

<p>•<i>color</i> <b></b><b>outer_color</b> = black: color of the outer border</p>

<p>•<i>uint</i> <b></b><b>outer_width</b> = 0: width of an border close to the edge</p>

<p>•<i>uint</i> <b></b><b>padding_bottom</b> = 0: additional border width on the bottom</p>

<p>•<i>uint</i> <b></b><b>padding_left</b> = 0: additional border width on the left</p>

<p>•<i>uint</i> <b></b><b>padding_right</b> = 0: additional border width on the right</p>

<p>•<i>uint</i> <b></b><b>padding_top</b> = 0: additional border width on the top</p>

<p>•<i>string</i> <b></b><b>reset</b>: writing this resets all attributes to a default value</p>

<p>•<i>MaybeColor</i> <b></b><b>tab_color</b> = Inherit: if non-empty, the color of non-urgent and unfocused tabs</p>

<p>•<i>MaybeColor</i> <b></b><b>tab_outer_color</b> = Inherit: if non-empty, the outer border color of non-urgent and unfocused tabs; if empty, the colors are taken from the tab’sclient decoration settings.</p>

<p>•<i>MaybeULong</i> <b></b><b>tab_outer_width</b> = Inherit: if non-empty, the outer border width of non-urgent and unfocused tabs</p>

<p>•<i>MaybeColor</i> <b></b><b>tab_title_color</b> = Inherit: if non-empty, the title color of non-urgent and unfocused tabs</p>

<p>•<i>bool</i> <b></b><b>tight_decoration</b> = false: specifies whether the size hints also affect the window decoration or only the window contents of tiled clients (requires enabled sizehints_tiling)</p>

<p>•<i>TextAlign</i> <b></b><b>title_align</b> = left: the horizontal alignment of the title within the tab or title bar. The value is one of: left, center, right</p>

<p>•<i>color</i> <b></b><b>title_color</b> = black</p>

<p>•<i>int</i> <b></b><b>title_depth</b> = 0: the space below the baseline of the window title</p>

<p>•<i>font</i> <b></b><b>title_font</b> = fixed</p>

<p>•<i>uint</i> <b></b><b>title_height</b> = 0</p>

<p>•<i>TitleWhen</i> <b></b><b>title_when</b> = always: when to show the window title: always, never, if the the client is in a tabbed scenario like a max frame (<b>one_tab</b>), if there are <b>multiple_tabs</b> to be shown.</p> 
<p>•<b></b><b>floating</b>: behaves analogously to <b>tiling</b>.</p>

<p>•<i>color</i> <b></b><b>background_color</b> = black: color behind window contents visible on resize</p>

<p>•<i>uint</i> <b></b><b>border_width</b> = 0: the base width of the border</p>

<p>•<i>color</i> <b></b><b>color</b> = black: the basic background color of the border</p>

<p>•<i>color</i> <b></b><b>inner_color</b> = black: color of the inner border</p>

<p>•<i>uint</i> <b></b><b>inner_width</b> = 0: width of the border around the clients content</p>

<p>•<i>color</i> <b></b><b>outer_color</b> = black: color of the outer border</p>

<p>•<i>uint</i> <b></b><b>outer_width</b> = 0: width of an border close to the edge</p>

<p>•<i>uint</i> <b></b><b>padding_bottom</b> = 0: additional border width on the bottom</p>

<p>•<i>uint</i> <b></b><b>padding_left</b> = 0: additional border width on the left</p>

<p>•<i>uint</i> <b></b><b>padding_right</b> = 0: additional border width on the right</p>

<p>•<i>uint</i> <b></b><b>padding_top</b> = 0: additional border width on the top</p>

<p>•<i>string</i> <b></b><b>reset</b>: writing this resets all attributes to a default value</p>

<p>•<i>MaybeColor</i> <b></b><b>tab_color</b> = Inherit: if non-empty, the color of non-urgent and unfocused tabs</p>

<p>•<i>MaybeColor</i> <b></b><b>tab_outer_color</b> = Inherit: if non-empty, the outer border color of non-urgent and unfocused tabs; if empty, the colors are taken from the tab’sclient decoration settings.</p>

<p>•<i>MaybeULong</i> <b></b><b>tab_outer_width</b> = Inherit: if non-empty, the outer border width of non-urgent and unfocused tabs</p>

<p>•<i>MaybeColor</i> <b></b><b>tab_title_color</b> = Inherit: if non-empty, the title color of non-urgent and unfocused tabs</p>

<p>•<i>bool</i> <b></b><b>tight_decoration</b> = false: specifies whether the size hints also affect the window decoration or only the window contents of tiled clients (requires enabled sizehints_tiling)</p>

<p>•<i>TextAlign</i> <b></b><b>title_align</b> = left: the horizontal alignment of the title within the tab or title bar. The value is one of: left, center, right</p>

<p>•<i>color</i> <b></b><b>title_color</b> = black</p>

<p>•<i>int</i> <b></b><b>title_depth</b> = 0: the space below the baseline of the window title</p>

<p>•<i>font</i> <b></b><b>title_font</b> = fixed</p>

<p>•<i>uint</i> <b></b><b>title_height</b> = 0</p>

<p>•<i>TitleWhen</i> <b></b><b>title_when</b> = always: when to show the window title: always, never, if the the client is in a tabbed scenario like a max frame (<b>one_tab</b>), if there are <b>multiple_tabs</b> to be shown.</p>

<p>•<b></b><b>active</b>: configures the decoration of the focused client. For attributes and children, see <b>theme.active</b></p>

<p>•<b></b><b>normal</b>: the default decoration scheme for clients. For attributes and children, see <b>theme.active</b></p>

<p>•<b></b><b>urgent</b>: configures the decoration of urgent clients. For attributes and children, see <b>theme.active</b></p> 
<p>•<b></b><b>fullscreen</b>: configures clients in fullscreen state. For attributes and children, see <b>theme.floating</b></p>

<p>•<b></b><b>minimal</b>: configures clients with minimal decorations triggered by <b>smart_window_surroundings</b>. For attributes and children, see <b>theme.floating</b></p>

<p>•<b></b><b>normal</b>: the default decoration scheme for clients. For attributes and children, see <b>theme.active</b></p>

<p>•<b></b><b>tiling</b>: configures the decoration of tiled clients, setting one of its attributes propagates the respective attribute of the <b>active</b>, <b>normal</b> and <b>urgent</b> child objects. For attributes and children, see <b>theme.floating</b></p>

<p>•<b></b><b>urgent</b>: configures the decoration of urgent clients. For attributes and children, see <b>theme.active</b></p> <h3>types:</h3>
<p>This lists the types that are used for attributes and command arguments.</p>

<p>•<b></b><b>bool</b>: Type representing boolean values, i.e. an <i>on</i> or <i>off</i> state, with aliases <i>true</i> and <i>false</i>. When writing to a boolean value, one can also specify <i>toggle</i> in order to alter its value.</p>

<p>•<i>string</i> <b></b><b>fullname</b>: the full and unique name of this type</p>

<p>•<i>string</i> <b></b><b>shortname</b>: A short (one-character long) name of this type which is used in the output of the <i>attr</i> command</p> 
<p>•<b></b><b>color</b>: Type representing colors. A color can be defined in one of the following formats:</p>
<p>1.#RRGGBB where R, G, B are hexidecimal digits (0-9, A-F), and RR, GG, BB represent the values for red, green, blue.</p>

<p>2.#RRGGBBAA represents a color with alpha-value AA. The alpha value 00 is fully transparent and FF is fully opaque/intransparent.</p>

<p>3.a common color name like <i>red</i>, <i>blue,</i> <i>orange</i>, etc. For attributes and children, see <b>types.bool</b></p> 
<p>•<b></b><b>decimal</b>: Fixed precision decimal numbers, e.g. 0.34. For attributes and children, see <b>types.bool</b></p>

<p>•<b></b><b>font</b>: A font specification (font family with modifiers regarding size, weight, etc.) in one of the following formats:</p>

<p>•Fontconfig description. This supports antialiased fonts, for example:</p>
<p>•<i>Dejavu Sans:pixelsize=12</i></p>

<p>•<i>Bitstream Vera Sans:size=12:bold</i></p> 
<p>•X logical font description (XLFD), as provided by the xfontsel tool. No antialiasing is supported here, but this is usually superior for bitmap fonts. For example:</p>
<p>•<i>-*-fixed-medium-r-*-*-13-*-*-*-*-*-*-*</i> for a standard bitmap font available on most systems. For attributes and children, see <b>types.bool</b></p> 
<p>•<b></b><b>int</b>: Type representing signed integers. When overwriting an integer, you can increase or decrease its value relatively by writing <i>+=N</i> or <i>-=N</i> where N is an integer. So for example, writing <i>+=3</i> to an attribute increases its value by 3. For attributes and children, see <b>types.bool</b></p>

<p>•<b></b><b>names</b>: A fixed set of names, depending on the context, e.g. names of layout algorithms or the split type of a non-leaf frame (which is only <i>horizontal</i> or <i>vertical</i>). For attributes and children, see <b>types.bool</b></p>

<p>•<b></b><b>rectangle</b>: A rectangle on the screen consisting of a size and the position on the screen. The format is WxH+X+Y where W is the width, H is the height, and X and Y are the coordinates of the top left corner of the rectangle: X is the number of pixels to the left screen edge and Y is the number of pixels to the top screen edge. (if X or Y is negative, then the + turns into -). For example: 800x600+800+0 or 400x200-10+30. For attributes and children, see <b>types.bool</b></p>

<p>•<b></b><b>regex</b>: A POSIX extended regular expression. Note that when passing a regex on the command line, additional quoting can be necessary. For explanations and examples, see section 9.4.6 of the documentation: https://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap09.html#tag_09_04_06. For attributes and children, see <b>types.bool</b></p>

<p>•<b></b><b>string</b>: Type representing normal text. For attributes and children, see <b>types.bool</b></p>

<p>•<b></b><b>uint</b>: Type representing unsigned (i.e. non-negative) integers. When overwriting an integer, you can increase or decrease its value relatively by writing <i>+=N</i> or <i>-=N</i> where N is an integer. For attributes and children, see <b>types.bool</b></p>

<p>•<b></b><b>windowid</b>: The window id is the number of a window. This can be a managed window (i.e. client) or an unmanaged window (e.g. a panel, a menu, or a desktop window). The default format is 0xHEX where HEX is a hexadecimal number (digits 0-9 and a-f) but it can also be specified in the decimal system (base 10), or as an octal number (with prefix 0 and base 8). When a window id is printed, it is always printed in the 0xHEX format and without any leading zeroes. For attributes and children, see <b>types.bool</b></p> <h3>watchers:</h3>
<p>•<i>uint</i> <b></b><b>count</b>: the number of attributes that are watched</p> <h2>AUTOSTART FILE</h2>
<p>There is no configuration file but an autostart file, which is executed on startup. It is also executed on command <i>reload</i>. If not specified by the <b>--autostart</b> argument, autostart file is located at <i>$XDG_CONFIG_HOME/herbstluftwm/autostart</i> or at <i>~/.config/herbstluftwm/autostart</i>. Normally it consists of a few <b>herbstclient</b> calls. If executing the autostart file in a user’s home fails the global autostart file (mostly placed at /etc/xdg/herbstluftwm/autostart) is executed as a fallback.</p>
<p>For a quick install, copy the default autostart file to <i>~/.config/herbstluftwm/</i>.</p> <h2>HOOKS</h2>
<p>On special events, herbstluftwm emits some hooks (with parameters). You can receive or wait for them with <b>herbstclient</b>(1). Also custom hooks can be emitted with the <b>emit_hook</b> command. The following hooks are emitted by herbstluftwm itself:</p>
<p>attribute_changed <i>PATH</i> <i>OLDVALUE</i> <i>NEWVALUE</i></p>
<p>The attribute <i>PATH</i> was changed from <i>OLDVALUE</i> to <i>NEWVALUE</i>. Requires that the attribute <i>PATH</i> has been passed to the <b>watch</b> command before.</p>
<p>fullscreen [on|off] <i>WINID</i></p>
<p>The fullscreen state of window <i>WINID</i> was changed to [on|off].</p>
<p>tag_changed <i>TAG</i> <i>MONITOR</i></p>
<p>The tag <i>TAG</i> was selected on <i>MONITOR</i>.</p>
<p>focus_changed <i>WINID</i> <i>TITLE</i></p>
<p>The window <i>WINID</i> was focused. Its window title is <i>TITLE</i>.</p>
<p>window_title_changed <i>WINID</i> <i>TITLE</i></p>
<p>The title of the <b>focused</b> window was changed. Its window id is <i>WINID</i> and its new title is <i>TITLE</i>.</p>
<p>tag_flags</p>
<p>The flags (i.e. urgent or filled state) have been changed.</p>
<p>tag_added <i>TAG</i></p>
<p>A tag named <i>TAG</i> was added.</p>
<p>tag_removed <i>TAG</i></p>
<p>The tag named <i>TAG</i> was removed.</p>
<p>tag_renamed <i>OLD</i> <i>NEW</i></p>
<p>The tag name changed from <i>OLD</i> to <i>NEW</i>.</p>
<p>urgent [on|off] <i>WINID</i></p>
<p>The urgent state of client with given <i>WINID</i> has been changed to [on|off].</p>
<p>rule <i>NAME</i> <i>WINID</i></p>
<p>A window with the id <i>WINID</i> appeared which triggered a rule with the consequence hook=<i>NAME</i>.</p>
<p>There are also other useful hooks, which never will be emitted by herbstluftwm itself, but which can be emitted with the <b>emit_hook</b> command:</p>
<p>quit_panel</p>
<p>Tells a panel to quit. The default panel.sh quits on this hook. Many scripts are using this hook.</p>
<p>reload</p>
<p>Tells all daemons that the <i>autostart</i> file is reloaded — and tells them to quit. This hook <b>should</b> be emitted in the first line of every <i>autostart</i> file.</p> <h2>STACKING</h2>
<p>Every tag has its own stack of clients that are on this tag. Similar to the EWMH specification each tag stack contains several layers, which are from top to bottom:</p>

<p>•the focused client (if raise_on_focus_temporarily is enabled)</p>

<p>•clients in fullscreen</p>

<p>•normal clients</p>

<p>•frame decorations</p>
<p>All monitors are managed in one large stack which only consists of the stacks of the visible tags put above each other. The stacking order of these monitors is independent from their indices and can be modified using the <b>raise_monitor</b> command. The current stack is illustrated by the <b>stack</b> command.</p> <h2>EWMH AND X11 PROPERTIES</h2>
<p>As far as possible, herbstluftwm tries to be EWMH compliant. That includes:</p>

<p>•Information about tag names and client lists is provided.</p>

<p>•Desktop windows from desktop environments are not managed and kept below the other windows.</p>

<p>•Client requests like getting focused are only processed if the setting <i>focus_stealing_prevention</i> is disabled.</p>
<p>Moreover, herbstluftwm sets the X11 properties <i>HLWM_FLOATING_WINDOW</i> and <i>HLWM_TILING_WINDOW</i> to indicate whether a window is in floating or tiling mode, that is, the value of the client’s <i>floating_effectively</i> attribute.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>DISPLAY</p>
<p>Specifies the <i>DISPLAY</i> to use.</p> <h2>FILES</h2>
<p>The following files are used by herbstluftwm:</p>

<p>•<i>autostart</i>, see section <b>AUTOSTART FILE</b>.</p> <h2>EXIT STATUS</h2>
<p>Returns <b>0</b> on success. Returns <b>EXIT_FAILURE</b> if it cannot startup or if <i>wmexec</i> fails.</p> <h2>BUGS</h2>
<p>See the <b>herbstluftwm</b> Github issues: https://github.com/herbstluftwm/herbstluftwm/issues</p> <h2>COMMUNITY</h2>
<p>Feel free to join the IRC channel <i>#herbstluftwm</i> on <i>irc.libera.chat</i>.</p> <h2>AUTHOR</h2>
<p><b>herbstluftwm</b> was written by Thorsten Wißmann. All contributors are listed in the <b>herbstluftwm</b> distribution AUTHORS file.</p> <h2>RESOURCES</h2>
<p>Homepage: http://herbstluftwm.org</p>
<p>Github page: http://github.com/herbstluftwm/herbstluftwm</p>
<p>Patch submission and bug reporting:</p>
 <pre>hlwm@lists.herbstluftwm.org</pre> <h2>COPYING</h2>
<p>Copyright 2011-2020 Thorsten Wißmann. All rights reserved.</p>
<p>This software is licensed under the &quot;Simplified BSD License&quot;. See LICENSE for details.</p>
