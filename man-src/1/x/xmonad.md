---

title: "xmonad(1)"
name: "xmonad"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xmonad/"
description: "xmonad – Tiling Window Manager"
---

<p>xmonad - Tiling Window Manager</p> <h2>Description</h2>
<p><i>xmonad</i> is a minimalist tiling window manager for X, written in Haskell. Windows are managed using automatic layout algorithms, which can be dynamically reconfigured. At any time windows are arranged so as to maximize the use of screen real estate. All features of the window manager are accessible purely from the keyboard: a mouse is entirely optional. <i>xmonad</i> is configured in Haskell, and custom layout algorithms may be implemented by the user in config files. A principle of <i>xmonad</i> is predictability: the user should know in advance precisely the window arrangement that will result from any action.</p>
<p>By default, <i>xmonad</i> provides three layout algorithms: tall, wide and fullscreen. In tall or wide mode, windows are tiled and arranged to prevent overlap and maximize screen use. Sets of windows are grouped together on virtual screens, and each screen retains its own layout, which may be reconfigured dynamically. Multiple physical monitors are supported via Xinerama, allowing simultaneous display of a number of screens.</p>
<p>By utilizing the expressivity of a modern functional language with a rich static type system, <i>xmonad</i> provides a complete, featureful window manager in less than 1200 lines of code, with an emphasis on correctness and robustness. Internal properties of the window manager are checked using a combination of static guarantees provided by the type system, and type-based automated testing. A benefit of this is that the code is simple to understand, and easy to modify.</p> <h2>Usage</h2>
<p><i>xmonad</i> places each window into a “workspace”. Each workspace can have any number of windows, which you can cycle though with mod-j and mod-k. Windows are either displayed full screen, tiled horizontally, or tiled vertically. You can toggle the layout mode with mod-space, which will cycle through the available modes.</p>
<p>You can switch to workspace N with mod-N. For example, to switch to workspace 5, you would press mod-5. Similarly, you can move the current window to another workspace with mod-shift-N.</p>
<p>When running with multiple monitors (Xinerama), each screen has exactly 1 workspace visible. mod-{w,e,r} switch the focus between screens, while shift-mod-{w,e,r} move the current window to that screen. When <i>xmonad</i> starts, workspace 1 is on screen 1, workspace 2 is on screen 2, etc. When switching workspaces to one that is already visible, the current and visible workspaces are swapped.</p> <h3>Flags</h3>
<p>xmonad has several flags which you may pass to the executable. These flags are:</p>
<dl> 
<dt>–recompile</dt> 
<dd>Recompiles your <i>xmonad.hs</i> configuration</dd> 
<dt>–restart</dt> 
<dd>Causes the currently running <i>xmonad</i> process to restart</dd> 
<dt>–replace</dt> 
<dd>Replace the current window manager with xmonad</dd> 
<dt>–version</dt> 
<dd>Display version of <i>xmonad</i></dd> 
<dt>–verbose-version</dt> 
<dd>Display detailed version of <i>xmonad</i></dd>
</dl> <h3>Default keyboard bindings</h3>
<dl> 
<dt>mod-shift-return</dt> 
<dd>Launch terminal</dd> 
<dt>mod-p</dt> 
<dd>Launch dmenu</dd> 
<dt>mod-shift-p</dt> 
<dd>Launch gmrun</dd> 
<dt>mod-shift-c</dt> 
<dd>Close the focused window</dd> 
<dt>mod-space</dt> 
<dd>Rotate through the available layout algorithms</dd> 
<dt>mod-shift-space</dt> 
<dd>Reset the layouts on the current workspace to default</dd> 
<dt>mod-n</dt> 
<dd>Resize viewed windows to the correct size</dd> 
<dt>mod-tab</dt> 
<dd>Move focus to the next window</dd> 
<dt>mod-shift-tab</dt> 
<dd>Move focus to the previous window</dd> 
<dt>mod-j</dt> 
<dd>Move focus to the next window</dd> 
<dt>mod-k</dt> 
<dd>Move focus to the previous window</dd> 
<dt>mod-m</dt> 
<dd>Move focus to the master window</dd> 
<dt>mod-return</dt> 
<dd>Swap the focused window and the master window</dd> 
<dt>mod-shift-j</dt> 
<dd>Swap the focused window with the next window</dd> 
<dt>mod-shift-k</dt> 
<dd>Swap the focused window with the previous window</dd> 
<dt>mod-h</dt> 
<dd>Shrink the master area</dd> 
<dt>mod-l</dt> 
<dd>Expand the master area</dd> 
<dt>mod-t</dt> 
<dd>Push window back into tiling</dd> 
<dt>mod-comma</dt> 
<dd>Increment the number of windows in the master area</dd> 
<dt>mod-period</dt> 
<dd>Deincrement the number of windows in the master area</dd> 
<dt>mod-shift-q</dt> 
<dd>Quit xmonad</dd> 
<dt>mod-q</dt> 
<dd>Restart xmonad</dd> 
<dt>mod-shift-slash</dt> 
<dd>Run xmessage with a summary of the default keybindings (useful for beginners)</dd> 
<dt>mod-question</dt> 
<dd>Run xmessage with a summary of the default keybindings (useful for beginners)</dd> 
<dt>mod-[1..9]</dt> 
<dd>Switch to workspace N</dd> 
<dt>mod-shift-[1..9]</dt> 
<dd>Move client to workspace N</dd> 
<dt>mod-{w,e,r}</dt> 
<dd>Switch to physical/Xinerama screens 1, 2, or 3</dd> 
<dt>mod-shift-{w,e,r}</dt> 
<dd>Move client to screen 1, 2, or 3</dd> 
<dt>mod-button1</dt> 
<dd>Set the window to floating mode and move by dragging</dd> 
<dt>mod-button2</dt> 
<dd>Raise the window to the top of the stack</dd> 
<dt>mod-button3</dt> 
<dd>Set the window to floating mode and resize by dragging</dd>
</dl> <h2>Examples</h2>
<p>To use xmonad as your window manager add to your <i>~/.xinitrc</i> file:</p> <p>exec xmonad</p> <h2>Customization</h2>
<p>xmonad is customized in your <i>xmonad.hs</i>, and then restarted with mod-q. You can choose where your configuration file lives by</p>
<dl> 
<dt>1.</dt> 
<dd>Setting XMONAD_DATA_DIR, XMONAD_CONFIG_DIR, and XMONAD_CACHE_DIR; <i>xmonad.hs</i> is then expected to be in XMONAD_CONFIG_DIR.</dd> 
<dt>2.</dt> 
<dd>Creating <i>xmonad.hs</i> in <i>~/.xmonad</i>.</dd> 
<dt>3.</dt> 
<dd>Creating <i>xmonad.hs</i> in XDG_CONFIG_HOME. Note that, in this case, xmonad will use XDG_DATA_HOME and XDG_CACHE_HOME for its data and cache directory respectively.</dd>
</dl>
<p>You can find many extensions to the core feature set in the xmonad- contrib package, available through your package manager or from xmonad.org (https://xmonad.org).</p> <h3>Modular Configuration</h3>
<p>As of <i>xmonad-0.9</i>, any additional Haskell modules may be placed in <i>~/.xmonad/lib/</i> are available in GHC’s searchpath. Hierarchical modules are supported: for example, the file <i>~/.xmonad/lib/XMonad/Stack/MyAdditions.hs</i> could contain:</p>
<dl> 
 
<dd> <pre>module XMonad.Stack.MyAdditions (function1) where
  function1 = error &quot;function1: Not implemented yet!&quot;
    </pre> </dd>
</dl>
<p>Your xmonad.hs may then import XMonad.Stack.MyAdditions as if that module was contained within xmonad or xmonad-contrib.</p> <h2>Bugs</h2>
<p>Probably. If you find any, please report them to the bugtracker (https://github.com/xmonad/xmonad/issues)</p>
