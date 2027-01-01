---
title: "Tk::mega(3)"
name: "tk-mega"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-mega/"
description: "Tk::mega – Perl/Tk support for writing widgets in pure Perl"
---

<p>Tk::mega – Perl/Tk support for writing widgets in pure Perl</p> <h2>SYNOPSIS</h2>
<p>Define the widget's new class name:</p><pre><code>package Tk::MyNewWidget;</code></pre><p>For composite widget classes:</p><p>use base qw/ Tk::container /; # where container is Frame or Toplevel</p><p>For derived widget classes:</p><pre><code>use base qw/ Tk::Derived Tk::DerivedWidget /;</code></pre><p>Install the new widget in Tk's namespace and establish class and instance constructors.</p><pre><code>Construct Tk::Widget 'MyNewWidget';</code></pre><p>sub ClassInit { my ($self, $args) = @_; ... }</p><p>sub Populate { my ($self, $args) = @_; ... }</p><h2>DESCRIPTION</h2>
<p>The goal of the mega-widget support of Perl/Tk is to make it easy to write mega-widgets that obey the same protocol and interface that the Tk core widgets support. <i>For mega-widget sample code please run the </i><b><i>widget</i></b><i> demonstration program and go to the section </i><b><i>Sample Perl Mega-Widgets</i></b><i>.</i></p>
<p>There are two kinds of mega-widgets:</p>
<ul> <li>Composite Widgets <p>A composite widget is composed with one or more existing widgets. The composite widget looks to the user like a simple single widget. A well known example is the file selection box.</p> </li> <li>Derived Widgets <p>A derived widget adds/modifies/removes properties and methods from a single widget (this widget may itself be a mega-widget).</p> </li>
</ul> <h2>MEGA-WIDGET SUPPORT</h2> <h3>Advertise</h3>
<p>Give a subwidget a symbolic name.</p>
<p>Usage:</p>
<p>    <i>$self</i><i></i>-&gt;<b>Advertise</b>(<b>name</b>=&gt;<i></i><i>$widget</i><i></i>);</p>
<p>Gives a subwidget <i>$widget</i><i></i> of the mega-widget <i></i><i>$self</i><i></i> the name <b>name</b>. One can retrieve the reference of an advertised subwidget with the Subwidget method.</p>
<p><b>Comment:</b> Mega-Widget Writers: Please make sure to document the advertised widgets that are intended for <i>public</i> use. If there are none, document this fact, e.g.:</p>

<pre>        =head1 ADVERTISED WIDGETS
        None.
</pre> <h3>Callback</h3>
<p>Invoke a callback specified with an option.</p>
<p>Usage:</p>
<p>    <i>$self</i><i></i>-&gt;<b>Callback</b>(<i>-option</i> ?,<i>args</i> ...?);</p>
<p><b>Callback</b> executes the callback defined with <i>$self</i><i></i>-&gt;<b>ConfigSpecs</b>(<i>-option</i>, [<b>CALLBACK</b>, ...]); If <i>args</i> are given they are passed to the callback. If <i>-option</i> is not defined it does nothing.</p> <h3>ClassInit</h3>
<p>Initialization of the mega-widget class.</p>
<p>Usage:</p>
<p>    <b>sub ClassInit</b> { <i>my ($class, </i><i>$mw</i><i>) = </i><i>@_</i><i>;</i> ... }</p>
<p><b>ClassInit</b> is called once for <i>each</i> MainWindow just before the first widget instance of a class is created in the widget tree of <b>MainWindow</b>.</p>
<p><b>ClassInit</b> is often used to define bindings and/or other resources shared by all instances, e.g., images.</p>
<p>Examples:</p>

<pre> $mw-&gt;bind($class,&quot;&lt;Tab&gt;&quot;, sub { my $w = shift; $w-&gt;Insert(&quot;\t&quot;); $w-&gt;focus; $w-&gt;break});
 $mw-&gt;bind($class,&quot;&lt;Return&gt;&quot;, ['Insert',&quot;\n&quot;]);
 $mw-&gt;bind($class,&quot;&lt;Delete&gt;&quot;,'Delete');
</pre>
<p>Notice that <i>$class</i><i></i> is the class name (e.g. <b>Tk::MyText</b>) and <i></i><i>$mw</i><i></i> is the mainwindow.</p>
<p>Don't forget to call <i>$class</i><i></i>-&gt;<b>SUPER::ClassInit($mw)</b> in <b>ClassInit</b>.</p> <h3>Component</h3>
<p>Convenience function to create subwidgets.</p>
<p>Usage:</p>

<pre>    $cw-&gt;Component('Whatever', 'AdvertisedName',
        -delegate =&gt; ['method1', 'method2', ...],
        ... more widget options ...,
    );
</pre>
<p><b>Component</b> does several things for you with one call:</p>

