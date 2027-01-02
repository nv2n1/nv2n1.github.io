---
title: "UI::Dialog::Backend::XOSD(3)"
name: "ui-dialog-backend-xosd"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-backend-xosd/"
description: "UI::Dialog::Backend::XOSD – backend for the osd_cat(1)."
---

<p>UI::Dialog::Backend::XOSD – backend for the <a href="/docs/linux/man/1-osd_cat/">osd_cat</a>(1).</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::Backend::XOSD;
  my $xosd = new UI::Dialog::Backend::XOSD ();
  $xosd-&gt;line( text =&gt; "Something to display...");</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::Backend::XOSD is an OOPerl wrapper for the <b><a href="/docs/linux/man/1-osd_cat/">osd_cat</a></b>(1) program.</p> <h2>DESCRIPTION</h2>
<p>Use this module to present feedback to the end user via an on-screen display (like an on-screen TV volume meter). When you use any of the UI::Dialog meta classes (UI::Dialog, UI::Dialog::GNOME, etc.) access to this backend is provided via the $d-&gt;xosd method. ie: replace $xosd with $d-&gt;xosd in the synopsis example (provided you made $d with something like my $d = new UI::Dialog...). Also, UI::Dialog (and friends) only load this module when you first use the $d-&gt;xosd method (this may silently fail, but you can test by <b>ref()</b> for success).</p> <h2>EXPORT</h2>
<p>None</p> <h2>INHERITS</h2>
<p>UI::Dialog::Backend</p> <h2>CONSTRUCTOR</h2> <h3>new( @options )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $xosd = new UI::Dialog::Backend::XOSD ( );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the Class Constructor method. It accepts a list of key =&gt; value pairs and uses them as the defaults when interacting with the various widgets. All methods accept the same arguments as <b>new()</b> except that the arguments passed to the methods are temporarily used instead of making them the default as the <b>new()</b> method does. In the case of the 'wait' option, any (non-zero) value enables the option as it's a switch and not a string argument.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A blessed object reference of the UI::Dialog::Backend::XOSD class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option. An * denotes support by all the widget methods on a per-use policy defaulting to the values decided during object creation.</dd>
</dl> <dl> 
<dt><b>offset = \d+</b> (0) *</dt> 
 
<dt><b>align = \w+</b> ('left') *</dt> 
 
<dt><b>indent = \d+</b> (0) *</dt> 
 
<dt><b>font = &quot;x-font-string&quot;</b> ('fixed') *</dt> 
 
<dt><b>colour = \w+</b> ('red') *</dt> 
 
<dt><b>delay = \d+</b> (5) *</dt> 
 
<dt><b>lines = \d+</b> (5) *</dt> 
 
<dt><b>shadow = \d+</b> (0) *</dt> 
 
<dt><b>age = \d+</b> (0) *</dt> 
 
<dt><b>wait = 0,1</b> (0) *</dt> 

</dl>  <h2>METHODS</h2> <h3>line( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $xosd-&gt;line( text =&gt; &quot;some text to display&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Display a simple string on the screen.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>Nothing.</p>  <h3>file( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $xosd-&gt;file( file =&gt; &quot;/path/to/a/file&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Display a file on the screen.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>Nothing.</p>  <h3>gauge( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $xosd-&gt;gauge( text =&gt; &quot;&quot;,
               percent =&gt; $current_percentage,
               length =&gt; 40,
               bar =&gt; &quot;-&quot;,
               mark =&gt; &quot;|&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Display a gauge bar with a percentage mark on the screen with an optional message.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>Nothing.</p>  <h3>display_start( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $xosd-&gt;display_start( );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Opens a pipe command to the <b><a href="/docs/linux/man/1-osd_cat/">osd_cat</a></b>(1) program for prolonged interactivity. This accepts all of the standard options but has nothing else to offer. The other display_*() methods (detailed below) return zero unless this method has been used and has created the command pipe.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for success and FALSE (0) otherwise.</p>  <h3>display_text( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $xosd-&gt;display_start();
 $xosd-&gt;display_text( &quot;Some string to display.&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Uses the command pipe created by <b>display_start()</b> and prints the first argument to the screen. This method does not have any options, save the one string scalar.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for success and FALSE (0) otherwise.</p>  <h3>display_gauge( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $xosd-&gt;display_start();
 $xosd-&gt;display_gauge( 50, &quot;display an optional text string.&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Uses the command pipe created by <b>display_start()</b> and prints a gauge identical to the regular (stand-alone) <b>gauge()</b> method. There are only to accepted arguments; the desired percentage and an optional text string.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for success and FALSE (0) otherwise.</p>  <h3>display_stop( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $xosd-&gt;display_start();
 $xosd-&gt;display_text( &quot;about to stop!&quot; );
 $xosd-&gt;display_stop();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This closes the command pipe opened by the <b>display_start()</b> method. This method takes no arguments and performs only the task for closing and existing command pipe.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for success and FALSE (0) otherwise.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::Backend
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd><b><a href="/docs/linux/man/1-osd_cat/">osd_cat</a></b>(1)</dd>
</dl> <h2>BUGS</h2>
<p>Please email the author with any bug reports. Include the name of the module in the subject line.</p> <h2>AUTHOR</h2>
<p>Kevin C. Krinke, &lt;kevin@krinke.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2004-2016  Kevin C. Krinke &lt;kevin@krinke.ca&gt;
 This library is free software; you can redistribute it and/or
 modify it under the terms of the GNU Lesser General Public
 License as published by the Free Software Foundation; either
 version 2.1 of the License, or (at your option) any later version.
 This library is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 Lesser General Public License for more details.
 You should have received a copy of the GNU Lesser General Public
 License along with this library; if not, write to the Free Software
 Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307 USA
</pre>
