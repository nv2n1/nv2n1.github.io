---
title: "Tk::NoteBook(3)"
name: "tk-notebook"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-notebook/"
description: "Tk::NoteBook – display several windows in limited space with notebook metaphor."
---

<p>Tk::NoteBook – display several windows in limited space with notebook metaphor.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Tk::NoteBook;
  ...
  $w = $frame-&gt;NoteBook();
  $page1 = $w-&gt;add("page1", options);
  $page2 = $w-&gt;add("page2", options);
  ...
  $page2 = $w-&gt;add("page2", options);</code></pre><h2>DESCRIPTION</h2>
<p>The NoteBook widget provides a notebook metaphor to display several windows in limited space. The notebook is divided into a stack of pages of which only one is displayed at any time. The other pages can be selected by means of choosing the visual &quot;tabs&quot; at the top of the widget. Additionally, the &lt;Tab&gt; key may be used to traverse the pages. If <b>-underline</b> is used, Alt- bindings will also work.</p>
<p>The widget takes all the options that a Frame does. In addition, it supports the following options:</p>
<dl> 
<dt><b>-dynamicgeometry</b></dt> 
<dd>If set to false (default and recommended), the size of the NoteBook will match the size of the largest page. Otherwise the size will match the size of the current page causing the NoteBook to change size when different pages of different sizes are selected.</dd> 
<dt><b>-ipadx</b></dt> 
<dd>The amount of internal horizontal padding around the pages.</dd> 
<dt><b>-ipady</b></dt> 
<dd>The amount of internal vertical padding around the pages.</dd> 
<dt><b>-backpagecolor</b></dt> 
<dd>The background color of the tabs and back page.</dd> 
<dt><b>-disabledforeground</b></dt> 
<dd>XXX</dd> 
<dt><b>-focuscolor</b></dt> 
<dd>The color of the focus border around the tabs.</dd> 
<dt><b>-font</b></dt> 
<dd>The font of the tab labels.</dd> 
<dt><b>-inactivebackground</b></dt> 
<dd>XXX</dd> 
<dt><b>-tabpadx</b></dt> 
<dd>Horizonzal padding around the tab label.</dd> 
<dt><b>-tabpady</b></dt> 
<dd>Vertical padding around the tab label.</dd>
</dl> <h2>METHODS</h2>
<p>The following methods may be used with a NoteBook object in addition to standard methods.</p>
<dl> 
<dt><b>add(</b><i>pageName</i>, <i>options</i><b>)</b></dt> 
<dd>Adds a page with name <i>pageName</i> to the notebook. Returns an object of type <b>Frame</b>. The recognized <i>options</i> are:</dd>
</dl> <dl> 
<dt><b>-anchor</b></dt> 
<dd>Specifies how the information in a tab is to be displayed. Must be one of <b>n</b>, <b>ne</b>, <b>e</b>, <b>se</b>, <b>s</b>, <b>sw</b>, <b>w</b>, <b>nw</b> or <b>center</b>.</dd> 
<dt><b>-bitmap</b></dt> 
<dd>Specifies a bitmap to display on the tab of this page. The bitmap is displayed only if none of the <b>-label</b> or <b>-image</b> options are specified.</dd> 
<dt><b>-image</b></dt> 
<dd>Specifies an image to display on the tab of this page. The image is displayed only if the <b>-label</b> option is not specified.</dd> 
<dt><b>-label</b></dt> 
<dd>Specifies the text string to display on the tab of this page.</dd> 
<dt><b>-justify</b></dt> 
<dd>When there are multiple lines of text displayed in a tab, this option determines the justification of the lines.</dd> 
<dt><b>-createcmd</b></dt> 
<dd>Specifies a callback to be called the first time the page is shown on the screen. This option can be used to delay the creation of the contents of a page until necessary. It can be useful in situations where there are a large number of pages in a NoteBook widget; with <b>-createcmd</b> you do not have to make the user wait until all pages are constructed before displaying the first page.</dd> 
<dt><b>-raisecmd</b></dt> 
<dd>Specifies a callback to be called whenever this page is raised by the user.</dd> 
<dt><b>-state</b></dt> 
<dd>Specifies whether this page can be raised by the user. Must be either <b>normal</b> or <b>disabled</b>.</dd> 
<dt><b>-underline</b></dt> 
<dd>Specifies the integer index of a character to underline in the tab. This option is used by the default bindings to implement keyboard traversal for menu buttons and menu entries. 0 corresponds to the first character of text displayed on the widget, 1 to the next character and so on.</dd> 
<dt><b>-wraplength</b></dt> 
<dd>This option specifies the maximum line length of the label string on this tab. If the line length of the label string exceeds this length, then it is wrapped onto the next line so that no line is longer than the specified length. The value may be specified in any standard forms for screen distances. If this value is less than or equal to 0, then no wrapping is done: lines will break only at newline characters in the text.</dd>
</dl> 
<dl> 
<dt><b>delete(</b><i>pageName</i><b>)</b></dt> 
<dd>Deletes the page identified by <i>pageName</i>.</dd> 
<dt><b>pagecget(</b><i>pageName</i>, <i>-option</i><b>)</b></dt> 
<dd>Returns the current value of the configuration option given by <i>-option</i> in the page given by <i>pageName</i>. <i>Option</i> may have any of the values accepted in the <b>add</b> method.</dd> 
<dt><b>pageconfigure(</b><i>pageName</i>, <i>options</i><b>)</b></dt> 
<dd>Like configure for the page indicated by <i>pageName</i>. <i>Options</i> may be any of the options accepted by the <b>add</b> method.</dd> 
<dt><b>pages</b></dt> 
<dd>Returns a list consisting of the names of all currently defined pages, i.e., those created with the <b>add</b> method.</dd> 
<dt><b>page_widget(</b><i>pageName</i><b>)</b></dt> 
<dd>Returns the page with name <i>pageName</i>.</dd> 
<dt><b>raise(</b><i>pageName</i><b>)</b></dt> 
<dd>Raise the page identified by <i>pageName</i>.</dd> 
<dt><b>raised()</b></dt> 
<dd>Returns the name of the currently raised page.</dd> 
<dt><b>geometryinfo</b></dt> 
<dd>Return the dimensions of the tab area.</dd> 
<dt><b>identify(</b><i>x</i>,<i>y</i><b>)</b></dt> 
<dd>Identify the tab's page name under the specified coordinates. Return an empty string if there's no tab.</dd> 
<dt><b>info(&quot;pages&quot;)</b></dt> 
<dd>Return a list of all pages.</dd> 
<dt><b>info(&quot;focus&quot;)</b></dt> 
<dd>Return the page name of the tab with the current focus.</dd> 
<dt><b>info(&quot;focusnext&quot;)</b></dt> 
<dd>Return the page name of the tab which would receive the next focus.</dd> 
<dt><b>info(&quot;focusprev&quot;)</b></dt> 
<dd>Return the page name of the tab which had the previous focus.</dd> 
<dt><b>info(&quot;active&quot;)</b></dt> 
<dd>Return the page name of the active tab.</dd>
</dl> <h2>BUGS</h2>
<p>The options &quot;-width&quot; and &quot;-height&quot; do not work.</p> <h2>AUTHORS</h2>
<p><b>Rajappa Iyer</b> &lt;rsi@earthling.net&gt; Nick Ing-Simmons &lt;nick@ni-s.u-net.com&gt;</p>
<p>This code and documentation was derived from NoteBook.tcl in Tix4.0 written by Ioi Lam. It may be distributed under the same conditions as Perl itself.</p>
