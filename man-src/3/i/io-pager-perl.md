---
title: "IO::Pager::Perl(3)"
name: "io-pager-perl"
section: "3"
letter: "i"
url: "/docs/linux/man/3-io-pager-perl/"
description: "IO::Pager::Perl – Page text a screenful at a time, like more or less"
---

<p>IO::Pager::Perl – Page text a screenful at a time, like more or less</p> <h2>SYNOPSIS</h2>
<pre><code>    use Term:ReadKey; #Optional, but recommended
    use IO::Pager::Perl;
    my $t = IO::Pager::Perl-&gt;new( rows =&gt; 25, cols =&gt; 80 );
    $t-&gt;add_text( $text );
    $t-&gt;more();</code></pre><h2>DESCRIPTION</h2>
<p>This is a module for paging through text one screenful at a time. It supports the features you expect using the shortcuts you expect.</p>
<p>IO::Pager::Perl is an enhanced fork of Term::Pager.</p> <h2>USAGE</h2> <h3>Create the Pager</h3>
<pre>    $t = IO::Pager::Perl-&gt;new( option =&gt; value, ... );
</pre>
<p>If no options are specified, sensible default values will be used. The following options are recognized, and shown with the default value:</p>
<dl> 
<dt><i>rows</i> =&gt;25?</dt> 
<dd>The number of rows on your terminal. The terminal is queried directly with Term::ReadKey if loaded or &quot;stty&quot; or &quot;tput&quot;, and if these fail it defaults to 25.</dd> 
<dt><i>cols</i> =&gt;80?</dt> 
<dd>The number of columns on your terminal. The terminal is queried directly with Term::ReadKey if loaded or &quot;stty&quot; or &quot;tput&quot;, and if these fail it defaults to 80.</dd> 
<dt><i>speed</i> =&gt;38400?</dt> 
<dd>The speed (baud rate) of your terminal. The terminal is queried directly with Term::ReadKey if loaded or &quot;stty&quot;, and if these fail it defaults to a sensible value.</dd> 
<dt><i>eof</i> =&gt;0</dt> 
<dd>Exit at end of file.</dd> 
<dt><i>fold</i> =&gt;1</dt> 
<dd>Fold long lines with Text::Wrap.</dd> 
<dt><i>lineNo</i> =&gt;0</dt> 
<dd>If true, line numbering is added to the output.</dd> 
<dt><i>pause</i> =&gt;0</dt> 
<dd>If defined, the pager will pause when the this character sequence is encountered in the input text. Set to ^L i.e; &quot;\cL&quot; to mimic traditional behavior of &quot;1&quot; in more.</dd> 
<dt><i>raw</i> =&gt;0</dt> 
<dd>Pass control characters from input unadulterated to the terminal. By default, chracters other than tab and newline will be converted to caret notation e.g; ^@ for null or ^L for form feed.</dd> 
<dt><i>scrollBar</i> =&gt;0</dt> 
 
<dt><b>--scrollbar</b></dt> 
<dd>Display an interactive scrollbar in the right-most column.</dd> 
<dt><i>squeeze</i> =&gt;0</dt> 
<dd>Collapse multiple blank lines into one.</dd> 
<dt><i>statusCol</i> =&gt;0</dt> 
<dd>Add a column with markers indicating which row match a search expression.</dd> 
<dt><i>visualBell</i> =&gt;0</dt> 
<dd>Flash the screen when beeping.</dd>
</dl>
<p><i>Accessors</i></p>
<p>There are accessors for all of the above properties, however those for rows, cols, speed, fold and squeeze are read only.</p>

<pre>  #Is visualBell set?
  $t-&gt;visualBell();
  #Enable line numbering
  $t-&gt;lineNo(1);
</pre> <h3>Adding Text</h3>
<p>You will need some text to page through. You can specify text as as a parameter to the constructor:</p>

<pre>    text =&gt; $text
</pre>
<p>Or even add text later:</p>

<pre>    $t-&gt;add_text( $text );
</pre>
<p>If you wish to continuously add text to the pager, you must setup your own event loop, and indicate to &quot;more&quot; that it should relinquish control e.g;</p>

<pre>    eval{
        while( $t-&gt;more(RT=&gt;.05) ){
          ...
          $t-&gt;add_text(&quot;More text to page&quot;);
        }
    };
</pre>
<p>The eval block captures the exception thrown upon termination of the pager so that your own program may continue. The <i>RT</i> parameter indicates that you wish to provide content in real time. This value is also passed to &quot;ReadKey&quot; in Term::ReadKey as the maximum blocking time per keypress and should be between 0 and 1, with larger values trading greater interface responsiveness for slight delays in output. A value of -1 may also be used to request non-blocking polls, but likely will not behave as you would hope.</p>
<p>NOTE: If Term::ReadKey is not loaded but RT is true, screen updates will only occur on keypress.</p>
<p><i>Callback</i></p>
<p>You can also pass a code reference to the <i>text</i> attribute of the constructor which will be called when reaching the &quot;end of file&quot;; consequently, it is not possible to set the <i>eof</i> flag to exit at end of file if doing so.</p>

