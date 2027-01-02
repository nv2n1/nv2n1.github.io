---
title: "Tk::HistEntry(3)"
name: "tk-histentry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-histentry/"
description: "Tk::HistEntry – Entry widget with history capability"
---

<p>Tk::HistEntry – Entry widget with history capability</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::HistEntry;
    $hist1 = $top-&gt;HistEntry(-textvariable =&gt; \$var1);
    $hist2 = $top-&gt;SimpleHistEntry(-textvariable =&gt; \$var2);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Tk::HistEntry&quot; defines entry widgets with history capabilities. The widgets come in two flavours:</p>
<dl> 
<dt>&quot;HistEntry&quot; (in package &quot;Tk::HistEntry::Browse&quot;) - with associated browse entry</dt> 
 
<dt>&quot;SimpleHistEntry&quot; (in package &quot;Tk::HistEntry::Simple&quot;) - plain widget without browse entry</dt> 

</dl>
<p>The user may browse with the <b>Up</b> and <b>Down</b> keys through the history list. New history entries may be added either manually by binding the <b>Return</b> key to <b>historyAdd()</b> or automatically by setting the <b>-command</b> option.</p> <h2>OPTIONS</h2>
<p><b>HistEntry</b> is an descendant of <b>BrowseEntry</b> and thus supports all of its standard options.</p>
<p><b>SimpleHistEntry</b> is an descendant of <b>Entry</b> and supports all of the <b>Entry</b> options.</p>
<p>In addition, the widgets support following specific options:</p>
<dl> 
<dt><b>-textvariable</b> or <b>-variable</b></dt> 
<dd>Variable which is tied to the HistEntry widget. Either <b>-textvariable</b> (like in Entry) or <b>-variable</b> (like in BrowseEntry) may be used.</dd> 
<dt><b>-command</b></dt> 
<dd>Specifies a callback, which is executed when the Return key was pressed or the <b>invoke</b> method is called. The callback reveives three arguments: the reference to the HistEntry widget, the current textvariable value and a boolean value, which tells whether the string was added to the history list (e.g. duplicates and empty values are not added to the history list).</dd> 
<dt><b>-dup</b></dt> 
<dd>Specifies whether duplicate entries are allowed in the history list. Defaults to true.</dd> 
<dt><b>-bell</b></dt> 
<dd>If set to true, rings the bell if the user tries to move off of the history or if a search was not successful. Defaults to true.</dd> 
<dt><b>-limit</b></dt> 
<dd>Limits the number of history entries. Defaults to unlimited.</dd> 
<dt><b>-match</b></dt> 
<dd>Turns auto-completion on.</dd> 
<dt><b>-case</b></dt> 
<dd>If set to true a true value, then be case sensitive on auto-completion. Defaults to 1.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>historyAdd(</b>[<i>string</i>]<b>)</b></dt> 
<dd>Adds string (or the current textvariable value if not set) manually to the history list. <b>addhistory</b> is an alias for <b>historyAdd</b>. Returns the added string or undef if no addition was made.</dd> 
<dt><b>invoke(</b>[<i>string</i>]<b>)</b></dt> 
<dd>Invokes the command specified with <b>-command</b>.</dd> 
<dt><b>history(</b>[<i>arrayref</i>]<b>)</b></dt> 
<dd>Without argument, returns the current history list. With argument (a reference to an array), replaces the history list.</dd> 
<dt><b>historySave(</b><i>file</i><b>)</b></dt> 
<dd>Save the history list to the named file.</dd> 
<dt><b>historyMergeFromFile(</b><i>file</i><b>)</b></dt> 
<dd>Merge the history list from the named file to the end of the current history list of the widget.</dd> 
<dt><b>historyReset</b></dt> 
<dd>Remove all entries from the history list.</dd>
</dl> <h2>KEY BINDINGS</h2>
<dl> 
<dt><b>Up</b>, <b>Control-p</b></dt> 
<dd>Selects the previous history entry.</dd> 
<dt><b>Down</b>, <b>Control-n</b></dt> 
<dd>Selects the next history entry.</dd> 
<dt><b>Meta-&lt;</b>, <b>Alt-&lt;</b></dt> 
<dd>Selects first entry.</dd> 
<dt><b>Meta-&gt;</b>, <b>Alt-&gt;</b></dt> 
<dd>Selects last entry.</dd> 
<dt><b>Control-r</b></dt> 
<dd>The current content of the widget is searched backward in the history.</dd> 
<dt><b>Control-s</b></dt> 
<dd>The current content of the widget is searched forward in the history.</dd> 
<dt><b>Return</b></dt> 
<dd>If <b>-command</b> is set, adds current content to the history list and executes the associated callback.</dd>
</dl> <h2>EXAMPLE</h2>
<p>This is an simple example for Tk::HistEntry. More examples can be found in the t and examples directories of the source distribution.</p>

