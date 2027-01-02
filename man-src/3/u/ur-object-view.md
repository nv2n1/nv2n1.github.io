---
title: "UR::Object::View(3)"
name: "ur-object-view"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-view/"
description: "UR::Object::View – a base class for \"views\" of UR::Objects"
---

<p>UR::Object::View – a base class for &quot;views&quot; of UR::Objects</p> <h2>SYNOPSIS</h2>
<pre><code>  $object = Acme::Product-&gt;get(1234);
  ## Acme::Product::View::InventoryHistory::Gtk2
  $view = $object-&gt;create_view(
    perspective         =&gt; 'inventory history',
    toolkit             =&gt; 'gtk2',              
  );
  $widget = $view-&gt;widget();    # returns the Gtk2::Widget itself directly
  $view-&gt;show();                # puts the widget in a Gtk2::Window and shows everything
  
  ##
  $view = $object-&gt;create_view(
    perspective         =&gt; 'inventory history',
    toolkit             =&gt; 'xml',              
  );
  $widget = $view-&gt;widget();    # returns an arrayref with the xml string reference, and the output filehandle (stdout) 
  $view-&gt;show();                # prints the current xml content to the handle
  
  $xml = $view-&gt;content();     # returns the XML directly
  
  ##
  
  $view = $object-&gt;create_view(
    perspective         =&gt; 'inventory history',
    toolkit             =&gt; 'html',              
  );
  $widget = $view-&gt;widget();    # returns an arrayref with the html string reference, and the output filehandle (stdout) 
  $view-&gt;show();                # prints the html content to the handle
  
  $html = $view-&gt;content();     # returns the HTML text directly</code></pre><h2>USAGE API</h2>
<dl> 
<dt>create</dt> 
<dd>The constructor requires that the subject_class_name, perspective, and toolkit be set. Most concrete subclasses have perspective and toolkit set as constant. <p>Producing a view object does not &quot;render&quot; the view, just creates an interface for controlling the view, including encapsualting its creation.</p> <p>The subject can be set later and changed. The aspects viewed may be constant for a given perspective, or mutable, depending on how flexible the of the perspective logic is.</p> </dd> 
<dt>show</dt> 
<dd>For stand-alone views, this puts the view widget in its a window. For views which are part of a larger view, this makes the view widget visible in the parent.</dd> 
<dt>hide</dt> 
<dd>Makes the view invisible. This means hiding the window, or hiding the view widget in the parent widget for subordinate views.</dd> 
<dt>show_modal</dt> 
<dd>This method shows the view in a window, and only returns after the window is closed. It should only be used for views which are a full interface capable of closing itself when done.</dd> 
<dt>widget</dt> 
<dd>Returns the &quot;widget&quot; which renders the view. This is built lazily on demand. The actual object type depends on the toolkit named above. This method might return HTML text, or a Gtk object. This can be used directly, and is used internally by show/show_modal. <p>(Note: see UR::Object::View::Toolkit::Text for details on the &quot;text&quot; widget, used by HTML/XML views, etc. This is just the content and an I/O handle to which it should stream.)</p> </dd> 
<dt>delete</dt> 
<dd>Delete the view (along with the widget(s) and infrastructure underlying it).</dd>
</dl> <h2>CONSTRUCTION PROPERTIES (CONSTANT)</h2>
<p>The following three properties are constant for a given view class. They determine which class of view to construct, and must be provided to <b>create()</b>.</p>
<dl> 
<dt>subject_class_name</dt> 
<dd>The class of subject this view will view. Constant for any given view, but this may be any abstract class up-to UR::Object itself.</dd> 
<dt>perspective</dt> 
<dd>Used to describe the layout logic which gives logical content to the view.</dd> 
<dt>toolkit</dt> 
<dd>The specific (typically graphical) toolkit used to construct the UI. Examples are Gtk, Gkt2, Tk, HTML, XML.</dd>
</dl> <h2>CONFIGURABLE PROPERTIES</h2>
<p>These methods control which object is being viewed, and what properties of the object are viewed. They can be provided at construction time, or afterward.</p>
<dl> 
<dt>subject</dt> 
<dd>The particular &quot;model&quot; object, in MVC parlance, which is viewed by this view. This value may change</dd> 
<dt>aspects / add_aspect / remove_aspect</dt> 
<dd>Specifications for properties/methods of the subject which are rendered in the view. Some views have mutable aspects, while others merely report which aspects are revealed by the perspective in question. <p>An &quot;aspect&quot; is some characteristic of the &quot;subject&quot; which is rendered in the view. Any property of the subject is usable, as is any method.</p> </dd>
</dl> <h2>IMPLEMENTATION INTERFACE</h2>
<p>When writing new view logic, the class name is expected to follow a formula:</p>

<pre>     Acme::Rocket::View::FlightPath::Gtk2
     \          /           \    /      \
     subject class name    perspective  toolkit
</pre>
<p>The toolkit is expected to be a single word. The perspective is everything before the toolkit, and after the last 'View' word. The subject_class_name is everything to the left of the final '::View::'.</p>
<p>There are three methods which require an implementation, unless the developer inherits from a subclass of UR::Object::View which provides these methods:</p>
<dl> 
<dt>_create_widget</dt> 
<dd>This creates the widget the first time -&gt;<b>widget()</b> is called on a view. <p>This should be implemented in a given perspective/toolkit module to actually create the GUI using the appropriate toolkit.</p> <p>It will be called before the specific subject is known, so all widget creation which is subject-specific should be done in <b>_bind_subject()</b>. As such it typically only configures skeletal aspects of the view.</p> </dd> 
<dt>_bind_subject</dt> 
<dd>This method is called when the subject is set, or when it is changed, or unset. It updates the widget to reflect changes to the widget due to a change in subject. <p>This method has a default implementation which does a general subscription to changes on the subject. It probably does not need to be overridden in custom views. Implementations which _do_ override this should take an undef subject, and be sure to un-bind a previously existing subject if there is one set.</p> </dd> 
<dt>_update_view_from_subject</dt> 
<dd>If and when the property values of the subject change, this method will be called on all views which render the changed aspect of the subject.</dd> 
<dt>_update_subject_from_view</dt> 
<dd>When the widget changes, it should call this method to save the UI changes to the subject. This is not applicable to read-only views.</dd>
</dl> <h2>OTHER METHODS</h2>
<dl> 
<dt>_toolkit_package</dt> 
<dd>This method is useful to provide generic toolkit-based services to a view, using a toolkit agnostic API. It can be used in abstract classes which, for instance, want to share logic for a given perspective across toolkits. <p>The toolkit class related to a view is responsible for handling show/hide logic, etc. in the base UR::Object::View class.</p> <p>Returns the name of a class which is derived from UR::Object::View::Toolkit which implements certain utility methods for views of a given toolkit.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>$o = Acme::Product-&gt;get(1234);</p>
<p>$v = Acme::Product::View::InventoryHistory::HTML-&gt;<b>create()</b>; $v-&gt;add_aspect('outstanding_orders'); $v-&gt;show;</p>
