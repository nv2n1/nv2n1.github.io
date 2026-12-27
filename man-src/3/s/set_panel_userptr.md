---
title: "set_panel_userptr(3)"
name: "set_panel_userptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_panel_userptr/"
description: "panel – manage overlapping curses windows"
---

<p>panel – manage overlapping <i>curses</i> windows</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;panel.h&gt;
PANEL *new_panel(WINDOW *win);
int bottom_panel(PANEL *pan);
int top_panel(PANEL *pan);
int show_panel(PANEL *pan);
void update_panels(void);
int hide_panel(PANEL *pan);
WINDOW *panel_window(const PANEL *pan);
int replace_panel(PANEL *pan, WINDOW *window);
int move_panel(PANEL *pan, int starty, int startx);
int panel_hidden(const PANEL *pan);
PANEL *panel_above(const PANEL *pan);
PANEL *panel_below(const PANEL *pan);
int set_panel_userptr(PANEL *pan, const void *ptr);
const void *panel_userptr(const PANEL *pan);
int del_panel(PANEL *pan);
/* ncurses extensions */
PANEL *ground_panel(SCREEN *sp);
PANEL *ceiling_panel(SCREEN *sp);</code></pre><h2>DESCRIPTION</h2>
<p>Panels are <b>ncurses</b>(3NCURSES) windows with the added property of depth. Panel functions allow the use of stacked windows and ensure that the proper portions of each window and the <i>curses</i> <b>stdscr</b> window are hidden or displayed when panels are added, moved, modified, or removed. The set of currently visible panels is the stack of panels. The <b>stdscr</b> window is beneath all panels, and is not considered part of the stack.</p>
<p>A window is associated with each panel. The panel routines enable you to create, move, hide, and show panels. You can relocate a panel to any desired position in the stack.</p>
<p>Panel routines are a functional layer added to <i>curses</i>, make only high-level <i>curses</i> calls, and work anywhere <i>curses</i> does.</p> <h2>FUNCTIONS</h2> <h3>bottom_panel</h3>
<p><b>bottom_panel(</b><i>pan</i><b>)</b> puts panel <i>pan</i> at the bottom of all panels.</p> <h3>ceiling_panel</h3>
<p><b>ceiling_panel(</b><i>sp</i><b>)</b> acts like <b>panel_below(NULL)</b> for the given <i>SCREEN</i> <i>sp</i>.</p> <h3>del_panel</h3>
<p><b>del_panel(</b><i>pan</i><b>)</b> removes the given panel <i>pan</i> from the stack and deallocates the <i>PANEL</i> structure (but not its associated window).</p> <h3>ground_panel</h3>
<p><b>ground_panel(</b><i>sp</i><b>)</b> acts like <b>panel_above(NULL)</b> for the given <i>SCREEN</i> <i>sp</i>.</p> <h3>hide_panel</h3>
<p><b>hide_panel(</b><i>pan</i><b>)</b> removes the given panel <i>pan</i> from the panel stack and thus hides it from view. The <i>PANEL</i> structure is not lost, merely removed from the stack.</p> <h3>move_panel</h3>
<p><b>move_panel(</b><i>pan</i><b>, </b><i>starty</i><b>, </b><i>startx</i><b>)</b> moves the given panel <i>pan</i>'s window so that its upper-left corner is at <i>starty</i>, <i>startx</i>. It does not change the position of the panel in the stack. Be sure to use this function, not <b>mvwin</b>(3NCURSES), to move a panel window.</p> <h3>new_panel</h3>
<p><b>new_panel(</b><i>win</i><b>)</b> allocates a <i>PANEL</i> structure, associates it with <i>win</i>, places the panel on the top of the stack (causes it to be displayed above any other panel) and returns a pointer to the new panel.</p> <h3>panel_above</h3>
<p><b>panel_above(</b><i>pan</i><b>)</b> returns a pointer to the panel above <i>pan</i>. If the panel argument is “<b>(PANEL *)0</b>”, it returns a pointer to the bottom panel in the stack.</p> <h3>panel_below</h3>
<p><b>panel_below(</b><i>pan</i><b>)</b> returns a pointer to the panel just below <i>pan</i>. If the panel argument is “<b>(PANEL *)0</b>”, it returns a pointer to the top panel in the stack.</p> <h3>panel_hidden</h3>
<p><b>panel_hidden(</b><i>pan</i><b>)</b> returns <b>FALSE</b> if the panel <i>pan</i> is in the panel stack, and <b>TRUE</b> if it is not. If the panel is a null pointer, it returns <b>ERR</b>.</p> <h3>panel_userptr</h3>
<p><b>panel_userptr(</b><i>pan</i><b>)</b> returns the user pointer for a given panel <i>pan</i>.</p> <h3>panel_window</h3>
<p><b>panel_window(</b><i>pan</i><b>)</b> returns a pointer to the window of the given panel <i>pan</i>.</p> <h3>replace_panel</h3>
<p><b>replace_panel(</b><i>pan</i><b>, </b><i>window</i><b>)</b> replaces the current window of panel <i>pan</i> with <i>window</i> This is useful if, for example, you want to resize a panel. In <i>ncurses</i>, you can call <b>replace_panel</b> to resize a panel using a window resized with <b>wresize</b>(3NCURSES). It does not change the position of the panel in the stack.</p> <h3>set_panel_userptr</h3>
<p><b>set_panel_userptr(</b><i>pan</i><b>, </b><i>ptr</i><b>)</b> sets the panel's user pointer.</p> <h3>show_panel</h3>
<p><b>show_panel(</b><i>pan</i><b>)</b> makes a hidden panel visible by placing it on top of the panels in the panel stack. See “PORTABILITY” below.</p> <h3>top_panel</h3>
<p><b>top_panel(</b><i>pan</i><b>)</b> puts the given visible panel <i>pan</i> on top of all panels in the stack. See “PORTABILITY” below.</p> <h3>update_panels</h3>
<p><b>update_panels()</b> refreshes the virtual screen to reflect the relations between the panels in the stack, but does not call <b>doupdate</b>(3NCURSES) to refresh the physical screen. Use this function and not <b>wrefresh</b>(3NCURSES) or <b>wnoutrefresh</b>(3NCURSES).</p>
<p><b>update_panels</b> may be called more than once before a call to <b>doupdate</b>, but <b>doupdate</b> is the function responsible for updating the physical screen.</p> <h2>RETURN VALUE</h2>
<p>Each routine that returns a pointer returns <i>NULL</i> if an error occurs. Each routine that returns an int value returns <b>OK</b> if it executes successfully and <b>ERR</b> if not.</p>
<p>Except as noted, the <i>pan</i> and <i>window</i> parameters must be non-null. If either is null, an error is returned.</p>
<p>The <b>move_panel</b> function uses <b>mvwin</b>(3NCURSES), and returns <b>ERR</b> if <b>mvwin</b> returns <b>ERR</b>.</p> <h2>NOTES</h2>
<p>The header file <i>panel.h</i> itself includes the header file <i>curses.h</i>.</p> <h2>PORTABILITY</h2>
<p>Reasonable care has been taken to ensure compatibility with the native panel facility introduced in System V; inspection of the SVr4 manual pages suggests the programming interface never changed. The <i>PANEL</i> data structures are merely similar. The programmer is cautioned not to directly use <i>PANEL</i> fields.</p>
<p>The functions <b>show_panel</b> and <b>top_panel</b> are identical in this implementation, and work equally well with displayed or hidden panels. In the System V implementation, <b>show_panel</b> is intended for making a hidden panel visible (at the top of the stack) and <b>top_panel</b> is intended for making an already-visible panel move to the top of the stack. You are cautioned to use the correct function to ensure compatibility with System V panel libraries.</p> <h2>HISTORY</h2>
<p>A panel facility was documented in SVr4.2's <i>Character User Interface Programming</i> document.</p>
<p>It is not part of X/Open Curses.</p>
<p>A few implementations exist:</p>
<ul> <li>Systems based on SVr4 source code, such as Solaris, provide this library.</li> <li><i>ncurses</i> (since version 0.6 in 1993) and <i>PDCurses</i> (since version 2.2 in 1995) provide a <i>panel</i> library whose common ancestor is a public domain implementation by Warren Tucker published in <i>u386mon</i> 2.20 (1990).</li>
</ul>
<dl> 
 
<dd>According to Tucker, the System V panel library was first released in SVr3.2 (1988), and his implementation helped with a port to SVr3.1 (1987).</dd> 
 
<dd>Several developers have improved each of these; they are no longer the same as Tucker's implementation.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>NetBSD 8 (2018) has a panel library begun by Valery Ushakov in 2015, based on the System V documentation.</dd>
</dl> <h2>AUTHORS</h2>
<p>Warren Tucker &lt;wht@n4hgf.mt-park.ga.us&gt; originally wrote this implementation, primarily to assist in porting <i>u386mon</i> to systems without a native panel library.</p>
<p>Zeyd ben-Halim repackaged it for <i>ncurses</i>.</p>
<p>Juergen Pfeifer and Thomas E. Dickey revised and improved the library.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>
