---
title: "wsetscrreg(3)"
name: "wsetscrreg"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wsetscrreg/"
description: "clearok, idcok, idlok, immedok, leaveok, scrollok, setscrreg, wsetscrreg – set curses output options"
---

<p><b>clearok</b>, <b>idcok</b>, <b>idlok</b>, <b>immedok</b>, <b>leaveok</b>, <b>scrollok</b>, <b>setscrreg</b>, <b>wsetscrreg</b> - set <i>curses</i> output options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curses.h&gt;
int clearok(WINDOW * win, bool bf);
void idcok(WINDOW * win, bool bf);
int idlok(WINDOW * win, bool bf);
void immedok(WINDOW * win, bool bf);
int leaveok(WINDOW * win, bool bf);
int scrollok(WINDOW * win, bool bf);
int setscrreg(int top, int bot);
int wsetscrreg(WINDOW * win, int top, int bot);</code></pre><h2>DESCRIPTION</h2>
<p>These functions configure properties of <i>curses</i> windows that affect their manner of output. Boolean-valued properties are initially <b>FALSE</b> except where noted. <b>endwin</b>(3NCURSES) resets any terminal modes corresponding to these properties; an application need not restore their initial values.</p> <h3>clearok</h3>
<p>Setting <i>win</i>'s <b>clearok</b> property to <b>TRUE</b> causes the next <b>wrefresh</b> call on it to clear the terminal screen and redraw it entirely. This property is useful to restore the contents of the screen (perhaps because another process has written to the terminal), or in some cases to achieve a more pleasing visual effect. If <i>win</i> is <b>curscr</b> (see <b>curses_variables</b>(3NCURSES)), the next <b>wrefresh</b> call on <i>any</i> window causes the terminal screen to clear and redraw as above. <b>wrefresh</b> resets this property to <b>FALSE</b>.</p> <h3>idcok</h3>
<p>(This property defaults <b>TRUE</b>.) Setting <i>win</i>'s <b>idcok</b> property to <b>FALSE</b> prevents <i>curses</i> from using the insert/delete character capabilities of terminal types possessing them according to the <i>terminfo</i> database.</p> <h3>idlok</h3>
<p>Setting <i>win</i>'s <b>idlok</b> property to <b>TRUE</b> causes <i>curses</i> to consider using the insert/delete line capabilities of terminal types possessing them according to the <i>terminfo</i> database. Enable this option if the application explicitly requires these operations, as a full-screen text editor might; otherwise the results may be visually annoying to the user.</p> <h3>immedok</h3>
<p>If <b>immedok</b> is called with <b>TRUE</b> as second argument, changes to the window image, such as those caused by <b>waddch</b>, <b>wclrtobot</b>, or <b>wscrl</b>, automatically cause a call to <b>wrefresh</b>. Setting a window's <b>immedok</b> property may degrade performance considerably if writes are frequent. Calling <b>immedok</b> with <b>FALSE</b> as second argument restores the default behavior, deferring screen updates until a refresh is needed or explicitly directed by the application.</p> <h3>leaveok</h3>
<p>Normally, <i>curses</i> leaves the hardware cursor at the library's cursor location of the window being refreshed. The <b>leaveok</b> option allows the cursor to be left wherever the update happens to leave it. It is useful for applications that do not employ a visible cursor, since it reduces the need for cursor motions.</p> <h3>scrollok</h3>
<p>The <b>scrollok</b> option controls what happens when a window's cursor moves off the edge of the window or scrolling region, as a result of either (1) writing a newline anywhere on its bottom line, or (2) writing a character that advances the cursor to the last position on its bottom line. If disabled (<i>bf</i> is <b>FALSE</b>), <i>curses</i> leaves the cursor on the bottom line of the window. If enabled (<i>bf</i> is <b>TRUE</b>), <i>curses</i> scrolls the window up one line. (To get the physical scrolling effect on the terminal, the application must also enable <b>idlok</b>).</p> <h3>setscrreg, wsetscrreg</h3>
<p>The <b>wsetscrreg</b> and <b>setscrreg</b> functions allow the application to set a software scrolling region in the specified window or <b>stdscr</b>, respectively. The <i>top</i> and <i>bot</i> parameters are the line numbers of the top and bottom margin of the scrolling region. If this option and <b>scrollok</b> are enabled, an attempt to move off the bottom margin line causes all lines in the scrolling region to scroll one line in the direction of the first line. Only the text of the window is scrolled. (This process has nothing to do with the scrolling region capability of the terminal, as found in the DEC VT100.) If <b>idlok</b> is enabled and the terminal has either a scrolling region or insert/delete line capability, they will probably be used by the output routines.</p> <h2>RETURN VALUE</h2>
<p>The functions <b>setscrreg</b> and <b>wsetscrreg</b> return <b>OK</b> upon success and <b>ERR</b> upon failure. All other routines that return an integer always return <b>OK</b>.</p>
<p>In <i>ncurses</i>, these functions fail if</p>
<ul> <li>the <i>curses</i> screen has not been initialized,</li> <li>(for functions taking a <i>WINDOW</i> pointer argument) <i>win</i> is a null pointer, or</li> <li>(for <b>setscrreg</b> and <b>wsetscrreg</b>) the function is passed arguments describing a scrolling region with limits that extend outside the window boundaries.</li>
</ul> <h2>NOTES</h2>
<p><b>clearok</b>, <b>leaveok</b>, <b>scrollok</b>, <b>idcok</b>, and <b>setscrreg</b> may be implemented as macros.</p>
<p>Unlike the other functions described by this page, <b>setscrreg</b> does not accept a pointer-to-<i>WINDOW</i> parameter, but operates on <b>stdscr</b>. Use <b>wsetscrreg</b> to configure the scrolling region of a selected window.</p>
<p>Historically, applications used <b>idcok(FALSE)</b> to accommodate the “magic cookie” feature of some terminal types; see subsection “Highlighting, Underlining, and Visible Bells” of <b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5). When updating a line, the presence of character cells with magic cookies in them made the <i>curses</i> library's computations of characters to be rewritten inaccurate. A better solution is to indicate the <b>magic_cookie_glitch</b> (<b>xmc</b>) capability in the terminal's type description.</p>
<p><b>immedok</b> is useful for windows that are used as terminal emulators.</p> <h2>PORTABILITY</h2>
<p>X/Open Curses Issue 4 describes these functions. It specifies no error conditions for them.</p>
<p>Some historic <i>curses</i> implementations, as an undocumented feature, did the equivalent of “<b>clearok(</b>...<b>, 1)</b>” when <b>touchwin(stdstr)</b> or <b>clear(stdstr)</b> were used. This trick does not work with <i>ncurses</i>.</p>
<p>Early System V <i>curses</i> implementations specified that with <i>scrollok</i> enabled, any window modification triggering a scroll also forced a physical refresh. X/Open Curses does not require this, and <i>ncurses</i> avoids doing so to better optimize vertical motions upon a <i>wrefresh</i>.</p>
<p>X/Open Curses does not mention that the cursor should be made invisible as a side effect of <i>leaveok</i>. SVr4 <i>curses</i> documentation notes this behavior, but the code neglects to implement it. Use <b>curs_set</b>(3NCURSES) to make the cursor invisible.</p> <h2>HISTORY</h2>
<p>4BSD (1980) introduced <i>clearok</i>, <i>leaveok</i>, and <i>scrollok</i>.</p>
<p>SVr2 (1984) supplied <i>idlok</i>, <i>setscrreg</i>, and <i>wsetscrreg</i>.</p>
<p>SVr3.1 (1987) implemented <i>idcok</i> and <i>immedok</i>.</p>
<p><i>ncurses</i> formerly treated <i>nl</i> and <i>nonl</i> as both input <i>and</i> output options, but no longer; see <b>inopts</b>(3NCURSES).</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>addch</b>(3NCURSES), <b>clear</b>(3NCURSES), <b>initscr</b>(3NCURSES), <b>refresh</b>(3NCURSES), <b>scroll</b>(3NCURSES), <b>curses_variables</b>(3NCURSES)</p>
