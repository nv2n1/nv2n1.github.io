---
title: "Tk::Error(3)"
name: "tk-error"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-error/"
description: "Tk::Error – Method invoked to process background errors"
---

<p>Tk::Error – Method invoked to process background errors</p> <h2>SYNOPSIS</h2>
<p>Customization:</p><pre><code>    require Tk::ErrorDialog;</code></pre><p>or</p><pre><code>    sub Tk::Error
    {
      my ($widget,$error,@locations) = @_;
      ...
    }</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Tk::Error</b> method is invoked by perl/Tk when a background error occurs. Two possible implementations are provided in the distribution and individual applications or users can (re)define a <b>Tk::Error</b> method (e.g. as a perl sub) if they wish to handle background errors in some other manner.</p>
<p>A background error is one that occurs in a command that didn't originate with the application. For example, if an error occurs while executing a callback specified with a bind or a after command, then it is a background error. For a non-background error, the error can simply be returned up through nested subroutines until it reaches the top-level code in the application; then the application can report the error in whatever way it wishes. When a background error occurs, the unwinding ends in the Tk library and there is no obvious way for Tk to report the error.</p>
<p>When Tk detects a background error, it saves information about the error and invokes the <b>Tk::Error</b> method later when Tk is idle.</p>
<p><b>Tk::Error</b> is invoked by perl/Tk as if by the perl code:</p>
<p>    <i>$mainwindow</i><i></i>-&gt;<b>Tk::Error</b>(<i>&quot;error message&quot;</i>, <i>location ...</i>);</p>
<p><i>$mainwindow</i><i></i> is the <b>MainWindow</b> associated with widget which detected the error, <i>&quot;error message&quot;</i> is a string describing the error that has been detected, <i>location</i> is a list of one or more &quot;locations&quot; which describe the call sequence at the point the error was detected.</p>
<p>The locations are a typically a mixture of perl location reports giving script name and line number, and simple strings describing locations in core Tk or perl/Tk C code.</p>
<p>Tk will ignore any result returned by the <b>Tk::Error</b> method. If another error occurs within the <b>Tk::Error</b> method (for example if it calls <b>die</b>) then Tk reports this error itself by writing a message to stderr (this is to avoid infinite loops due to any bugs in <b>Tk::Error</b>).</p>
<p>If several background errors accumulate before <b>Tk::Error</b> is invoked to process them, <b>Tk::Error</b> will be invoked once for each error, in the order they occurred. However, if <b>Tk::Error</b> calls <b>Tk-&gt;break</b>, then any remaining errors are skipped without calling <b>Tk::Error</b>.</p>
<p>The <b>Tk</b> module includes a default <b>Tk::Error</b> subroutine that simply reports the error on stderr.</p> <h2>Tk::ErrorDialog</h2>
<p>An alternate definition is provided via:</p>
<p>    &quot;require Tk::ErrorDialog;&quot;</p>
<p>that posts a dialog box containing the error message and offers the user a chance to see a stack trace showing where the error occurred.</p>
<p>This is an OO implementation of the Tcl/Tk command <b>bgerror</b>, with a twist: since there is only one <b>ErrorDialog</b> widget, you aren't required to invoke the constructor to create it; it will be created automatically when the first background error occurs. However, in order to configure the <i>-cleanupcode</i> and <i>-appendtraceback</i> <b>ErrorDialog</b> options you must call the constructor and create it manually.</p>
<p>The <b>ErrorDialog</b> object essentially consists of two subwidgets: a <b>Dialog</b> widget to display the background error and a <b>Text</b> widget for the traceback information. If required, you can invoke various widget methods to customize these subwidgets - their advertised names are described below.</p>
<p>    <i>$mw</i><i></i>-&gt;<b>ErrorDialog</b>(-cleanupcode =&gt; <i>code</i>, -appendtraceback =&gt; <i>bool</i>);</p>
<p>$mw is a window reference.</p>
<p><i>code</i> is a CODE reference if special post-background error processing is required (default is undefined). The callback subroutine is called with @_ having the same arguments that <b>Tk::Error</b> was invoked with.</p>
<p><i>bool</i> is a boolean indicating whether or not to append successive tracebacks (default is 1, do append).</p> <h3>Advertised ErrorDialog widgets</h3>
<p><i>error_dialog</i> is the Dialog widget reference.</p>
<p><i>text</i> is the Text widget reference containing the traceback information.</p> <h2>BUGS</h2>
<p>If <b>after</b> or <b>fileevent</b> are not invoked as methods of a widget then perl/Tk is unable to provide a <i>$mainwindow</i><i></i> argument. To support such code from earlier versions of perl/Tk perl/Tk therefore calls <b>Tk::Error</b> with string 'Tk' instead: <b>Tk-&gt;Tk::Error\(...\)</b>. In this case the <b>Tk::Error</b> in <b>Tk::ErrorDialog</b> and similar implementations cannot &quot;popup&quot; a window as they don't know which display to use. A mechanism to supply <i>the</i> <b>MainWindow</b> in applications which only have one (a very common case) should be provided.</p> <h2>SEE ALSO</h2>
<p>Tk::bind Tk::after Tk::fileevent</p> <h2>KEYWORDS</h2>
<p>background error, reporting</p>
