---
title: "Tickit::Widget(3)"
name: "tickit-widget"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget/"
description: "\"Tickit::Widget\" – abstract base class for on-screen widgets"
---

<p>&quot;Tickit::Widget&quot; – abstract base class for on-screen widgets</p> <h2>DESCRIPTION</h2>
<p>This class acts as an abstract base class for on-screen widget objects. It provides the lower-level machinery required by most or all widget types.</p>
<p>Objects cannot be directly constructed in this class. Instead, a subclass of this class which provides a suitable implementation of the &quot;render_to_rb&quot; and other provided methods is derived. Instances in that class are then constructed.</p>
<p>See the &quot;EXAMPLES&quot; section below.</p>
<p>The core <i>Tickit</i> distribution only contains a couple of simple widget classes. Many more widget types are available on CPAN. Almost certainly for any widget-based program you will want to at least install the Tickit::Widgets distribution, which provides many of the basic UI types of widget.</p> <h2>STYLE</h2>
<p>The following style tags are used on all widget classes that use Style:</p>
<dl> 
<dt>:focus</dt> 
<dd>Set when this widget has the input focus</dd>
</dl>
<p>The following style actions are used:</p>
<dl> 
<dt>focus_next_before (&lt;Tab&gt;)</dt> 
 
<dt>focus_next_after (&lt;S-Tab&gt;)</dt> 
<dd>Requests the focus move to the next or previous focusable widget in display order.</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $widget = Tickit::Widget-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget&quot; object. Must be called on a subclass that implements the required methods; see the <b>SUBCLASS METHODS</b> section below.</p>
<p>Any pen attributes present in %args will be used to set the default values on the widget's pen object, other than the following:</p>
<dl> 
<dt>class =&gt; STRING</dt> 
 
<dt>classes =&gt; ARRAY of STRING</dt> 
<dd>If present, gives the &quot;Tickit::Style&quot; class name or names applied to this widget.</dd> 
<dt>style =&gt; HASH</dt> 
<dd>If present, gives a set of &quot;direct applied&quot; style to the Widget. This is treated as an extra set of style definitions that apply more directly than any of the style classes or the default definitions. <p>The hash should contain style keys, optionally suffixed by style tags, giving values.</p>  <pre>   style =&gt; {
     'fg'        =&gt; 3,
     'fg:active' =&gt; 5,
   }
    </pre> </dd>
</dl> <h2>METHODS</h2> <h3>style_classes</h3>
<pre>   @classes = $widget-&gt;style_classes;
</pre>
<p>Returns a list of the style class names this Widget has.</p> <h3>set_style_tag</h3>
<pre>   $widget-&gt;set_style_tag( $tag, $value );
</pre>
<p>Sets the (boolean) state of the named style tag. After calling this method, the &quot;get_style_*&quot; methods may return different results. No resizing or redrawing is necessarily performed; but the widget can use &quot;style_reshape_keys&quot;, &quot;style_reshape_textwidth_keys&quot; or &quot;style_redraw_keys&quot; to declare which style keys should cause automatic reshaping or redrawing. In addition it can override the &quot;on_style_changed_values&quot; method to inspect the changes and decide for itself.</p> <h3>get_style_values</h3>
<pre>   @values = $widget-&gt;get_style_values( @keys );
   $value = $widget-&gt;get_style_values( $key );