<p>o Creates the widget</p><p>o Advertises it with a given name (overridden by 'Name' option)</p>
<p>o Delegates a set of methods to this widget (optional)</p> <p>Example:</p>

<pre>    $cw-&gt;Component('Button', 'quitButton', -command =&gt; sub{$mw-&gt;'destroy'});
</pre> <h3>ConfigSpecs</h3>
<p>Defines options and their treatment</p>
<p>Usage:</p>

<pre>    $cw-&gt;ConfigSpecs(
        -option =&gt; [ where, dbname, dbclass, default],
        ...,
        DEFAULT =&gt; [where],
    );
</pre>
<p>Defines the options of a mega-widget and what actions are triggered by configure/cget of an option (see Tk::ConfigSpecs and Tk::Derived for details).</p> <h3>Construct</h3>
<p>Make the new mega-widget known to <b>Tk</b>.</p>
<p>Usage:</p>
<p>    <b>Construct</b> <i>baseclass</i> <b>'Name'</b>;</p>
<p><b>Construct</b> declares the new widget class so that your mega-widget works like normal Perl/Tk widgets.</p>
<p>Examples:</p>
<p>    <b>Construct Tk::Widget</b> <i>'Whatever'</i>;     <b>Construct Tk::Menu</b> <i>'MyItem'</i>;</p>
<p>First example lets one use <i>$widget</i><i></i>-&gt;<b>Whatever</b> to create new <b>Whatever</b> widget.</p>
<p>The second example restricts the usage of the <b>MyItem</b> constructor method to widgets that are derived from <b>Menu</b>: <i>$isamenu</i><i></i>-&gt;<i>MyItem</i>.</p> <h3>CreateArgs</h3>
<p>Process options before any widget is created:</p>
<p>    <b>sub CreateArgs</b> { <i>my ($package, </i><i>$parent</i><i>, </i><i>$args</i><i>) = </i><i>@_</i><i>; ...; return </i><i>@newargs</i><i>;</i> }</p>
<p><i>$package</i><i></i> is the package of the mega-widget (e.g., <b>Tk::MyText</b>, <i></i><i>$parent</i><i></i> the parent of the widget to be created and $args the hash reference to the options specified in the widget constructor call.</p>
<p>Don't forget to call <i>$package</i><i></i>-&gt;<b>SUPER::CreateArgs</b>(<i></i><i>$parent</i><i></i>, <i></i><i>$args</i><i></i>) in <b>CreateArgs</b>.</p> <h3>Delegates</h3>
<p>Redirect a method of the mega-widget to a subwidget of the composite widget</p>
<p>Usage:</p>

<pre>    $cw-&gt;Delegates(
        'method1' =&gt; $subwidget1,
        'method2' =&gt; 'advertived_name',
        ...,
        'Construct' =&gt; $subwidget2,
        'DEFAULT'   =&gt; $subwidget3,
    );
</pre>
<p>The <b>'Construct'</b> delegation has a special meaning. After 'Construct' is delegated all Widget constructors are redirected. E.g. after</p>
<p>    <i>$self</i><i></i>-&gt;<b>Delegates</b>(<b>'Construct'</b>=&gt;<i></i><i>$subframe</i><i></i>);</p>
<p>a <i>$self</i><i></i>-&gt;<b>Button</b> does really a <i></i><i>$subframe</i><i></i>-&gt;<b>Button</b> so the created button is a child of <i></i><i>$subframe</i><i></i> and not <i></i><i>$self</i><i></i>.</p>
<p><b>Comment:</b> Delegates works only with methods that <i>$cw</i><i></i> does not have itself.</p> <h3>InitObject</h3>
<p><i>Note: this method should not, in general, be used, as it has been</i> <i>superceeded by </i><b><i>Populate</i></b><i> and specifying </i><b><i>Tk::Derived</i></b><i> as one of the base</i> <i>classes.</i></p>
<p>Defines construction and interface of derived widgets.</p>
<p>Usage:</p>

<pre>    sub InitObject {
        my ($derived, $args) = @_;
        ...
    }
</pre>
<p>where <i>$derived</i><i></i> is the widget reference of the already created baseclass widget and <i></i><i>$args</i><i></i> is the reference to a hash of <i>-option-value</i> pairs.</p>
<p><b>InitObject</b> is almost identical to Populate method. <b>Populate</b> does some more 'magic' things useful for mega-widgets with several widgets.</p>
<p>Don't forget to call <i>$derived</i><i></i>-&gt;<b>SUPER::InitObject</b>(<i></i><i>$args</i><i></i>) in <b>InitObject</b>.</p> <h3>OnDestroy</h3>
<p>Define a callback invoked when the mega-widget is destroyed.</p>
<p>Usage:</p>
<p>    <i>$widget</i><i></i>-&gt;<b>OnDestroy</b>(<i>callback</i>);</p>
<p><b>OnDestroy</b> installs a callback that's called when a widget is going to to be destroyed. Useful for special cleanup actions. It differs from a normal <b>destroy</b> in that all the widget's data structures are still intact.</p>
<p><b>Comment:</b> This method could be used with any widgets not just for mega-widgets. It's listed here because of its usefulness.</p> <h3>Populate</h3>
<p>Defines construction and interface of the composite widget.</p>
<p>Usage:</p>

<pre>    sub Populate {
        my ($self, $args) = @_;
        ...
    }
</pre>
<p>where <i>$self</i><i></i> is the widget reference of the already created baseclass widget and <i></i><i>$args</i><i></i> is the reference to a hash of <i>-option-value</i> pairs.</p>
<p>Most the other support function are normally used inside the <b>Populate</b> subroutine.</p>
<p>Don't forget to call <i>$cw</i><i></i>-&gt;<b>SUPER::Populate</b>(<i></i><i>$args</i><i></i>) in <b>Populate</b>.</p> <h3>privateData</h3>
<p>Set/get a private hash of a widget to storage composite internal data</p>
<p>Usage:</p>
<p>    <i>$hashref</i><i></i> = <i></i><i>$self</i><i></i>-&gt;<b>privateData</b>();</p>
<p>    <i>$another</i><i></i> = <i></i><i>$self</i><i></i>-&gt;<b>privateData</b>(<i>unique_key</i>|<i>package</i>);</p> <h3>Subwidget</h3>
<p>Get the widget reference of an advertised subwidget.</p>
<p>    <i>@subwidget</i><i></i> = <i></i><i>$cw</i><i></i>-&gt;<b>Subwidget</b>();</p>
<p>    <i>$subwidget</i><i></i> = <i></i><i>$cw</i><i></i>-&gt;<b>Subwidget</b>(<i>name</i>);</p>
<p>    <i>@subwidget</i><i></i> = <i></i><i>$cw</i><i></i>-&gt;<b>Subwidget</b>(<i>name</i> ?,...?);</p>
<p>Returns the widget reference(s) of the subwidget known under the given name(s). Without arguments, return all known subwidgets of <i>$cw</i><i></i>. See Advertise method how to define <i>name</i> for a subwidget.</p>
<p><b>Comment:</b> Mega-Widget Users: Use <b>Subwidget</b> to get <i>only</i> documented subwidgets.</p> <h2>PITFALLS</h2>
<ul> <li>Resource DB class name <p>Some of the standard options use a resource date base class that is not equal to the resource database name. E.g.,</p>  <pre>  Switch:            Name:             Class:
  -padx              padX              Pad
  -activerelief      activeRelief      Relief
  -activebackground  activeBackground  Foreground
  -status            undef             undef
    </pre> <p>One should do the same when one defines one of these options via <b>ConfigSpecs</b>.</p> </li> <li>Method delegation <p>Redirecting methods to a subwidget with <b>Delegate</b> can only work if the base widget itself does have a method with this name. Therefore one can't ``<i>delegate</i>'' any of the methods listed in Tk::Widget. A common problematic method is <b>bind</b>. In this case one as to explicitly redirect the method.</p>  <pre>  sub bind {
      my $self = shift;
      my $to = $self-&gt;privateData-&gt;{'my_bind_target'};
      $to-&gt;bind(@_);
  }
    </pre> </li> <li>privateData <p>Graham Barr wrote: ... It is probably more private than most people think. Not all calls to privateData will return that same HASH reference. The HASH reference that is returned depends on the package it was called from, a different HASH is returned for each package. This allows a widget to hold private data, but then if it is sub-classed the sub-class will get a different HASH and so not cause duplicate name clashes.</p> <p>But privateData does take an optional argument if you want to force which HASH is returned.</p> </li> <li>Scrolled and Composite <p><b>Scrolled</b>(<i>Kind</i>,...) constructor can not be used with <b>Composite</b>. One has to use $cw-&gt;<b>Composite</b>(<b>Scrl</b><i>Kind</i> =&gt; <b>'name'</b>, ...);</p> </li>
</ul> <h2>MISSING</h2>
<p>Of course Perl/Tk does not define support function for all necessities. Here's a short list of things you have to handle yourself:</p>
<ul> <li>No support to define construction-time only options.</li> <li>No support to remove an option that is known to the base widget.</li> <li>It's hard to define <b>undef</b> as fallback for an widget option that is not already <b>undef</b>.</li> <li>Frame in Perl/Tk carries magic and overhead not needed for composite widget class definition.</li> <li>No support methods for bindings that are shared between all widgets of a composite widget (makes sense at all?)</li>
</ul> <h2>KEYWORDS</h2>
<p>mega, composite, derived, widget</p> <h2>SEE ALSO</h2>
<p>Tk::composite Tk::ConfigSpecs Tk::option Tk::callbacks Tk::bind</p>
