---
title: "UI::Dialog::Backend::Nautilus(3)"
name: "ui-dialog-backend-nautilus"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-backend-nautilus/"
description: "UI::Dialog::Backend::Nautilus – wrapper around the data provided by the nautilus(1)."
---

<p>UI::Dialog::Backend::Nautilus – wrapper around the data provided by the <a href="/docs/linux/man/1-nautilus/">nautilus</a>(1).</p> <h2>SYNOPSIS</h2>
<pre><code> use UI::Dialog::Backend::Nautilus;
 my $nautilus = new UI::Dialog::Backend::Nautilus ();
 my @paths = $nautilus-&gt;paths();</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::Backend::Nautilus is simply an OOPerl wrapper around the data provided by the <b><a href="/docs/linux/man/1-nautilus/">nautilus</a></b>(1) file manager's scripts feature.</p> <h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-nautilus/">nautilus</a></b>(1) is a GNOME file manager that has a &quot;right-click&quot; menu for user made scripts (found in the user's ~/.gnome2/nautilus-scripts/ directory). This is an OOPerl interface to the environment variables provided to the scripts during runtime by nautilus. When you use any of the UI::Dialog meta classes (UI::Dialog, UI::Dialog::GNOME, etc.) access to this backend is provided via the $d-&gt;nautilus method. ie: replace $nautilus with $d-&gt;nautilus in the synopsis example (provided you made $d with something like my $d = new UI::Dialog...). Also, UI::Dialog and friends only load this module when you first use the $d-&gt;nautilus method (this may silently fail, but you can test by <b>ref()</b> for success).</p> <h2>EXPORT</h2>
<pre> None
</pre> <h2>INHERITS</h2>
<pre> None
</pre> <h2>CONSTRUCTOR</h2> <h3>new( @options )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $nautilus = new UI::Dialog::Backend::Nautilus ();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the Class Constructor method. It accepts a list of key =&gt; value pairs and uses them as the defaults when interacting with the various widgets.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A blessed object reference of the UI::Dialog::Backend::Nautilus class.</p>  <h2>METHODS</h2> <h3>path( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $path = $nautilus-&gt;path();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method examines the NAUTILUS_SCRIPT_CURRENT_URI string uri unescapes and strips it of any prefixing protocol indicators (file://) then returns the modified string.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <pre> a SCALAR.
</pre>  <h3>paths( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @paths = $nautilus-&gt;paths();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method splits the NAUTILUS_SCRIPT_SELECTED_FILE_PATHS multiline string and returns the ARRAY of selections in the order provided by nautilus.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <pre> an ARRAY.
</pre>  <h3>uri( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $uri = $nautilus-&gt;uri();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This simply returns the NAUTILUS_SCRIPT_CURRENT_URI string.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <pre> a SCALAR.
</pre>  <h3>uris( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @uris = $nautilus-&gt;uris();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method splits the NAUTILUS_SCRIPT_SELECTED_URIS multiline string and returns the ARRAY of selections in the order provided by nautilus. This does not uri escape or unescape the string.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <pre> an ARRAY.
</pre>  <h3>geometry( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my ($h,$w,$x,$y) = $nautilus-&gt;geometry();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method splits the NAUTILUS_SCRIPT_WINDOW_GEOMETRY string and returns and ARRAY of the geometry details provided by nautilus. The array returned contains the following (in order):</p>
<pre> height
 width
 X-coordinate
 Y-coordinate
</pre> 
<dl> 
<dt>RETURNS</dt> 

</dl> <pre> an ARRAY.
</pre>  <h3>uri_unescape( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $path = $nautilus-&gt;uri_unescape( &quot;file:///path/to/somewhere&quot; );
 my @paths = $nautilus-&gt;uri_unescape( &quot;file:///path/to/somewhere&quot;,
                                      &quot;file:///yet/another/path&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the method used to unescape the NAUTILUS_SCRIPT_CURRENT_URI in the <b>path()</b> method. This method is derived from the URI::Escape module which is not included in the Perl core modules yet is vitally necessary for the <b>path()</b> method to function in a useful manor.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY or a SCALAR depending on the calling arguments.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::Backend
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd> <pre> nautilus(1)
    </pre> </dd>
</dl> <h2>BUGS</h2>
<pre> Please email the author with any bug reports. Include the name of the
 module in the subject line.
</pre> <h2>AUTHOR</h2>
<pre> Kevin C. Krinke, E&lt;lt&gt;kevin@krinke.caE&lt;gt&gt;
</pre> <h2>COPYRIGHT AND LICENSE</h2>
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
