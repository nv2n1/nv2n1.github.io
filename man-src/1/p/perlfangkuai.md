---

title: "perlfangkuai(1)"
name: "perlfangkuai"
section: "1"
letter: "p"
url: "/docs/linux/man/1-perlfangkuai/"
description: "tetris - A tetris game"
---

tetris - A tetris game 

<h2>SYNOPSIS</h2>

 perl tetris.pl

<h2>CONFIGURATION</h2>

 The configuration file should be the file with name ``.tetris'' under HOME directory. Another option is using Tetris/Config.pm in any directory of <tt>@INC</tt>. 

 Here is an example of configuration: 
&nbsp;#&nbsp;-*- perl -*- 
&nbsp;<tt>%Config</tt>&nbsp;=&nbsp;( 
&nbsp;&nbsp;<tt>%Config</tt>, 
&nbsp;&nbsp;'start_level'&nbsp;=&gt;&nbsp;3, 
&nbsp;&nbsp;'down_step'&nbsp;=&gt;&nbsp;2, 
&nbsp;&nbsp;'keybindings'&nbsp;=&gt;&nbsp;{ 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;%{$Config{keybindings}}, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ord('j')&nbsp;=&gt;&nbsp;\&amp;move_left, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ord('l')&nbsp;=&gt;&nbsp;\&amp;move_right, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ord('k')&nbsp;=&gt;&nbsp;\&amp;rotate, 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;ord('n')&nbsp;=&gt;&nbsp;\&amp;new_game, 
&nbsp;&nbsp;} 
&nbsp;); 
&nbsp;push&nbsp;@$shapes, shape_from_string(&lt;&lt;SHAPE); 
&nbsp;0 0 8 0&nbsp;&nbsp;&nbsp;0 8 0 0&nbsp;&nbsp;&nbsp;0 8 8 8&nbsp;&nbsp;&nbsp;0 0 0 8 
&nbsp;0 0 8 0&nbsp;&nbsp;&nbsp;0 8 8 8&nbsp;&nbsp;&nbsp;0 0 8 0&nbsp;&nbsp;&nbsp;0 8 8 8 
&nbsp;0 8 8 8&nbsp;&nbsp;&nbsp;0 8 0 0&nbsp;&nbsp;&nbsp;0 0 8 0&nbsp;&nbsp;&nbsp;0 0 0 8 
&nbsp;0 0 0 0&nbsp;&nbsp;&nbsp;0 0 0 0&nbsp;&nbsp;&nbsp;0 0 0 0&nbsp;&nbsp;&nbsp;0 0 0 0 
&nbsp;SHAPE 

 <pre>
    push @$shapes, shape_from_string(&lt;&lt;SHAPE);
    0 0 9 0   0 0 0 0   0 0 0 0   0 0 9 0
    0 0 9 9   0 0 9 9   0 9 9 0   0 9 9 0
    0 0 0 0   0 0 9 0   0 0 9 0   0 0 0 0
    0 0 0 0   0 0 0 0   0 0 0 0   0 0 0 0
    SHAPE
</pre> 

 The key specification can get from this script: 

 <pre><code>
use Gtk2::Gdk::Keysyms;
use Glib qw / TRUE FALSE / ;
use Gtk2 - init;
my $window = Gtk2::Window-&gt;new ('toplevel');
$window-&gt;signal_connect(delete_event = &gt; sub{Gtk2-&gt;main_quit});
$window-&gt;signal_connect('key-press-event' = &gt; \&amp; show_key);
my $label = Gtk2::Label-&gt;new ();
$label-&gt;set_markup("&lt;span foreground=\"blue\" size=\"x-large\"&gt;Type something on the keyboard!&lt;/span&gt;");
$window-&gt;add($label);
$window-&gt;show_all;
$window-&gt;set_position('center-always');
Gtk2-&gt;main;
sub show_key
{
    my($widget, $event, $parameter) = @_;
    my $key_nr = $event-&gt;keyval();
    foreach
        my $key(keys % Gtk2::Gdk::Keysyms)
        {
            my $key_compare = $Gtk2::Gdk::Keysyms{$key};
            if ($key_compare == $key_nr) {
                print "'$key' =&gt; $key_nr,\n";
            }
        }
    return FALSE;
}
</code></pre> 

 Code to run after the GUI setup, add to code ref <tt>$after_load_function</tt>.
