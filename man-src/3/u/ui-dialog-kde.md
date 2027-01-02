---
title: "UI::Dialog::KDE(3)"
name: "ui-dialog-kde"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-kde/"
description: "UI::Dialog::KDE – KDE GUI meta-class for UI::Dialog."
---

<p>UI::Dialog::KDE – KDE GUI meta-class for UI::Dialog.</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::KDE;
  my $d = new UI::Dialog::KDE ( backtitle =&gt; 'Demo', title =&gt; 'Default',
                                height =&gt; 20, width =&gt; 65 ,
                                listheight =&gt; 5 );
  # Either a KDialog or Xdialog msgbox widget should popup,
  # with a preference for KDialog.
  $d-&gt;msgbox( title =&gt; 'Welcome!', text =&gt; 'Welcome one and all!' );</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::KDE is simply another meta-class for UI::Dialog. This class simply has a different order of priority than UI::Dialog and no console support.</p> <h2>DESCRIPTION</h2>
<p>This class is simply a nice way to try and ensure a KDE based widget set. KDialog is the only kde dialog variant and as such, XDialog is the only alternative.</p> <h2>EXPORT</h2>
<p>None</p> <h2>INHERITS</h2>
<p>UI::Dialog</p> <h2>CONSTRUCTOR</h2> <h3>new( @options )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $d = new( title =&gt; 'Default Title', backtitle =&gt; 'Backtitle',
              width =&gt; 65, height =&gt; 20, listheight =&gt; 5,
              order =&gt; [ 'kdialog', 'xdialog' ] );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the Class Constructor method. It accepts a list of key =&gt; value pairs and uses them as the defaults when interacting with the various widgets.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A blessed object reference of the UI::Dialog::KDE class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option.</dd>
</dl> <dl> 
<dt><b>debug = 0,1,2</b> (0)</dt> 
 
<dt><b>order = [ kdialog, xdialog ]</b> (as indicated)</dt> 
 
<dt><b>PATH = [ /bin, /usr/bin, /usr/local/bin, /opt/bin ]</b> (as indicated)</dt> 
 
<dt><b>backtitle = &quot;backtitle&quot;</b> ('')</dt> 
 
<dt><b>title = &quot;title&quot;</b> ('')</dt> 
 
<dt><b>beepbefore = 0,1</b> (0)</dt> 
 
<dt><b>beepafter = 0,1</b> (0)</dt> 
 
<dt><b>height = \d+</b> (20)</dt> 
 
<dt><b>width = \d+</b> (65)</dt> 
 
<dt><b>listheight = \d+</b> (5)</dt> 

</dl>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::Backend
 UI::Dialog::Backend::KDialog
 UI::Dialog::Backend::XDialog
 UI::Dialog::Backend::XOSD
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd> <pre> kdialog(1), osd_cat(1) and Xdialog(1)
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