</pre>
<p>Returns a list of values for the given keys of the currently-applied style. For more detail see the Tickit::Style documentation. Returns just one value in scalar context.</p> <h3>get_style_pen</h3>
<pre>   $pen = $widget-&gt;get_style_pen( $prefix );
</pre>
<p>A shortcut to calling &quot;get_style_values&quot; to collect up the pen attributes, and form a Tickit::Pen::Immutable object from them. If $prefix is supplied, it will be prefixed on the pen attribute names with an underscore (which would be read from the stylesheet file as a hyphen). Note that the returned pen instance is immutable, and may be cached.</p> <h3>get_style_text</h3>
<pre>   $text = $widget-&gt;get_style_text;
</pre>
<p>A shortcut to calling &quot;get_style_values&quot; for a single key called &quot;text&quot;.</p> <h3>set_style</h3>
<pre>   $widget-&gt;set_style( %defs );
</pre>
<p>Changes the widget's direct-applied style.</p>
<p>%defs should contain style keys optionally suffixed with tags in the same form as that given to the &quot;style&quot; key to the constructor. Defined values will add to or replace values already stored by the widget. Keys mapping to &quot;undef&quot; are deleted from the stored style.</p>
<p>Note that changing the direct applied style is moderately costly because it must invalidate all of the cached style values and pens that depend on the changed keys. For normal runtime changes of style, consider using a tag if possible, because style caching takes tags into account, and simply changing applied style tags does not invalidate the caches.</p> <h3>set_window</h3>
<pre>   $widget-&gt;set_window( $window );
</pre>
<p>Sets the Tickit::Window for the widget to draw on. Setting &quot;undef&quot; removes the window.</p>
<p>If a window is associated to the widget, that window's pen is set to the current widget pen. The widget is then drawn to the window by calling the &quot;render_to_rb&quot; method. If a window is removed (by setting &quot;undef&quot;) then no cleanup of the window is performed; the new owner of the window is expected to do this.</p>
<p>This method may invoke the &quot;window_gained&quot; and &quot;window_lost&quot; methods.</p> <h3>window</h3>
<pre>   $window = $widget-&gt;window;
</pre>
<p>Returns the current window of the widget, if one has been set using &quot;set_window&quot;.</p> <h3>set_parent</h3>
<pre>   $widget-&gt;set_parent( $parent );
</pre>
<p>Sets the parent widget; pass &quot;undef&quot; to remove the parent.</p>
<p>$parent, if defined, must be a subclass of Tickit::ContainerWidget.</p> <h3>parent</h3>
<pre>   $parent = $widget-&gt;parent;
</pre>
<p>Returns the current container widget</p> <h3>resized</h3>
<pre>   $widget-&gt;resized;
</pre>
<p>Provided for subclasses to call when their size requirements have or may have changed. Re-calculates the size requirements by calling &quot;lines&quot; and &quot;cols&quot; again, then calls &quot;set_requested_size&quot;.</p> <h3>set_requested_size</h3>
<pre>   $widget-&gt;set_requested_size( $lines, $cols );
</pre>
<p>Provided for subclasses to call when their size requirements have or may have changed. Informs the parent that the widget requires a differently-sized window if the dimensions are now different to last time.</p> <h3>requested_size</h3>
<pre>   ( $lines, $cols ) = $widget-&gt;requested_size;
</pre>
<p>Returns the requested size of the widget; its preferred dimensions. This method calls &quot;lines&quot; and &quot;cols&quot; and caches the result until the next call to &quot;resized&quot;. Container widgets should use this method in preference to calling &quot;lines&quot; and &quot;cols&quot; directly.</p> <h3>requested_lines</h3>
<pre>   $lines = $widget-&gt;requested_lines;
</pre> <h3>requested_cols</h3>
<pre>   $cols  = $widget-&gt;requested_cols;
</pre>
<p>Returns one or other of the requested dimensions. Shortcuts for calling &quot;requested_size&quot;. These are <i>temporary</i> convenience methods to assist container widgets during the transition to the new sizing model.</p> <h3>redraw</h3>
<pre>   $widget-&gt;redraw;
</pre>
<p>Clears the widget's window then invokes the &quot;render&quot; method. This should completely redraw the widget.</p>
<p>This redraw doesn't happen immediately. The widget is marked as needing to redraw, and its parent is marked that it has a child needing redraw, recursively to the root widget. These will then be flushed out down the widget tree using an &quot;Tickit&quot; &quot;later&quot; call. This allows other widgets to register a requirement to redraw, and have them all flushed in a fairly efficient manner.</p> <h3>pen</h3>
<pre>   $pen = $widget-&gt;pen;
</pre>
<p>Returns the widget's Tickit::Pen.</p> <h3>take_focus</h3>
<pre>   $widget-&gt;take_focus;
</pre>
<p>Calls &quot;take_focus&quot; on the Widget's underlying Window, if present, or stores that the window should take focus when one is eventually set by &quot;set_window&quot;.</p>
<p>May only be called on Widget subclasses that override &quot;CAN_FOCUS&quot; to return a true value.</p> <h2>SUBCLASS METHODS</h2>
<p>Because this is an abstract class, the constructor must be called on a subclass which implements the following methods.</p> <h3>render_to_rb</h3>
<pre>   $widget-&gt;render_to_rb( $renderbuffer, $rect )
</pre>
<p>Called to redraw the widget's content to the given Tickit::RenderBuffer.</p>
<p>Will be passed the clipping rectangle region to be rendered as a Tickit::Rect. the method does not have to render any content outside of this region.</p> <h3>reshape</h3>
<pre>   $widget-&gt;reshape;
</pre>
<p>Optional. Called after the window geometry is changed. Useful to distribute window change sizes to contained child widgets.</p> <h3>lines</h3>
<pre>   $lines = $widget-&gt;lines;
</pre> <h3>cols</h3>
<pre>   $cols = $widget-&gt;cols;
</pre>
<p>Called to enquire on the requested window for this widget. It is possible that the actual allocated window may be larger, or smaller than this amount.</p> <h3>window_gained</h3>
<pre>   $widget-&gt;window_gained( $window );
</pre>
<p>Optional. Called by &quot;set_window&quot; when a window has been set for this widget.</p> <h3>window_lost</h3>
<pre>   $widget-&gt;window_lost( $window );
</pre>
<p>Optional. Called by &quot;set_window&quot; when &quot;undef&quot; has been set as the window for this widget. The old window object is passed in.</p> <h3>on_key</h3>
<pre>   $handled = $widget-&gt;on_key( $ev );
</pre>
<p>Optional. If provided, this method will be set as the &quot;on_key&quot; callback for any window set on the widget. By providing this method a subclass can implement widgets that respond to user input. It receives the same event arguments structure as the underlying window &quot;on_key&quot; event.</p> <h3>on_mouse</h3>
<pre>   $handled = $widget-&gt;on_mouse( $ev );
</pre>
<p>Optional. If provided, this method will be set as the &quot;on_mouse&quot; callback for any window set on the widget. By providing this method a subclass can implement widgets that respond to user input. If receives the same event arguments structure as the underlying window &quot;on_mouse&quot; event.</p> <h3>on_style_changed_values</h3>
<pre>   $widget-&gt;on_style_changed_values( %values );
</pre>
<p>Optional. If provided, this method will be called by &quot;set_style_tag&quot; to inform the widget which style keys may have changed values, as a result of the tag change. The style values are passed in ARRAY references of two elements, containing the old and new values.</p>
<p>The %values hash may contain false positives in some cases, if the old and the new value are actually the same, but it still appears from the style definitions that certain keys are changed.</p>
<p>Most of the time this method may not be necessary as the &quot;style_reshape_keys&quot; &quot;style_reshape_textwidth_keys&quot;, and &quot;style_redraw_keys&quot; declarations should suffice for most purposes.</p> <h3>CAN_FOCUS</h3>
<pre>   $widget-&gt;CAN_FOCUS;
</pre>
<p>Optional, normally false. If this constant method returns a true value, the widget is allowed to take focus using the &quot;take_focus&quot; method. It will also take focus automatically if it receives a mouse button 1 press event.</p> <h3>KEYPRESSES_FROM_STYLE</h3>
<pre>   $widget-&gt;KEYPRESSES_FROM_STYLE;
</pre>
<p>Optional, normally false. If this constant method returns a true value, the widget will use style information to invoke named methods on keypresses. When the window's &quot;on_key&quot; event is invoked, the widget will first attempt to look up a style key with the name of the pressed key, including its modifier key prefixes, surrounded by &quot;&lt;angle brackets&gt;&quot;. If this gives the name of a, method prefixed by &quot;key_&quot; then that method is invoked as a special-purpose &quot;on_key&quot; handler. If this does not exist, or does not return true, then the widget's regular &quot;on_key&quot; handler is invoked, if present.</p>
<p>As a special case, space is given the key name &quot;&lt;Space&gt;&quot; instead of being notated by a literal space character in brackets, for neatness of the style information.</p> <h2>UTILITY FUNCTIONS</h2>
<p>The following functions (not methods) are not exported by this package, but intended to be called by widget subclasses fully-qualified.</p> <h3>split_widget_opts</h3>
<pre>   ( $widget, %opts ) = split_widget_opts( $arg );
</pre>
<p>If $arg is an object reference derived from &quot;Tickit::Widget&quot;, return it directly with no extra options.</p>
<p>If $arg is a reference to an unblessed hash, return the &quot;widget&quot; value from it (which must exist), followed by any other keys and values in no particular order.</p>
<p>This function is intended for methods that add an entire collection of child widgets in a single call (for example Tickit::Widget::LinearBox's &quot;add_children&quot;) where the caller wants to override options on specific ones.</p> <h2>EXAMPLES</h2> <h3>A Trivial &quot;Hello, World&quot; Widget</h3>
<p>The following is about the smallest possible &quot;Tickit::Widget&quot; implementation, containing the bare minimum of functionality. It displays the fixed string &quot;Hello, world&quot; at the top left corner of its window.</p>

<pre>   package HelloWorldWidget;
   use base 'Tickit::Widget';
   sub lines {  1 }
   sub cols  { 12 }
   sub render_to_rb
   {
      my $self = shift;
      my ( $rb, $rect ) = @_;
      $rb-&gt;eraserect( $rect );
      $rb-&gt;text_at( 0, 0, &quot;Hello, world&quot; );
   }
   1;
</pre>
<p>The &quot;lines&quot; and &quot;cols&quot; methods tell the container of the widget what its minimum size requirements are, and the &quot;render_to_rb&quot; method actually draws it to the render buffer.</p>
<p>A slight improvement on this would be to obtain the size of the window, and position the text in the centre rather than the top left corner.</p>

<pre>   sub render_to_rb
   {
      my $self = shift;
      my ( $rb, $rect ) = @_;
      my $win = $self-&gt;window;
      $rb-&gt;eraserect( $rect );
      $rb-&gt;text_at( $win-&gt;lines - 1 ) / 2, ( $win-&gt;cols - 12 ) / 2,
         &quot;Hello, world&quot;
      );
   }
