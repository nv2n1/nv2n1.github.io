---
title: "Aspect::Library::Listenable(3)"
name: "aspect-library-listenable"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aspect-library-listenable/"
description: "Aspect::Library::Listenable – Observer pattern with events"
---

<p>Aspect::Library::Listenable – Observer pattern with events</p> <h2>SYNOPSIS</h2>
<pre><code>  # The class that we will make listenable
  package Point;
  
  sub new {
     bless { color =&gt; 'blue' }, shift;
  }
  
  sub erase {
      print 'erased!';
  }
  
  sub get_color {
      $_[0]-&gt;{color};
  }
  
  sub set_color {
      $_[0]-&gt;{color} = $_[1];
  }
  
  package main;
  
  use Aspect;
  use Aspect::Library::Listenable;
  
  # Setup the simplest listenable relationship: a signal
  
  # Define the aspect for the listenable relationship
  aspect Listenable =&gt; ( Erase =&gt; call 'Point::erase' );
  
  # Now add a listener
  my $erase_listener = sub { print shift-&gt;as_string };
  add_listener $point, Erase =&gt; $erase_listener;
  
  my $point = Point-&gt;new;
  $point-&gt;erase;
  # prints: "erased! name:Erase, source:Point"
  
  remove_listener $point, Erase =&gt; $erase_listener;
  $point-&gt;erase;
  # prints: "erased!"
  
  # A more complex relationship: listeners get old and new color values
  # and will only be notified if these values are not equal
  aspect Listenable =&gt;
     (Color =&gt; call 'Point::set_color', color =&gt; 'get_color');
  
  add_listener $point, Color =&gt;
     my $color_listener = sub { print shift-&gt;as_string };
  
  $point-&gt;set_color('red');
  # prints: "name:Color, source:Point, color:red, old_color:blue, params:red"
  $point-&gt;set_color('red'); # does not print anything, color unchanged
  
  remove_listener $point, Color =&gt; $color_listener;
  
  # listeners can be callback, as above, or they can be objects
  
  package ColorListener;
  sub new { bless {}, shift }
  sub handle_event_Color { print "new color: ". shift-&gt;color };
  package main;
  
  add_listener $point, Color =&gt; my $object_listener = ColorListener-&gt;new;
  $point-&gt;set_color('green');
  # prints: "new color: green"
  remove_listener $point, Color =&gt; $object_listener;
  
  
  # listeners can also be specific methods on objects
  
  package EraseListener;
  sub new { bless {}, shift }
  sub my_erase_handler { print 'heard an erase event!' }
  package main;
  
  add_listener $point, Color =&gt;
     [my_erase_handler =&gt; my $method_listener = EraseListener-&gt;new]
  $point-&gt;erase;
  # prints: "heard an erase event!"
  remove_listener $point, Color =&gt; $method_listener;</code></pre><h2>DESCRIPTION</h2>
<p>A reusable aspect for implementing the Listenable design pattern. It lets you to define listenables and the events they fire. Then you can add/remove listeners to these listenables. When specific methods of the listenable are called, registered listeners will be notified.</p>
<p>Some examples of use are:</p>
<ul> <li>A timer that allows registration of listeners. They will receive events when the timer fires.</li> <li>In an MVC application, as a mechanism for registering views as listeners of models. Then when models change, views receive events, which they handle by updating the display. Several views can be set as listeners for any event of any model.</li>
</ul>
<p>The Listenable pattern is a variation of the basic Observer pattern:</p>
<dl> 
<dt>1.</dt> 
<dd>Listeners can be attached to specific events fired by a listenable. Listenables can fire several types of events. In the basic Observer pattern, observers are attached to entire observables.</dd> 
<dt>2.</dt> 
<dd>Listeners receive an event as their only parameter. From this event, they can get its name, source, old/new states of the listenable, and any parameters that were sent to the listenable method that fired the event.</dd>
</dl>
<p>Because it is implemented using aspects, there is no change required to the listenable or listener classes. For example, you are not required to fire events after performing interesting state changes in the listenable. The aspect will do this for you.</p> <h2>USING</h2>
<p>Creating listenable relationships between objects is done in two steps. First you must define the relationship between the <i>classes</i>, then you can instantiate the defined relationship between <i>instances</i> of these classes.</p> <h3>DEFINING</h3>
<p>Defining the relationships between classes is done once per program run. This is similar to how methods and classes are defined only once.</p>
<p>Each listenable relationship between classes is defined by one aspect, answering 3 questions:</p>
<dl> 
<dt>1.</dt> 
<dd>What is the name of the event being fired?</dd> 
<dt>2.</dt> 
<dd>What methods on what listenable objects cause events to be fired?</dd> 
<dt>3.</dt> 
<dd>What data will be present in the event object, so that listeners can gather information about the change to the listenable that caused the event to fire? This is optional. The event could carry no data at all, except its name and source.</dd>
</dl>
<p>You create a listenable aspect so:</p>

<pre>  aspect Listenable =&gt; (EVENT_NAME =&gt; POINTCUT, EVENT_DATA)
</pre>
<p>The &quot;EVENT_DATA&quot; part is optional. The three parameters are your answers to the questions above:</p>
<dl> 
<dt>EVENT_NAME</dt> 
<dd>The string event name. A listenable can participate in several listenable aspects, each with a different event name. Another way to describe it, is that a listenable can fire several types of events.</dd> 
<dt>POINTCUT</dt> 
<dd>A pointcut object (Aspect::Pointcut) that selects &quot;hot&quot; methods. After these methods are run, an event will be fired.</dd> 
<dt>EVENT_DATA</dt> 
<dd>Optional hash of keys and values you want to add to the event before it is fired. They key is the string name of the property that will be given to the event, and the value is a string name of a method, on the listenable, that will be called to get the property value. The getter method on the listenable must exist for this to work. If you set &quot;EVENT_DATA&quot;, then change checking will be performed before firing. The event will only be fired, if the event data has changed. If there is no &quot;EVENT_DATA&quot;, the event will always be fired. The &quot;EVENT_DATA&quot; feature is useful for providing listeners with more information about the event. Example: when listening to a selection widget, it may by used for informing listeners of the item selected.</dd>
</dl>
<p>Here is an example of transforming a selector widget, so that it will fire an event, right after it has received a click from the user. Listeners can get the selected index from the event they receive:</p>

