---
title: "Tk::callbacks(3)"
name: "tk-callbacks"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-callbacks/"
description: "Tk::callbacks – Specifying code for Tk to call."
---

<p>Tk::callbacks – Specifying code for Tk to call.</p> <h2>SYNOPSIS</h2>
<p>One can specify a callback in one of the following ways:</p><p>Without arguments:</p><pre><code>    ... =&gt; \&amp;subname, ...
    ... =&gt; sub { ... }, ...
    ... =&gt; 'methodname', ...</code></pre><p>or with arguments:</p><pre><code>    ... =&gt; [ \&amp;subname, args ... ], ...
    ... =&gt; [ sub { ... }, args... ], ...
    ... =&gt; [ 'methodname', args... ], ...</code></pre><h2>DESCRIPTION</h2>
<p>Perl/Tk has a callback, where Tcl/Tk has a command string (i.e. a fragment of Tcl to be executed). A perl/Tk callback can take one of the following basic forms:</p>
<ul> <li>Reference to a subroutine &quot;\&amp;subname&quot;</li> <li>Anonymous subroutine (closure) &quot;sub { ... }&quot;</li> <li>A method name 'methodname'</li>
</ul>
<p>Any of these can be provided with arguments by enclosing them and the arguments in <b>[]</b>. Here are some examples:</p>
<p><i>$mw</i><i></i>-&gt;<b>bind</b>(<i></i><i>$class</i><i>,</i> <b>&quot;&lt;Delete&gt;&quot; =&gt; 'Delete'</b>);</p>
<p>This will call <i>$widget</i><i></i>-&gt;<b>Delete</b>, the <i></i><i>$widget</i><i></i> being provided (by bind) as the one where the Delete key was pressed.</p>
<p>While having bind provide a widget object for you is ideal in many cases it can be irritating in others. Using the list form this behaviour can be modified:</p>
<p><i>$a</i><i></i>-&gt;<b>bind</b>(<b>&quot;&lt;Delete&gt;&quot;</b>,[<i></i><i>$b</i><i></i> =&gt; 'Delete']);</p>
<p>because the first element <i>$b</i><i></i> is an object bind will call <i></i><i>$b</i><i></i>-&gt;<b>Delete</b>.</p>
<p>Note that method/object ordering only matters for &quot;bind&quot; callbacks, the auto-quoting in perl5.001 makes the first of these a little more readable:</p>

<pre>    $w-&gt;configure(-yscrollcommand =&gt; [ set =&gt; $ysb]);
    $w-&gt;configure(-yscrollcommand =&gt; [ $ysb =&gt; 'set' ]);
</pre>
<p>but both will call $ysb-&gt;set(args provided by Tk)</p>
<p>Another use of arguments allows you to write generalized methods which are easier to re-use:</p>

<pre>    $a-&gt;bind(&quot;&lt;Next&gt;&quot;,['Next','Page']);
    $a-&gt;bind(&quot;&lt;Down&gt;&quot;,['Next','Line']);
</pre>
<p>This will call $a-&gt;<i>Next</i>('Page') or $a-&gt;<i>Next</i>('Line') respectively.</p>
<p>Note that the contents of the &quot;[]&quot; are evaluated by perl when the callback is created. It is often desirable for the arguments provided to the callback to depend on the details of the event which caused it to be executed. To allow for this callbacks can be nested using the Ev(...) &quot;constructor&quot;. Ev(...) inserts callback objects into the argument list. When perl/Tk glue code is preparing the argument list for the callback it is about to call it spots these special objects and recursively applies the callback process to them.</p> <h2>EXAMPLES</h2>
<pre>    $entry-&gt;bind('&lt;Return&gt;' =&gt; [$w , 'validate', Ev(['get'])]);
    $toplevel-&gt;bind('all', '&lt;Visibility&gt;', [\&amp;unobscure, Ev('s')]);
    $mw-&gt;bind($class, '&lt;Down&gt;', ['SetCursor', Ev('UpDownLine',1)]);
</pre> <h2>SEE ALSO</h2>
<p>Tk::bind Tk::after Tk::options Tk::fileevent</p> <h2>KEYWORDS</h2>
<p>callback, closure, anonymous subroutine, bind</p>