</pre> <h3>Reacting To User Input</h3>
<p>If a widget subclass provides an &quot;on_key&quot; method, then this will receive keypress events if the widget's window has the focus. This example uses it to change the pen foreground colour.</p>

<pre>   package ColourWidget;
   use base 'Tickit::Widget';
   my $text = &quot;Press 0 to 7 to change the colour of this text&quot;;
   sub lines { 1 }
   sub cols  { length $text }
   sub render_to_rb
   {
      my $self = shift;
      my ( $rb, $rect ) = @_;
      my $win = $self-&gt;window;
      $rb-&gt;eraserect( $rect );
      $rb-&gt;text_at( $win-&gt;lines - 1 ) / 2, ( $win-&gt;cols - 12 ) / 2,
         &quot;Hello, world&quot;
      );
      $win-&gt;focus( 0, 0 );
   }
   sub on_key
   {
      my $self = shift;
      my ( $args ) = @_;
      if( $args-&gt;type eq &quot;text&quot; and $args-&gt;str =~ m/[0-7]/ ) {
         $self-&gt;set_style( fg =&gt; $args-&gt;str );
         return 1;
      }
      return 0;
   }
   1;
</pre>
<p>The &quot;render_to_rb&quot; method sets the focus at the window's top left corner to ensure that the window always has focus, so the widget will receive keypress events. (A real widget implementation would likely pick a more sensible place to put the cursor).</p>
<p>The &quot;on_key&quot; method then gets invoked for keypresses. It returns a true value to indicate the keys it handles, returning false for the others, to allow parent widgets or the main &quot;Tickit&quot; object to handle them instead.</p>
<p>Similarly, by providing an &quot;on_mouse&quot; method, the widget subclass will receive mouse events within the window of the widget. This example saves a list of the last 10 mouse clicks and renders them with an &quot;X&quot;.</p>

<pre>   package ClickerWidget;
   use base 'Tickit::Widget';
   # In a real Widget this would be stored in an attribute of $self
   my @points;
   sub lines { 1 }
   sub cols  { 1 }
   sub render_to_rb
   {
      my $self = shift;
      my ( $rb, $rect ) = @_;
      $rb-&gt;eraserect( $rect );
      foreach my $point ( @points ) {
         $rb-&gt;text_at( $point-&gt;[0], $point-&gt;[1], &quot;X&quot; );
      }
   }
   sub on_mouse
   {
      my $self = shift;
      my ( $args ) = @_;
      return unless $args-&gt;type eq &quot;press&quot; and $args-&gt;button == 1;
      push @points, [ $args-&gt;line, $args-&gt;col ];
      shift @points while @points &gt; 10;
      $self-&gt;redraw;
   }
   1;
</pre>
<p>This time there is no need to set the window focus, because mouse events do not need to follow the window that's in focus; they always affect the window at the location of the mouse cursor.</p>
<p>The &quot;on_mouse&quot; method then gets invoked whenever a mouse event happens within the window occupied by the widget. In this particular case, the method filters only for pressing button 1. It then stores the position of the mouse click in the @points array, for the &quot;render&quot; method to use.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
