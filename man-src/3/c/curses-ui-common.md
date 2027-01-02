---
title: "Curses::UI::Common(3)"
name: "curses-ui-common"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curses-ui-common/"
description: "Curses::UI::Common – Common methods for Curses::UI"
---

<p>Curses::UI::Common – Common methods for Curses::UI</p> <h2>CLASS HIERARCHY</h2>
<pre> Curses::UI::Common - base class
</pre> <h2>SYNOPSIS</h2>
<pre><code>    package MyPackage;
    use Curses::UI::Common;
    use vars qw(@ISA);
    @ISA = qw(Curses::UI::Common);</code></pre><h2>DESCRIPTION</h2>
<p>Curses::UI::Common is a collection of methods that is shared between Curses::UI classes.</p> <h2>METHODS</h2> <h3>Various methods</h3>
<ul> <li><b>parent</b> ( ) <p>Returns the data member $this-&gt;{<b>-parent</b>}.</p> </li> <li><b>root</b> ( ) <p>Returns the topmost <b>-parent</b> (the Curses::UI instance).</p> </li> <li><b>delallwin</b> ( ) <p>This method will walk through all the data members of the class intance. Each data member that is a Curses::Window descendant will be removed.</p> </li> <li><b>accessor</b> ( NAME, [VALUE] ) <p>If VALUE is set, the value for the data member $this-&gt;{NAME} will be changed. The method will return the current value for data member $this-&gt;{NAME}.</p> </li> <li><b>keys_to_lowercase</b> ( HASHREF ) <p>All keys in the hash referred to by HASHREF will be converted to lower case.</p> </li>
</ul> <h3>Text processing</h3>
<dl> 
<dt><b>split_to_lines</b> ( TEXT )</dt> 
<dd>This method will split TEXT into a list of separate lines. It returns a reference to this list.</dd> 
<dt><b>scrlength</b> ( LINE )</dt> 
<dd>Returns the screenlength of the string LINE. The difference with the perl function <b>length()</b> is that this method will expand TAB characters. It is exported by this class and it may be called as a stand-alone routine.</dd> 
<dt><b>text_dimension</b> ( TEXT )</dt> 
<dd>This method will return an array containing the width (the length of the longest line) and the height (the number of lines) of the TEXT.</dd> 
<dt><b>text_wrap</b> ( LINE, LENGTH, WORDWRAP )</dt> 
 
<dt><b>WORDWRAP</b> ( )</dt> 
 
<dt><b>NO_WORDWRAP</b> ( )</dt> 
<dd>This method will wrap a line of text (LINE) to a given length (LENGTH). If the WORDWRAP argument is true, wordwrap will be enabled (this is the default for WORDWRAP). It will return a reference to a list of wrapped lines. It is exported by this class and it may be called as a stand-alone routine. <p>The <b>WORDWRAP</b> and <b>NO_WORDWRAP</b> routines will return the correct value vor the WORDWRAP argument. These routines are exported by this class.</p> <p>Example:</p>  <pre>    $this-&gt;text_wrap($line, 50, NO_WORDWRAP);
    </pre> </dd>
</dl> <h3>Reading key input</h3>
<dl> 
<dt><b>CUI_ESCAPE</b> ( )</dt> 
 
<dt><b>CUI_TAB</b> ( )</dt> 
 
<dt><b>CUI_SPACE</b> ( )</dt> 
<dd>These are a couple of routines that are not defined by the Curses module, but which might be useful anyway. These routines are exported by this class.</dd> 
<dt><b>get_key</b> ( BLOCKTIME, CURSOR )</dt> 
<dd>This method will try to read a key from the keyboard. It will return the key pressed or -1 if no key was pressed. It is exported by this class and it may be called as a stand-alone routine. <p>The BLOCKTIME argument can be used to set the curses halfdelay (the time to wait before the routine decides that no key was pressed). BLOCKTIME is given in tenths of seconds. The default is 0 (non-blocking key read).</p> <p>Example:</p>  <pre>    my $key = $this-&gt;get_key(5)
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Curses::UI</p> <h2>AUTHOR</h2>
<p>Copyright (c) 2001-2002 Maurice Makaay. All rights reserved.</p>
<p>Maintained by Marcus Thiesen (marcus@cpan.thiesenweb.de)</p>
<p>This package is free software and is provided &quot;as is&quot; without express or implied warranty. It may be used, redistributed and/or modified under the same terms as perl itself.</p>
