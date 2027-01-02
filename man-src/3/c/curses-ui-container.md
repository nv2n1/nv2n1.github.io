---
title: "Curses::UI::Container(3)"
name: "curses-ui-container"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-container/"
description: "Curses::UI::Container – Create and manipulate container widgets"
---

<p>Curses::UI::Container – Create and manipulate container widgets</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Widget
    |
    +----Curses::UI::Container
</pre> <h2>SYNOPSIS</h2>
<pre><code>    use Curses::UI;
    my $cui = new Curses::UI;
    my $win = $cui-&gt;add('window_id', 'Window');
    my $container = $win-&gt;add(
        'mycontainer', 'Container'
    );
    $container-&gt;add(
        'contained', 'SomeWidget',
        .....
    );
    $container-&gt;focus();</code></pre><h2>DESCRIPTION</h2>
<p>A container provides an easy way of managing multiple widgets in a single &quot;form&quot;. A lot of Curses::UI functionality is built around containers. The main class Curses::UI itself is a container. A Curses::UI::Window is a container. Some of the widgets are implemented as containers.</p> <h2>STANDARD OPTIONS</h2>
<p><b>-parent</b>, <b>-x</b>, <b>-y</b>, <b>-width</b>, <b>-height</b>, <b>-pad</b>, <b>-padleft</b>, <b>-padright</b>, <b>-padtop</b>, <b>-padbottom</b>, <b>-ipad</b>, <b>-ipadleft</b>, <b>-ipadright</b>, <b>-ipadtop</b>, <b>-ipadbottom</b>, <b>-title</b>, <b>-titlefullwidth</b>, <b>-titlereverse</b>, <b>-onfocus</b>, <b>-onblur</b></p>
<p>For an explanation of these standard options, see Curses::UI::Widget.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd><b>-releasefocus</b> <p>If this option is set, the widgets inside this Container will be part of the focus ordering of the parent widget. This means that when this Container gets the focus, its first widget will be focused. When the focus leaves the last widget inside the Container it will give the focus back to the parent instead of cycling back to the first widget in this Container. This option is useful to create a sub-class packed with common used widgets, making the reuse easier.</p> </dd>
</dl> <h2>METHODS</h2>
<ul> <li><b>new</b> ( ) <p>Create a new instance of the Curses::UI::Container class.</p> </li> <li><b>add</b> ( ID, CLASS, OPTIONS ) <p>This is the main method for this class. Using this method it is easy to add widgets to the container.</p> <p>The ID is an identifier that you want to use for the added widget. This may be any string you want. If you do not need an ID, you may also us an undefined value. The container will automatically create an ID for you.</p> <p>The CLASS is the class which you want to add to the container. If CLASS does not contain '::' or CLASS matches 'Dialog::...' then 'Curses::UI' will be prepended to it. This way you do not have to specifiy the full class name for widgets that are in the Curses::UI hierarchy. It is not necessary to call &quot;use CLASS&quot; yourself. The <b>add</b> method will call the <b>usemodule</b> method from Curses::UI to automatically load the module.</p> <p>The hash OPTIONS contains the options that you want to pass on to the new instance of CLASS.</p> <p>Example:</p>  <pre>    $container-&gt;add(
        'myid',                   # ID 
        'Label',                  # CLASS
        -text =&gt; 'Hello, world!', # OPTIONS
        -x    =&gt; 10,
        -y    =&gt; 5,
    );
    </pre> </li> <li><b>delete</b> ( ID ) <p>This method deletes the contained widget with the given ID from the container.</p> </li> <li><b>hasa</b> ( CLASS ) <p>This method returns true if the container contains one or more widgets of the class CLASS.</p> </li> <li><b>layout</b> ( ) <p>Layout the Container and all its contained widgets.</p> </li> <li><b>draw</b> ( BOOLEAN ) <p>Draw the Container and all its contained widgets. <br/> If BOOLEAN is true, the screen will not update after drawing. By default this argument is false, so the screen will update after drawing the container.</p> </li> <li><b>intellidraw</b> ( ) <p>See Curses::UI::Widget for an explanation of this method.</p> </li> <li><b>focus</b> ( ) <p>If the container contains no widgets, this routine will return immediately. Else the container will get focus.</p> <p>If the container gets focus, one of the contained widgets will get the focus. The returnvalue of this widget determines what has to be done next. Here are the possible cases:</p> <p>* The returnvalue is <b>LEAVE_CONTAINER</b></p>  <pre>  As soon as a widget returns this value, the container
  will loose its focus and return the returnvalue and the
  last pressed key to the caller.
    </pre> <p>* The returnvalue is <b>STAY_AT_FOCUSPOSITION</b></p>  <pre>  The container will not loose focus and the focus will stay
  at the same widget of the container.
    </pre> <p>* Any other returnvalue</p>  <pre>  The focus will go to the next widget in the container.
    </pre> </li> <li><b>getobj</b> ( ID ) <p>This method returns the object reference of the contained widget with the given ID.</p> </li> <li><b>getfocusobj</b> ( ) <p>This method returns the object reference of the contained widget which currently has the focus.</p> </li> <li><b>set_focusorder</b> ( IDLIST ) <p>Normally the order in which widgets get focused in a container is determined by the order in which they are added to the container. Use <b>set_focusorder</b> if you want a different focus order. IDLIST contains a list of id's.</p> </li> <li><b>set_draworder</b> ( IDLIST ) <p>Normally the order in which widgets are drawn in a container is determined by the order in which they are added to the container. Use <b>set_draworder</b> if you want a different draw order. IDLIST contains a list of id's.</p> </li> <li><b>loadmodule</b> ( CLASS ) <p>This will load the module for the CLASS. If loading fails, the program will die.</p> </li> <li><b>onFocus</b> ( CODEREF ) <p>This method can be used to set the <b>-onfocus</b> event handler (see above) after initialization of the widget.</p> </li> <li><b>onBlur</b> ( CODEREF ) <p>This method can be used to set the <b>-onblur</b> event handler (see above) after initialization of the widget.</p> </li>
</ul> <h2>DEFAULT BINDINGS</h2>
<p>Since interacting is not handled by the container itself, but by the contained widgets, this class does not have any key bindings.</p> <h2>SEE ALSO</h2>
<p>Curses::UI,</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