<pre>    use Tk;
    use Tk::HistEntry;
    $top = new MainWindow;
    $he = $top-&gt;HistEntry(-textvariable =&gt; \$foo,
                          -command =&gt; sub {
                              # automatically adds $foo to history
                              print STDERR &quot;Do something with $foo\n&quot;;
                          })-&gt;pack;
    $b = $top-&gt;Button(-text =&gt; 'Do it',
                      -command =&gt; sub { $he-&gt;invoke })-&gt;pack;
    MainLoop;
</pre>
<p>If you like to not depend on the installation of Tk::HistEntry, you can write something like this:</p>

<pre>    $Entry = &quot;Entry&quot;; # default Entry widget
    eval {
        # try loading the module, otherwise $Entry is left to the value &quot;Entry&quot;
        require Tk::HistEntry;
        $Entry = &quot;SimpleHistEntry&quot;;
    };
    $entry = $mw-&gt;$Entry(-textvariable =&gt; \$res)-&gt;pack;
    $entry-&gt;bind(&quot;&lt;Return&gt;&quot; =&gt; sub {
                                   # check whether the historyAdd method is
                                   # known to the widget
                                   if ($entry-&gt;can('historyAdd')) {
                                       $entry-&gt;historyAdd;
                                   }
                               });
</pre>
<p>In this approach the history lives in an array variable. Here the entry widget does not need to be permanent, that is, it is possible to destroy the containing window and restore the history again:</p>

<pre>    $Entry = &quot;Entry&quot;;
    eval {
        require Tk::HistEntry;
        $Entry = &quot;HistEntry&quot;;
    };
    $entry = $mw-&gt;$Entry(-textvariable =&gt; \$res)-&gt;pack;
    if ($entry-&gt;can('history') &amp;&amp; @history) {
        $entry-&gt;history(\@history);
    }
    # Later, after clicking on a hypothetical &quot;Ok&quot; button:
    if ($res ne &quot;&quot; &amp;&amp; $entry-&gt;can('historyAdd')) {
        $entry-&gt;historyAdd($res);
        @history = $entry-&gt;history;
    }
</pre> <h2>BUGS/TODO</h2>
<pre> - C-s/C-r do not work as nice as in gnu readline
 - use -browsecmd from Tk::BrowseEntry
 - use Tie::Array if present
</pre> <h2>AUTHOR</h2>
<p>Slaven Rezic &lt;slaven@rezic.de&gt;</p> <h2>CREDITS</h2>
<p>Thanks for Jason Smith &lt;smithj4@rpi.edu&gt; and Benny Khoo &lt;kkhoo1@penang.intel.com&gt; for their suggestions. The auto-completion code is stolen from Tk::IntEntry by Dave Collins &lt;Dave.Collins@tiuk.ti.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997, 2000, 2001, 2003, 2008, 2016, 2017 Slaven Rezic. All rights reserved. This package is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
