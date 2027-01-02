---
title: "UI::Dialog::GNOME(3)"
name: "ui-dialog-gnome"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-gnome/"
description: "UI::Dialog::GNOME – GNOME GUI meta-class for UI::Dialog."
---

<p>UI::Dialog::GNOME – GNOME GUI meta-class for UI::Dialog.</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::GNOME;
  my $d = new UI::Dialog::GNOME ( title =&gt; 'Default title',
                                  height =&gt; 20, width =&gt; 65 ,
                                  listheight =&gt; 5,
                                  order =&gt; [ 'zenity', 'xdialog' ] );
  # Either a Zenity or Xdialog msgbox widget should popup,
  # with a preference for Zenity.
  $d-&gt;msgbox( title =&gt; 'Welcome!', text =&gt; 'Welcome one and all!' );</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::GNOME is simply another meta-class for UI::Dialog. This class simply has a different order of priority than UI::Dialog and no console support.</p> <h2>DESCRIPTION</h2>
<p>This class is simply a nice way to try and ensure a GNOME based widget set. The <b>editbox()</b> widget is also provided in addition to the standard widgets as both the XDialog and Zenity backends effectively support it's usage. If you are still using GDialog and not Zenity (which provides a very nice gdialog wrapper) the <b>editbox()</b> widget will cause your application to die with a &quot;missing method <b>editbox()</b>&quot; error.</p> <h2>EXPORT</h2>
<p>None</p> <h2>INHERITS</h2>
<p>UI::Dialog</p> <h2>CONSTRUCTOR</h2> <h3>new( @options )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $d = new( title =&gt; 'Default Title', backtitle =&gt; 'Backtitle',
              width =&gt; 65, height =&gt; 20, listheight =&gt; 5,
              order =&gt; [ 'zenity', 'xdialog', 'gdialog' ] );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the Class Constructor method. It accepts a list of key =&gt; value pairs and uses them as the defaults when interacting with the various widgets.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A blessed object reference of the UI::Dialog::GNOME class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option.</dd>
</dl> <dl> 
<dt><b>debug = 0,1,2</b> (0)</dt> 
 
<dt><b>order = [ zenity, xdialog, gdialog ]</b> (as indicated)</dt> 
 
<dt><b>PATH = [ /bin, /usr/bin, /usr/local/bin, /opt/bin ]</b> (as indicated)</dt> 
 
<dt><b>backtitle = &quot;backtitle&quot;</b> ('')</dt> 
 
<dt><b>title = &quot;title&quot;</b> ('')</dt> 
 
<dt><b>beepbefore = 0,1</b> (0)</dt> 
 
<dt><b>beepafter = 0,1</b> (0)</dt> 
 
<dt><b>height = \d+</b> (20)</dt> 
 
<dt><b>width = \d+</b> (65)</dt> 
 
<dt><b>listheight = \d+</b> (5)</dt> 

</dl>  <h2>WIDGET METHODS</h2> <h3>editbox( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;editbox( path =&gt; '/path/to/a/text/file' );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Present the end user with an editable textbox containing the contents of the given text file.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A SCALAR containing the edited text if the response is OK and FALSE (0) for anything else.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::Backend
 UI::Dialog::Backend::GDialog
 UI::Dialog::Backend::Nautilus
 UI::Dialog::Backend::XDialog
 UI::Dialog::Backend::XOSD
 UI::Dialog::Backend::Zenity
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd> <pre> zenity(1), gdialog(1), Xdialog(1), osd_cat(1) and nautilus(1)
    </pre> </dd>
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
