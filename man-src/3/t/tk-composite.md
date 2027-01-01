---
title: "Tk::composite(3)"
name: "tk-composite"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-composite/"
description: "Tk::composite – Defining a new composite widget class"
---

<p>Tk::composite – Defining a new composite widget class</p> <h2>SYNOPSIS</h2>
<pre><code>    package Tk::MyNewWidget;
    use Tk::widgets qw/ list of Tk widgets /;
    use base qw/ Tk::Frame /;    # or Tk::Toplevel
    Construct Tk::Widget 'MyNewWidget';
    sub ClassInit {
        my( $class, $mw ) = @_;
        #... e.g., class bindings here ...
        $class-&gt;SUPER::ClassInit( $mw );
    }
    sub Populate {
        my( $self, $args ) = @_;
        my $flag = delete $args-&gt;{-flag};
        if( defined $flag ) {
            # handle -flag =&gt; xxx which can only be done at create
            # time the delete above ensures that new() does not try
            # and do  $self-&gt;configure( -flag =&gt; xxx );
        }
        $self-&gt;SUPER::Populate( $args );
        $self = $self-&gt;Component( ... );
        $self-&gt;Delegates( ... );
        $self-&gt;ConfigSpecs(
            '-cursor'    =&gt; [ SELF, 'cursor', 'Cursor',   undef ],
            '-something' =&gt; [ METHOD, dbName,  dbClass, default ],
            '-text'      =&gt; [ $label, dbName,  dbClass, default ],
            '-heading'   =&gt; [ {-text =&gt; $head},
                                heading, Heading,  'My Heading' ],
       ); 
   }
   sub something {
       my( $self, $value) = @_;
       if ( @_ &gt; 1 ) {
          # set it
       }
       return # current value
   }
   1;
   __END__
   =head1 NAME
   Tk::Whatever - a whatever widget
   =head1 SYNOPSIS
     use Tk::Whatever;
     $widget = $parent-&gt;Whatever(...);
   =head1 DESCRIPTION
   ...</code></pre><h2>DESCRIPTION</h2>
<p>The intention behind a composite is to create a higher-level widget, sometimes called a &quot;super-widget&quot; or &quot;mega-widget&quot;. Most often, a composite will be built upon other widgets by <b>using</b> them, as opposed to specializing on them. For example, the supplied composite widget <b>LabEntry</b> is <i>made of</i> an <b>Entry</b> and a <b>Label</b>; it is neither a <i>kind-of</i> <b>Label</b> nor is it a <i>kind-of</i> <b>Entry</b>.</p>
<p>Most of the work of a composite widget consistd in creating subwidgets, arranging to dispatch configure options to the proper subwidgets and manage composite-specific configure options.</p> <h2>GLORY DETAILS</h2>
<p>Depending on your Perl/Tk knowledge this section may be enlighting or confusing.</p> <h3>Composite Widget</h3>
<p>Since Perl/Tk is heavilly using an object-oriented approach, it is no suprise that creating a composite goes through a <b>new()</b> method. However, the composite does not normally define a <b>new()</b> method itself: it is usually sufficient to simply inherit it from <b>Tk::Widget</b>.</p>
<p>This is what happens when the composite uses</p>

<pre>    use base qw/ Tk::Frame /;  # or Tk::Toplevel
</pre>
<p>to specify its inheritance chain. To complete the initialisation of the widget, it must call the <b>Construct</b> method from class <b>Widget</b>. That method accepts the name of the new class to create, i.e. the package name of your composite widget:</p>

<pre>    Construct Tk::Widget 'MyNewWidget';
</pre>
<p>Here, <b>MyNewWidget</b> is the package name (aka the widget's <b>class</b>). This will define a constructor method for <b>MyNewWidget</b>, normally named after the widget's class. Instanciating that composite in client code would the look like:</p>

<pre>    $mw = MainWindow-&gt;new;       # creates a top-level MainWindow
    $self = $mw-&gt;MyNewWidget();  # creates an instance of the
                                 # composite widget MyNewWidget
</pre>
<p>Whenever a composite is instanciated in client code, Tk::Widget::new() will be invoked via the widget's class constructor. That <b>new</b> method will call</p>

<pre>    $self-&gt;Populate(\%args);
</pre>
<p>where <i>%args</i><i></i> is the arguments passed to the widget's constructor. Note that <b>Populate</b> receives a <b>reference</b> to the hash array containing all arguments.</p>
<p><b>Populate</b> is typically defined in the composite class (package), which creates the characteristic subwidgets of the class.</p> <h3>Creating Subwidgets</h3>
<p>Subwidget creation happens usually in <b>Populate()</b>. The composite usually calls the subwidget's constructor method either directly, for &quot;private&quot; subwidgets, or indirectly through the <b>Component</b> method for subwidgets that should be advertised to clients.</p>
<p><b>Populate</b> may call <b>Delegates</b> to direct calls to methods of chosen subwidgets. For simple composites, typically most if not all methods are directed to a single subwidget - e.g. <b>ScrListbox</b> directs all methods to the core <b>Listbox</b> so that <i>$composite</i><i></i>-&gt;<b>get</b>(...) calls <i></i><i>$listbox</i><i></i>-&gt;<b>get</b>(...).</p> <h3>Defining mega-widget options</h3>
<p><b>Populate</b> should also call <b>ConfigSpecs()</b> to specify the way that configure-like options should be handled in the composite. Once <b>Populate</b> returns, method <b>Tk::Frame::ConfigDefault</b> walks through the <b>ConfigSpecs</b> entries and populates %$args hash with defaults for options from X resources (<i>.Xdefaults</i>, etc).</p>
<p>When <b>Populate</b> returns to <b>Tk::Widget::new()</b>, a call to <b>$self</b><b></b>-&gt;<i>configure</i>(%$args) is made which sets *all* the options.</p> <h2>SEE ALSO</h2>
<p>Tk::ConfigSpecs Tk::mega Tk::Derived</p>