<pre>    $t-&gt;new( text=&gt;sub{ } ); #eof=&gt;0 is implied
</pre>
<p>Alternatively, you may supply a reference to a two element array. The first is an initial chunk of text to load, and the second the callback.</p>

<pre>    #Fibonacci
    my($m, $n)=(1,1);
    $t-&gt;new( text=&gt; [&quot;1\n&quot;, sub{ ($m,$n)=($n,$m+$n); return &quot;$n\n&quot;} ] );
</pre> <h3>User Interface</h3>
<p>There are multiple special bookmarks (marks) that can be used in navigation.</p>
<dl> 
<dt>^ Beginning of file</dt> 
 
<dt>$ End of file</dt> 
 
<dt>' Previous location</dt> 
 
<dt>&quot; List user-created marks</dt> 

</dl>
<p>&quot;add_text&quot; will automatically create special numeric marks when it encounters a special character sequence, allowing the user to jump to predetermined points in the buffer. Sequence that match the following regular expression</p>

<pre>     /\cF\c]\cL\cE \[(\d+)\// #e.g; ^F^]^L^E [3/4]
</pre>
<p>will have marks matching $1 created that point at the line of the buffer the sequence occurs on.</p> <h2>CUSTOMIZATION</h2> <h3>add_func</h3>
<p>It is possible to extend the features of IO::Pager::Perl by supplying the &quot;add_func&quot; method with a hash of character keys and callback values to be invoked upon matching keypress; where \c? represents Control-? and \e? represents Alt-? The existing mappings are listed below, and lengthier descriptions are available in tp.</p>
<p><i>General</i></p>
<dl> 
<dt>&amp;help - &quot;h&quot; or &quot;H&quot;</dt> 
 
<dt>&amp;close - &quot;q&quot; or &quot;Q&quot; or &quot;:q&quot; or &quot;:Q&quot;</dt> 
 
<dt>&amp;refresh - &quot;r&quot; or &quot;C-l&quot; or &quot;C-R&quot;</dt> 
 
<dt>&amp;flush_buffer - &quot;R&quot;</dt> 
 
<dt>&amp;write_buffer - &quot;:w&quot;</dt> 
 
<dt>&amp;open_file - &quot;:e&quot;</dt> 

</dl>
<p><i>Navigation</i></p>
<dl> 
<dt>&amp;downline - &quot;ENTER&quot; or &quot;e&quot; or &quot;j&quot; or &quot;J&quot; or &quot;C-e&quot; or &quot;C-n&quot; or &quot;down arrow&quot;</dt> 
 
<dt>&amp;downhalf - &quot;d&quot; or &quot;C-d&quot;</dt> 
 
<dt>&amp;downpage - &quot;SPACE&quot; &quot;f&quot; or &quot;z&quot; or &quot;C-f&quot; or &quot;C-v&quot; or &quot;M-space&quot; or &quot;PgDn&quot;</dt> 
 
<dt>&amp;uppage - &quot;b&quot; or &quot;w&quot; or &quot;C-b&quot; or &quot;M-v&quot; or &quot;PgUp&quot;</dt> 
 
<dt>&amp;uphalf - &quot;u&quot; or &quot;C-u&quot;</dt> 
 
<dt>&amp;upline - &quot;k&quot; or &quot;y&quot; or &quot;K&quot; or &quot;Y&quot; or &quot;C-K&quot; or &quot;C-P&quot; or &quot;C-Y&quot; or &quot;up arrow&quot;</dt> 
 
<dt>&amp;to_bott - &quot;G&quot; or &quot;$&quot; or &quot;&gt;&quot; or &quot;M-&gt;&quot; or &quot;End&quot;</dt> 
 
<dt>&amp;to_top - &quot;g&quot; or &quot;&lt;&quot; or &quot;M-&lt;&quot;</dt> 
 
<dt>&amp;tab_left - &quot;left arrow&quot;</dt> 
 
<dt>&amp;shift_left - &quot;S-left arrow&quot;</dt> 
 
<dt>&amp;tab_right - &quot;right arrow&quot;</dt> 
 
<dt>&amp;shift_right - &quot;S-right arrow&quot;</dt> 
 
<dt>&amp;next_file - &quot;:n&quot; or &quot;S-M-right arrow&quot;</dt> 
 
<dt>&amp;prev_file - &quot;:p&quot; or &quot;S-M-left arrow&quot;</dt> 

</dl>
<p>And a special sequence of a number followed by enter analogous to:</p>

<pre>        '/(\d+)/'   =&gt; \&amp;jump(\1)
</pre>
<p>if the value for that key is true.</p>
<p><i>Bookmarks</i></p>
<dl> 
<dt>&amp;save_mark - &quot;m&quot; or &quot;Ins&quot;</dt> 
 
<dt>&amp;goto_mark - &quot;'&quot;</dt> 

</dl>
<p><i>Search</i></p>
<dl> 
<dt>&amp;search - /</dt> 
 
<dt>&amp;hcraes - ?</dt> 
 
<dt>&amp;next_match - n or P</dt> 
 
<dt>&amp;prev_match - p or N</dt> 
 
<dt>&amp;grep - &amp;</dt> 

</dl>
<p><i>Options</i></p>
<dl> 
<dt>&amp;toggle_num - #</dt> 
 
<dt>&amp;toggle_fold - S</dt> 
 
<dt>&amp;toggle_raw - C</dt> 

</dl> <h3>I18N</h3>
<p>The &quot;dialog&quot; method may be particularly useful when enhancing the pager. It accepts a string to display, and an optional timeout to sleep for before the dialog is cleared. If the timeout is missing or 0, the dialog remains until a key is pressed.</p>

<pre>    my $t = IO::Pager::Perl-&gt;new();
    $t-&gt;add_text(&quot;Text to display&quot;);
    $t-&gt;add_func('!'=&gt;\&amp;boo);
    $t-&gt;more();
    sub boo{ my $self = shift; $self-&gt;dialog(&quot;BOO!&quot;, 1); }
</pre>
<p>Should you add additional functionality to your pager, you will likely want to change the contents of the help dialog or possibly the status line. Use the &quot;I18N&quot; method to replace the default text or save text for your own interface.</p>

<pre>    #Get the default help text
    my $help = $t-&gt;I18N('help');
    #Minimal status line
    $t-&gt;I18N('minihelp', &quot;&lt;h&gt; help&quot;);
</pre>
<p>Current text elements available for customization are:</p>

<pre>    404        - search text not found dialog
    continue   - text to display at the bottom of the help dialog
    help       - help dialog text, a list of keys and their functions
    minihelp   - basic instructions displayed at the bottom of the screen
    status     - brief message to include in the status line
    top        - start of file prompt
    bottom     - end of file prompt
    searchwrap - message that pager is about to loop for more matches
</pre>
<p><i>prompt</i> is intended for sharing short messages not worthy of a dialog e.g; when debugging. You will need to call the &quot;status&quot; method after setting it to refresh the status line of the display, then void <i>prompt</i> and call &quot;status&quot; again to clear the message.</p>
<p><i>Scalability</i></p>
<p>The help text will be split in two horizontally on a null character if the text is wider than the display, and shown in two sequential dialogs.</p>
<p>Similarly, the status text will be cropped at a null character for narrow displays.</p> <h2>CAVEATS</h2> <h3>UN*X</h3>
<p>This modules currently only works in a UN*X-like environment.</p> <h3>Performance</h3>
<p>For simplicity, the current implementation loads the entire message to view at once; thus not requiring a distinction between piped contents and files. This may require significant memory for large files.</p> <h3>Termcap</h3>
<p>This module uses Termcap, which has been deprecated the Open Group, and may not be supported by your operating system for much longer.</p>
<p>If the termcap entry for your ancient esoteric terminal is wrong or incomplete, this module may either fill your screen with unintelligible gibberish, or drop back to a feature-free mode.</p>
<p>Eventually, support for Terminfo may also be added.</p> <h3>Signals</h3>
<p>IO::Pager::Perl sets a global signal handler for <i>SIGWINCH</i>, this is the only way it can effectively detect and accommodate changes in terminal size. If you also need notification of this signal, the handler will trigger any callback assigned to the <i>WINCH</i> attribute of the &quot;new&quot; method.</p>
<p><i>WINCH</i> is not available on Windows. You will need to manually refresh your screen <b>^L</b> if you resize the terminal in Windows to clean up the text however, this will not change the size of the pager itself.</p> <h2>ENVIRONMENT</h2>
<p>IO::Pager::Perl checks the <i>TERM</i> and <i>TERMCAP</i> variables.</p> <h2>SEE ALSO</h2>
<p>IO::Pager, Term::Cap, Term::ReadKey, <b><a href="/docs/linux/man/5-termcap/">termcap</a></b>(5), <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1), <b><a href="/docs/linux/man/1-tput/">tput</a></b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1)</p> <h2>AUTHORS</h2>
<pre>    Jerrad Pierce jpierce@cpan.org
    Jeff Weisberg - http://www.tcp4me.com
</pre> <h2>LICENSE</h2>
<p>This software may be copied and distributed under the terms found in the Perl &quot;Artistic License&quot;.</p>
<p>A copy of the &quot;Artistic License&quot; may be found in the standard Perl distribution.</p>