<pre>  aspect Listenable =&gt; (
     ItemSelected   =&gt; call 'SelectorWidget::click',
     selected_index =&gt; 'selected_index',
  );
</pre>
<p>This assumes that there exists a method &quot;SelectorWidget::selected_index&quot;, that will return the currently selected item, and a method &quot;click&quot;, called whenever the user clicks the widget. The event will only be fired if the &quot;selected_index&quot; has changed.</p>
<p>Because the aspect should be created only <i>Once</i> during a program run, for each listenable relationship type, there are several options for choosing the place to actually create it:</p>
<ul> <li>In the listenable, outside any methods or in some static initializer</li> <li>In the top level program unit</li> <li>In a Facade over some framework</li> <li>In a new class you create, which must be used by the code adding/removing listeners</li>
</ul>
<p>Now all that is needed is some way to add and remove listener objects, from a specific listenable, so that the event will actually be handled by someone, and not just fired into the void.</p> <h3>ADDING AND REMOVING LISTENERS</h3>
<p>The simplest listener is a &quot;CODE&quot; ref. It can added and removed so:</p>

<pre>  use Aspect::Library::Listenable;
  my $code = sub { print &quot;event!&quot; }
  add_listener $point, Color =&gt; $code;    # add
  $point-&gt;set_color('red');               # $code will be run
  remove_listener $point, Color =&gt; $code; # remove
  $point-&gt;set_color('yellow');            # event will not fire
</pre>
<p>The event object is the only parameter received by the callback.</p>
<p>The other two types of listeners are <i>object</i>, and <i>method</i>:</p>
<dl> 
<dt>1.</dt> 
<dd>Object - the method &quot;handle_event_EVENT_NAME&quot; will be called.</dd> 
<dt>2.</dt> 
<dd>Array ref with two elements- scalar method name and listener object.</dd>
</dl>
<p>When the listener is an object , the method name to be called is computed from the event name by adding &quot;handle_event_&quot; in front of the event name. For example: a car object will call the method &quot;handle_event_FrontLeftDoorOpened&quot; on its listeners that are objects.</p>
<p>When the listener is an array ref (method listener), the method name (1st element) is called on the object (2nd element). When removing this type of listener, you do not remove the array ref but the listener object, i.e. exactly like you remove an object listener.</p>
<p>For method listeners, you can also change the parameter list of the method. Usually, the event is the only parameter to the listener method. By changing the parameter list, you can turn any existing method into a listener method, without changing it.</p>
<p>You change the parameter list, by providing a list of event properties, whose values will become the new parameter list. Here is how to make a &quot;Family::set_father_name&quot; run each time &quot;Person::set_name&quot; is called on the father object:</p>

<pre>  aspect Listenable =&gt; (
     NameChange =&gt; call 'Person::set_name',
     name =&gt; 'name',
  );
  $father = Person-&gt;new;
  $family = Family-&gt;new;
  add_listener $father, NameChange =&gt;
     [set_father_name =&gt; $family, [qw(name)]];
  $father-&gt;set_name('dan'); # $family-&gt;set_father_name('dan') will be called
</pre> <h3>HANDLING EVENTS</h3>
<p>Listener code is called with one parameter: the event. Its class is &quot;Aspect::Listenable::Event&quot;. All events have at least these properties:</p>
<dl> 
<dt>&quot;name&quot;</dt> 
<dd>The name of the event as defined in the aspect.</dd> 
<dt>&quot;source&quot;</dt> 
<dd>The listenable object.</dd> 
<dt>&quot;params&quot;</dt> 
<dd>The event was fired because a method was called. In this property you will find an array ref of the parameters sent to that method.</dd>
</dl>
<p>Besides these properties, you can also access any properties that were defined to be in the event state, when the listenable aspect was created. For each such property, there is another, with &quot;old_&quot; prefixed, which holds the value of the property on the listenable, <i>before</i> the event was fired.</p>
<p>You access properties on the event using getters. To get the new color of a point after a &quot;Color&quot; event:</p>

<pre>  sub handle_event_Color {
     my $event = shift;
     print $event-&gt;color;
  }
</pre> <h2>CAVEATS</h2>
<ul> <li>Only works with hash based objects. May use &quot;Scalar-Footnote&quot; in the future to get around this, or try to keep listeners in the aspect, not the listenable.</li> <li>Supports removing listeners, but not aspects. Aspects will be removed and event will stop firing, but listeners will not be cleaned up from listenables. Setup your aspect only once per relationship type, and call &quot;aspect Listenable...&quot; in a void context.</li>
</ul> <h2>SEE ALSO</h2>
<p>&quot;Class::Listener&quot;, &quot;Class::Observable&quot;. Both are object-oriented solutions to the same problem. Both force you to change the listenable class, by adding the code to fire events inside your &quot;hot&quot; methods.</p> <h2>AUTHORS</h2>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Marcel Grünauer &lt;marcel@cpan.org&gt;</p>
<p>Ran Eilam &lt;eilara@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001 by Marcel Grünauer</p>
<p>Some parts copyright 2009 - 2013 Adam Kennedy.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
