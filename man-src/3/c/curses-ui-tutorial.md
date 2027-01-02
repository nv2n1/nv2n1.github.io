---
title: "Curses::UI::Tutorial(3)"
name: "curses-ui-tutorial"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-tutorial/"
description: "Curses::UI::Tutorial – Tutorial for the Curses::UI framework"
---

<p>Curses::UI::Tutorial – Tutorial for the Curses::UI framework</p> <h2>Introduction</h2>
<p>The intention of this tutorial is a quick overview of Curses::UI and it's widgets. The target of this example is to write a simple text editor using the Curses::UI framework.</p> <h2>First requirements</h2>
<p>In order to use Curses::UI start your program with &quot;use Curses::UI;&quot; and, as it is always a good idea, <br/> add &quot;use strict&quot; and the -w switch too. After that an instance of Curses::UI must be created. From now on, this instance will be called &quot;the UI&quot;. You also want to redirect STDERR to a file (e.g. perl myscript.pl 2&gt; debug.out), so output that does not come from Curses::UI doesn't clobber your display. You want fancy colors, so the option -color_support is set to a true value.</p>

<pre>    #!/usr/bin/perl -w
    use strict;
    use Curses::UI;
    my $cui = new Curses::UI( -color_support =&gt; 1 );
</pre> <h2>Create a menu</h2>
<pre>        my @menu = (
          { -label =&gt; 'File', 
            -submenu =&gt; [
           { -label =&gt; 'Exit      ^Q', -value =&gt; \&amp;exit_dialog  }
                        ]
           },
        );
</pre>
<p>In order to describe the structure of a menu Curses::UI uses a rather ugly construct out of hash and arrayrefs. See Curses::UI::Menubar for details. What you do at this point is to create a Menubar with just one entry and one submenu. The entry is 'File' and the submenu is 'Exit'. The value of this menu item is a reference to a sub called exit_dialog.</p> <h2>Dialogs</h2>
<pre>        sub exit_dialog()
        {
                my $return = $cui-&gt;dialog(
                        -message   =&gt; &quot;Do you really want to quit?&quot;,
                        -title     =&gt; &quot;Are you sure???&quot;, 
                        -buttons   =&gt; ['yes', 'no'],
                );
        exit(0) if $return;
        }
</pre>
<p>The dialog method of Curses::UI gives us an easy and convenient way to create dialogs on the main screen. A dialog is a way to interact with the user in order to ask him a question or give him important information. This dialog is a more complex one, which asks the question whether or not you really want to exit. As the button for &quot;yes&quot; would return us a true value, you can easily exit on this return value.</p> <h2>Add the Menubar</h2>
<pre>        my $menu = $cui-&gt;add(
                'menu','Menubar', 
                -menu =&gt; \@menu,
                -fg  =&gt; &quot;blue&quot;,
        );
</pre>
<p>To finally add the Menubar to our root object, you have to call the add method on the Curses UI object. You specify the internal name of the widget as the first argument, the widget type as the second argument (like Label, TextViewer, etc.) and the menu structure you created at the beginning as an array reference as third object. Because you want the Menubar to have a blue theme, you give him the -fg option &quot;blue&quot;. There are a couple of colors you can use, see Curses::UI::Color for details.</p> <h2>Add a window</h2>
<pre>        my $win1 = $cui-&gt;add(
                             'win1', 'Window',
                             -border =&gt; 1,
                             -y    =&gt; 1,
                             -bfg  =&gt; 'red',
                     );
</pre>
<p>There are only two types of object you can add to the Curses::UI root object: Menubars and Windows. All other widgets have to be inserted into a window. Of course you can add a Menubar to a window, but not vice versa ;-). The add method always has the same two first arguments: the internal name and the widget type. The internal name can be used to find an object. The method getobj takes this name and returns us the corresponding object out of the hierarchy. See Curses::UI for details. Again you want some fancy colors, so you tell the window to have a border, leave some space for the Menubar (-y =&gt; 1) and set the border foreground color to red.</p> <h2>Add a widget</h2>
<pre>        my $texteditor = $win1-&gt;add(&quot;text&quot;, &quot;TextEditor&quot;,
                                 -text =&gt; &quot;Here is some text\n&quot;
                                        . &quot;And some more&quot;);
</pre>
<p>The next step is to add a useful widget to our new small Curses::UI app. Here you take a TextEditor widget which performs basic tasks as a text editor. You add some initial text to the widget to make it not seem that empty.</p> <h2>Making keybindings</h2>
<pre>        $cui-&gt;set_binding(sub {$menu-&gt;focus()}, &quot;\cX&quot;);
        $cui-&gt;set_binding( \&amp;exit_dialog , &quot;\cQ&quot;);
</pre>
<p>You want to be able to focus the Menubar if you finished editing in the TextEditor widget. Therefore you set a binding to the focus function of the menu and the key sequence Control (specified by \c) combined with X. Now you can easily return to the menu after editing. Because it is easier to have a shortcut for closing the application you add a binding for the sequence Control-Q to our nice exit_dialog method.</p> <h2>The final steps</h2>
<pre>        $texteditor-&gt;focus();
        $cui-&gt;mainloop();
</pre>
<p>You want to start editing directly. Therefore you set the initial focus on the TextEditor by calling it's focus method directly. The last thing you got to do is to tell Curses that it now contoles the program flow by starting it's MainLoop.</p> <h2>You're done!</h2>
<p>You have built a genuine Curses::UI application! Not that it is a very useful one, but who cares? Now try out if it works like you think it should. The complete source code of this application is located in the examples directory of the distribution (examples/tutorial.pl).</p>
<p>Now you can enhance this application to become a full featured editor like Emacs :-)</p> <h2>Author</h2>
<p>2003-2004 (c) by Marcus Thiesen (marcus@cpan.org) All rights reserved This Tutorial is licensed under the same terms as perl itself.</p>
<p>If you have some additions to this tutorial feel free to send me a mail.</p>
