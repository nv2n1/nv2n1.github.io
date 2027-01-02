---
title: "UI::Dialog::Screen::Druid(3)"
name: "ui-dialog-screen-druid"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-screen-druid/"
description: "UI::Dialog::Screen::Druid – wrapper to screen dialogs."
---

<p>UI::Dialog::Screen::Druid – wrapper to screen dialogs.</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::Screen::Druid;
  # $d is an existing instance of UI::Dialog
  my $druid = new UI::Dialog::Screen::Druid ( dialog =&gt; $d );
  $druid-&gt;add_yesno_step('somename',"Ask the user a y/n question?");
  $druid-&gt;add_input_step
    ( 'anothertag',"Tell me something:",
      "Hello World: {{somename}}"
    );
  my (%answers) = $druid-&gt;perform();
  if ($answers{aborted}) {
    die "user canceled at step: ".$answers{key}."\n";
  }
  # %answers contains all the responses, keyed by the first argument
  # used in the add_*_step() methods.
  print $answers{anothertag}."\n";</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::Screen::Druid is a helper class which enables a clean and modular code flow for menu driven applications using UI::Dialog. Using a simple &quot;question&quot; format, tucked into a queue; developers can ask a series of questions and receive back a HASH (or HASHREF) of all the user input keyed by the first argument to the add_*<b>_step()</b> methods.</p> <h2>DESCRIPTION</h2>
<p>UI::Dialog::Screen::Druid is actually &quot;external&quot; to the UI::Dialog core usage. The class simply wraps around an existing UI::Dialog instance for rendering a druid-walkthrough series of dialogs.</p>
<p>Using this class, you define one (or more) druid instances and assign tags and helpful text to questions. Once defined, simply call <b>perform()</b> and receive the resulting HASH (or HASHREF).</p>
<p>If the user aborts (presses &lt;ESC&gt;) the druid performance, a simple hash containing two key/value pairs is returned and resembles the following:</p>

<pre> { aborted =&gt; 1, key =&gt; &quot;tagNameOfAbortedStep&quot; }
</pre> <h2>EXPORT</h2>
<p>None</p> <h2>INHERITS</h2>
<p>None</p> <h2>CONSTRUCTOR</h2> <h3>new( %options )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> # Have UI::Dialog::Screen::Druid use an existing UI::Dialog instance
 # to render the user interface.
 my $druid = new( dialog =&gt; $d );
 # Also accepts UI::Dialog constructor arguments, so that it can create
 # it's own instance of UI::Dialog if none is provided.
 my $druid = new( title =&gt; 'Default Title', backtitle =&gt; 'Backtitle',
                  width =&gt; 65, height =&gt; 20, listheight =&gt; 5,
                  order =&gt; [ 'zenity', 'xdialog', 'gdialog' ] );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This is the Class Constructor method. It accepts a list of key =&gt; value pairs and uses them as the defaults when interacting with the various widgets.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A blessed object reference of the UI::Dialog::Screen::Druid class.</p> 
<dl> 
<dt>OPTIONS</dt> 
<dd>The (...)'s after each option indicate the default for the option. An * denotes support by all the widget methods on a per-use policy defaulting to the values decided during object creation.</dd>
</dl> <dl> 
<dt><b>dialog = UI::Dialog</b> (undef)</dt> 
 
<dt><b>debug = 0,1,2</b> (0)</dt> 
 
<dt><b>order = [ zenity, xdialog, gdialog, kdialog, cdialog, whiptail, ascii ]</b> (as indicated)</dt> 
 
<dt><b>PATH = [ /bin, /usr/bin, /usr/local/bin, /opt/bin ]</b> (as indicated)</dt> 
 
<dt><b>backtitle = &quot;backtitle&quot;</b> ('') *</dt> 
 
<dt><b>title = &quot;title&quot;</b> ('') *</dt> 
 
<dt><b>beepbefore = 0,1</b> (0) *</dt> 
 
<dt><b>beepafter = 0,1</b> (0) *</dt> 
 
<dt><b>height = \d+</b> (20) *</dt> 
 
<dt><b>width = \d+</b> (65) *</dt> 
 
<dt><b>listheight = \d+</b> (5) *</dt> 

</dl>  <h2>DRUID METHODS</h2> <h3>add_yesno_step( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $druid-&gt;add_yesno_step( &quot;yesnotag&quot;, &quot;Yes/no question?&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Append a new <b>yesno()</b> dialog step to the druid performance, keyed by the first argument.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>Nothing</p>  <h3>add_input_step( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $druid-&gt;add_input_step( &quot;inputtag&quot;, &quot;Helpful text&quot;, &quot;default text&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Append a new <b>inputbox()</b> dialog step to the druid performance, keyed by the first argument.</p><p>A unique property to this druid step in particular is that the default text (the third arguement) goes through a semi-templating system. By using <b>{{keytag}}</b> within the default text string, when the input question is posed to the user, the <b>{{keytag}}</b> string is replaced with the user's response to a prior question keyed as <b>keytag</b>. For example:</p>

<pre> $druid-&gt;add_input_step
   ( &quot;user_name&quot;,
     &quot;Tell me the user name you'd like.&quot;,
     &quot;$ENV{USER}&quot;
   );
 $druid-&gt;add_input_step
   ( &quot;another_q&quot;,
     &quot;What is the email address you'd like?&quot;,
     &quot;{{user_name}}@example.com&quot;
   );
</pre>
<p>When the above is performed, assuming the user entered &quot;boring&quot; for the <i>user_name</i> question; the suggested (default) email address would become <i>boring@example.com</i>.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>Nothing</p>  <h3>add_password_step( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $druid-&gt;add_password_step( &quot;passwordtag&quot;, &quot;Helpful text.&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Append a new <b>password()</b> dialog step to the druid performance, keyed by the first argument.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>Nothing</p>  <h3>add_menu_step( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $druid-&gt;add_menu_step( &quot;menutag&quot;, &quot;Helpful text&quot;, [qw|item0 item1|] );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Append a new <b>menu()</b> dialog step to the druid performance, keyed by the first argument.</p><p>The third argument is an ARRAYREF containing the options the user can select from. This is not the same as the <b>menu()</b> method's <b>list</b> argument. Whatever is supplied is what is returned as the response for the keyed question. In the above <b>EXAMPLE</b> the user would be presented with two options in a menu; &quot;item0&quot; and &quot;item1&quot;. Upon selecting one of those two options; the <i>%answers</i><i></i> HASH would contain <i>menutag =</i> &quot;item0&quot;&gt; (if the user selected &quot;item0&quot; of course).</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>Nothing</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::GNOME
 UI::Dialog::KDE
 UI::Dialog::Console
 UI::Dialog::Screen::Menu
 UI::Dialog::Backend
 UI::Dialog::Backend::ASCII
 UI::Dialog::Backend::CDialog
 UI::Dialog::Backend::GDialog
 UI::Dialog::Backend::KDialog
 UI::Dialog::Backend::Nautilus
 UI::Dialog::Backend::Whiptail
 UI::Dialog::Backend::XDialog
 UI::Dialog::Backend::XOSD
 UI::Dialog::Backend::Zenity
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd> <pre> dialog(1), whiptail(1), zenity(1), gdialog(1), Xdialog(1),
 osd_cat(1), kdialog(1) and nautilus(1)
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
