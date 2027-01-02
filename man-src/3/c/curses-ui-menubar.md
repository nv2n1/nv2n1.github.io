---
title: "Curses::UI::Menubar(3)"
name: "curses-ui-menubar"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-menubar/"
description: "Curses::UI::Menubar – Create and manipulate menubar widgets"
---

<p>Curses::UI::Menubar – Create and manipulate menubar widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
            |
            +----Curses::UI::Window
                    |
                    +----Curses::UI::Menubar
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    # define the menu datastructure.
    my $menu_data = [....]; 
    my $menu = $cui-&gt;add( 
        'menu', 'Menubar',
        -menu =&gt; $menu_data
    );
    $menu-&gt;focus();</code></pre><h2>DESCRIPTION</h2>
<p>This class can be used to add a menubar to Curses::UI. This menubar can contain a complete submenu hierarchy. It looks (remotely :-) like this:</p>

<pre> -------------------------------------
 menu1 | menu2 | menu3 | ....
 -------------------------------------
       +-------------+ 
       |menuitem 1   |
       |menuitem 2   |+--------------+
       |menuitem 3 &gt;&gt;||submenuitem 1 |
       |menuitem 4   ||submenuitem 2 |
       +-------------+|submenuitem 3 | 
                      |submenuitem 4 | 
                      |submenuitem 5 |
                      +--------------+
</pre>
<p>See exampes/demo-Curses::UI::Menubar in the distribution for a short demo.</p> <h2>STANDARD OPTIONS</h2>
<p>This class does not use any of the standard options that are provided by Curses::UI::Widget.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>There is only one option: <b>-menu</b>. The value for this option is an ARRAYREF. This ARRAYREF behaves exactly like the one that is described in Curses::UI::MenuListbox. The difference is that for the top-level menu, you will only use -submenu's. Example data structure:</p>

<pre>    my $menu1 = [
        { -label =&gt; 'option 1', -value =&gt; '1-1' },
        { -label =&gt; 'option 2', -value =&gt; '1-2' },
        { -label =&gt; 'option 3', -value =&gt; '1-3' },
    ];
    my $menu2 = [
        { -label =&gt; 'option 1', -value =&gt; \&amp;sel1 },
        { -label =&gt; 'option 2', -value =&gt; \&amp;sel2 },
        { -label =&gt; 'option 3', -value =&gt; \&amp;sel3 },
    ];
    my $submenu = [
        { -label =&gt; 'suboption 1', -value =&gt; '3-3-1' },
        { -label =&gt; 'suboption 2', -callback=&gt; \&amp;do_it },
    ];
    my $menu3 = [
        { -label =&gt; 'option 1', -value =&gt; \&amp;sel2 },
        { -label =&gt; 'option 2', -value =&gt; \&amp;sel3 },
        { -label =&gt; 'submenu 1', -submenu =&gt; $submenu },
    ];
    my $menu = [
        { -label =&gt; 'menu 1', -submenu =&gt; $menu1 },
        { -label =&gt; 'menu 2', -submenu =&gt; $menu2 }
        { -label =&gt; 'menu 3', -submenu =&gt; $menu3 }
    ];
</pre> <h2>METHODS</h2>
<ul> <li><b>new</b> ( OPTIONS )</li> <li><b>layout</b> ( )</li> <li><b>draw</b> ( BOOLEAN )</li> <li><b>focus</b> ( ) <p>These are standard methods. See Curses::UI::Widget for an explanation of these.</p> </li>
</ul> <h2>DEFAULT BINDINGS</h2>
<ul> <li>&lt;<b>escape</b>&gt; <p>Call the 'escape' routine. This will have the menubar loose its focus and return the value 'ESCAPE' to the calling routine.</p> </li> <li>&lt;<b>tab</b>&gt; <p>Call the 'return' routine. This will have the menubar loose its focus and return the value 'LOOSE_FOCUS' to the calling routine.</p> </li> <li>&lt;<b>cursor-down</b>&gt;, &lt;<b>j</b>&gt;, &lt;<b>enter</b>&gt; <p>Call the 'pulldown' routine. This will open the menulistbox for the current menu and give that menulistbox the focus. What happens after the menulistbox loses its focus, depends upon the returnvalue of it:</p> <p>* the value 'CURSOR_LEFT'</p>  <pre>  Call the 'cursor-left' routine and after that
  call the 'pulldown' routine. So this will open
  the menulistbox for the previous menu.
    </pre> <p>* the value 'CURSOR_RIGHT'</p>  <pre>  Call the 'cursor-right' routine and after that
  call the 'pulldown' routine. So this will open
  the menulistbox for the next menu.
    </pre> <p>* the value 'LOOSE_FOCUS'</p>  <pre>  The menubar will keep the focus, but no
  menulistbox will be open.
    </pre> <p>* the value 'ESCAPE'</p>  <pre>  The menubar will loose its focus and return the
  value 'ESCAPE' to the calling routine.
    </pre> <p>* A CODE reference</p>  <pre>  The code will be excuted, the menubar will loose its
  focus and the returnvalue of the CODE will be 
  returned to the calling routine.
    </pre> <p>* Any other value</p>  <pre>  The menubar will loose its focus and the value will
  be returned to the calling routine.
    </pre> </li> <li>&lt;<b>cursor-left</b>&gt;, &lt;<b>h</b>&gt; <p>Call the 'cursor-left' routine. This will select the previous menu. If the first menu is already selected, the last menu will be selected.</p> </li> <li>&lt;<b>cursor-right</b>&gt;, &lt;<b>l</b>&gt; <p>Call the 'cursor-right' routine. This will select the next menu. If the last menu is already selected, the first menu will be selected.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>Curses::UI, Curses::UI::MenuListbox, Curses::UI::Listbox</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
