---
title: "Curses::Widgets::Tutorial(3)"
name: "curses-widgets-tutorial"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-widgets-tutorial/"
description: "Curses::Widget::Tutorial – Widget Usage Tutorial"
---

<p>Curses::Widget::Tutorial -- Widget Usage Tutorial</p> <h2>POD VERSION</h2>
<p>$Id: Tutorial.pod,v 1.2 2002/11/04 00:44:04 corliss Exp corliss $</p> <h2>DESCRIPTION</h2>
<p>Usage of any given widget is fairly simple, but plenty of flexibility is built into the system in order to allow you to completely control every aspect of their behaviour.</p> <h3>ENVIRONMENT</h3>
<p>Due to the usage of Curses constants and the way that the screen is controlled, care must be taken in how the running environment is set up. To begin, one would initiate a Curses session on the console in a typical fashion:</p>

<pre>        $mwh = new Curses;
</pre>
<p>We then turn off echoing, since the widgets will determine what and were any input is sent to the display:</p>

<pre>        noecho();
</pre>
<p>I typically use half-blocking input reads, since there may be periodic routines that I want to run while waiting for input. If you're comfortable with that, you can do the same:</p>

<pre>        halfdelay(5);
</pre>
<p>Next, I turned on cooked input, since the widgets make heavy use of constants for recognising special keys:</p>

<pre>        $mwh-&gt;keypad(1);
</pre>
<p>Finally, we set the cursor visibility to invisible, since the widgets will provide their own as necessary:</p>

<pre>        curs_set(0);
</pre>
<p>From this point, we're not ready to start splashing widgets to the screen and start handling input.</p> <h2>USAGE INSTRUCTIONS</h2> <h3>BASIC USAGE</h3>
<p>When using the widgets, you must have <b>use</b> line for each type of widget used in your program. In addition, it's good practice to include the base class as well, since it provides some useful functions for handling both reading input and managing colour pairs.</p>

<pre>        Example:
        ========
        use Curses;
        use Curses::Widgets;
        use Curses::Widgets::TextField;
        # Initialise the environment
        $mwh = new Curses;
        noecho();
        halfdelay(5);
        $mwh-&gt;keypad(1);
        curs_set(0);
</pre>
<p>Next, we instantiate the widget(s) we want to use.</p>

<pre>        $tf = Curses::Widgets::TextField-&gt;new({
                X               =&gt; 5,
                Y               =&gt; 5,
                COLUMNS         =&gt; 10,
                CAPTION         =&gt; 'Login'
                });
</pre>
<p>One thing you need to remember is that <b>COLUMNS</b> (and <b>LINES</b>, for those widgets that support it) always pertain to the <i>content</i> area in the widget. If the widget supports a bordered mode, the actual dimensions will increase by two in both the Y and the X axis. In other words, since TextFields have borders on by default, the actual number of columns and lines that will be used by the above widget is 10 and 3, respectively.</p>
<p>To cause the widget to display itself, call the <b>draw</b> method:</p>

<pre>        $tf-&gt;draw($mwh, 0);
</pre>
<p>The first argument is a handle to the window in which you want the widget to draw itself. All widgets are drawn in derived windows. The second argument should be a Perlish boolean value which instructs the draw method whether or not to draw the cursor.</p>
<p>When you're ready to accept input, the simplest method is to use the <b>execute</b> method:</p>

<pre>        $tf-&gt;execute($mwh);
</pre>
<p>This method is a blocking call until the widget is fed a character matching the class defined by FOCUSSWITCH ([\n\t] by default). Until it recieves a matching character, the widget will respond appropriately to all user input and update the display automatically.</p>
<p>Once the <b>execute</b> method call exits, you can retrieve the final value of the widget via the <b>getField</b> method:</p>

<pre>        $login = $tf-&gt;getField('VALUE');
</pre> <h3>ADVANCED USAGE</h3>
<p>You may have a need to run period routines while waiting for (or handling) user input. The simplest way add this functionality is to create your own input handler. The default handler (provided by Curses::Widgets: <b>scankey</b>) is coded as such:</p>

<pre>        sub scankey {
                my $mwh = shift;
                my $key = -1;
                while ($key eq -1) {
                        $key = $mwh-&gt;getch;
                }
                return $key;
        }
</pre>
<p>If, for example, we wanted that function to update a clock (the actual code for which we'll pretend is in the <b>update_clock</b> function) we could insert that call inside of our new input handler's while loop:</p>

<pre>        sub myscankey {
                my $mwh = shift;
                my $key = -1;
                while ($key eq -1) {
                        $key = $mwh-&gt;getch;
                        update_clock($mwh);
                }
                return $key;
        }
</pre>
<p>We can then hand this function to the widgets during instantiation, or via the <b>setField</b> method:</p>

<pre>        $tf = Curses::Widgets::TextField-&gt;new({
                X               =&gt; 5,
                Y               =&gt; 5,
                INPUTFUNC       =&gt; \&amp;myscankey
                });
        -- Or --
        $tf-&gt;setField(INPUTFUNC =&gt; \&amp;myscankey);
</pre>
<p>Another way to handle this is to set up your own loop, and instead of each widget calling it privately, handle all input yourself, sending it to the appropriate widget via each widget's <b>input</b> method:</p>

<pre>        while (1) {
                while ($key eq -1) {
                        $key = $mwh-&gt;getch;
                        update_clock($mwh);
                }
                # Send numbers to one field
                if ($key =~ /^\d$/) {
                        $tf1-&gt;input($key);
                # Send alphas to another
                } elsif ($key =~ /^\w$/) {
                        $tf2-&gt;input($key);
                # Send KEY_UP/DOWN to a list box
                } elsif ($key eq KEY_UP || $key eq KEY_DOWN) {
                        $lb-&gt;input($key);
                }
                # Update the display
                foreach ($tf1, $tf2, $lb) {
                        $_-&gt;draw($mwh, 0);
                }
        }
</pre>
<p>This is a rather simplistic example, but hopefully the applications of this are obvious. One could easily set hot key sequences for switching focus to various widgets, or use input from one widget to update another, and so on.</p> <h3>CONCLUSION</h3>
<p>That, in a nutshell, is how to use the widgets. Hopefully the system is flexible enough to be bound to the event model and input systems of your choice.</p> <h2>HISTORY</h2>
<p>2001/12/09 -- First draft.</p> <h2>AUTHOR/COPYRIGHT</h2>
<p>(c) 2001 Arthur Corliss (corliss@digitalmages.com)</p>
