---
title: "Curses::Widgets::Menu(3)"
name: "curses-widgets-menu"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-menu/"
description: "Curses::Widgets::Menu – Menu Widgets"
---

<p>Curses::Widgets::Menu – Menu Widgets</p> <h2>MODULE VERSION</h2>
<p>$Id: Menu.pm,v 1.103 2002/11/14 01:26:34 corliss Exp corliss $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Curses::Widgets::Menu;
  $menu = Curses::Widgets::Menu-&gt;new({
    COLUMNS     =&gt; 10,
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; undef,
    BACKGROUND  =&gt; 'black',
    FOCUSSWITCH =&gt; "\t",
    X           =&gt; 1,
    Y           =&gt; 1,
    MENUS       =&gt; {
      MENUORDER =&gt; [qw(File)],
      File =&gt; {
        ITEMORDER =&gt; [qw(Save Quit)],
        Save      =&gt; \&amp;Save,
        Quit      =&gt; \&amp;Quit,
      },
    CURSORPOS   =&gt; 'File',
    BORDER      =&gt; 1,
    });
  $menu-&gt;draw($mwh, 1);
  $menu-&gt;execute;
  See the Curses::Widgets pod for other methods.</code></pre><h2>REQUIREMENTS</h2>
<dl> 
<dt>Curses</dt> 
 
<dt>Curses::Widgets</dt> 
 
<dt>Curses::Widgets::ListBox</dt> 

</dl> <h2>DESCRIPTION</h2>
<p>Curses::Widgets::Menu provides simplified OO access to menus. Each item in a menu can be tied to a subroutine reference which is called when selected.</p> <h2>METHODS</h2> <h3>new (inherited from Curses::Widgets)</h3>
<pre>  $menu = Curses::Widgets::Menu-&gt;new({
    INPUTFUNC   =&gt; \&amp;scankey,
    FOREGROUND  =&gt; undef,
    BACKGROUND  =&gt; 'black',
    FOCUSSWITCH =&gt; &quot;\t&quot;,
    MENUS       =&gt; {
      MENUORDER =&gt; [qw(File)],
      File      =&gt; {
        ITEMORDER =&gt; [qw(Save Quit)],
        Save      =&gt; \&amp;Save,
        Quit      =&gt; \&amp;Quit,
      },
    CURSORPOS   =&gt; 'File',
    BORDER      =&gt; 1,
    });
</pre>
<p>The new method instantiates a new Menu object. The only mandatory key/value pairs in the configuration hash are <b>X</b> and <b>Y</b>. All others have the following defaults:</p>

<pre>  Key           Default  Description
  ============================================================
  INPUTFUNC   \&amp;scankey  Function to use to scan for keystrokes
  FOREGROUND      undef  Default foreground colour
  BACKGROUND    'black'  Default background colour
  FOCUSSWITCH      &quot;\t&quot;  Characters which signify end of input
  MENUS              {}  Menu structure
  CURSORPOS          ''  Current position of the cursor
  BORDER              0  Avoid window borders
</pre>
<p>The <b>MENUS</b> option is a hash of hashes, with each hash a separate menu, and the constituent hashes being a Entry/Function pairs. Each hash requires a special key/value pair that determines the order of the items when displayed. Each item is separated by two spaces.</p> <h3>draw</h3>
<pre>  $menu-&gt;draw($mwh, 1);
</pre>
<p>The draw method renders the menu in its current state. This requires a valid handle to a curses window in which it will render itself. The optional second argument, if true, will cause the selection cursor to be rendered as well.</p> <h3>popup</h3>
<pre>  $menu-&gt;popup;
</pre>
<p>This method causes the menu to be displayed. Since, theoretically, the menu should never be seen unless it's being actively used, we will always assume that we need to draw a cursor on the list as well.</p> <h3>execute</h3>
<pre>  $menu-&gt;execute;
</pre>
<p>This method acts like the standard Curses::Widgets method of the same name, with the exception being that selection of any menu item will also cause it to exit (having already called the associated item subroutine).</p> <h2>HISTORY</h2>
<dl> 
<dt>2002/10/17 -- First implementation</dt> 

</dl> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
