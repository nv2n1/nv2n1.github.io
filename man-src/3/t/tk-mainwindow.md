---
title: "Tk::MainWindow(3)"
name: "tk-mainwindow"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-mainwindow/"
description: "Tk::MainWindow – Root widget of a widget tree"
---

<p>Tk::MainWindow – Root widget of a widget tree</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk;
    my $mw = MainWindow-&gt;new( ... options ... );
    my $this = $mw-&gt;ThisWidget -&gt; pack ;
    my $that = $mw-&gt;ThatWidget;
    ...
    MainLoop;</code></pre><h2>DESCRIPTION</h2>
<p>Perl/Tk applications (which have windows associated with them) create one or more <b>MainWindow</b>s which act as the containers and parents of the other widgets.</p>
<p><b>Tk::MainWindow</b> is a special kind of Toplevel widget. It is the root of a widget tree. Therefore &quot;$mw-&gt;Parent&quot; returns &quot;undef&quot;.</p>
<p>The default title of a MainWindow is the basename of the script (actually the Class name used for options lookup, i.e. with basename with inital caps) or 'Ptk' as the fallback value. If more than one MainWindow is created or several instances of the script are running at the same time the string &quot; #n&quot; is appended where the number &quot;n&quot; is set to get a unique value.</p>
<p>Unlike the standard Tcl/Tk's wish, perl/Tk allows you to create several MainWindows. When the <i>last</i> <b>MainWindow</b> is destroyed the Tk eventloop exits (the eventloop is entered with the call of &quot;MainLoop&quot;). Various resources (bindings, fonts, images, colors) are maintained or cached for each MainWindow, so each MainWindow consumes more resources than a Toplevel. However multiple MainWindows can make sense when the user can destroy them independently.</p> <h2>METHODS</h2>
<p>You can apply all methods that a Toplevel widget accepts.</p>
<p>The method <i>$w</i><i></i>-&gt;<b>MainWindow</b> applied to any widget will return the <b>MainWindow</b> to which the widget belongs (the MainWindow belongs to itself).</p> <h2>MISSING</h2>
<p>Documentation is incomplete. Here are <i>some</i> missing items that should be explained in more detail:</p>
<ul> <li>The new mechanism for MainWindows is slightly different to other widgets.</li> <li>There no explanation about what resources are bound to a MainWindow (e.g., ClassInit done per MainWindow)</li> <li>Passing of command line options to override or augment arguments of the &quot;new&quot; method (see Tk::CmdLine).</li>
</ul> <h2>SEE ALSO</h2>
<p>Tk::Toplevel Tk::CmdLine</p>
