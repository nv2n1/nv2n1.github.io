---
title: "Devel::MAT::UI(3)"
name: "devel-mat-ui"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-mat-ui/"
description: "\"Devel::MAT::UI\" – extend the user interface of a \"Devel::MAT\" explorer"
---

<p>&quot;Devel::MAT::UI&quot; – extend the user interface of a &quot;Devel::MAT&quot; explorer</p> <h2>DESCRIPTION</h2>
<p>This virtual package provides methods that Devel::MAT::Tool classes can use to extend the user interface provided by a Devel::MAT explorer program. This package does not exist in a real <i>.pm</i> file; instead, the methods should be provided directly by the explorer program. A tool class can rely on being able to call them without doing anything special - do not attempt to &quot;use Devel::MAT::UI&quot;.</p> <h2>METHODS</h2> <h3>register_icon</h3>
<pre>  Devel::MAT::UI-&gt;register_icon( name =&gt; $name, ... )
</pre>
<p>A tool may call this to register a named icon image with the UI, for later use in an SV list column or SV detail. The name of the icon is taken from the &quot;name&quot; key, and the specific UI implementation will use one of the other keys to provide the value for its type.</p>
<p>This icon is used by SV list columns or SV details where the &quot;type&quot; is &quot;icon&quot;. The value set gives the name the icon was registered with.</p>
<dl> 
<dt>svg =&gt; PATH (GTK)</dt> 
<dd>Gives a path name to an <i>SVG</i> file containing image data. This path is relative to the share directory of the package, managed by File::ShareDir.</dd>
</dl> <h3>provides_radiobutton_set</h3>
<pre>  Devel::MAT::UI-&gt;provides_radiobutton_set( @buttons )
</pre>
<p>A tool may call this to declare that it wishes to have a set of radiobuttons as a choice of options to be displayed in the toolbar of the user interface. Each button is specified in a HASH reference in the @buttons list containing the following keys:</p>
<dl> 
<dt>text =&gt; STRING</dt> 
<dd>The text to display on the button</dd> 
<dt>icon =&gt; STRING</dt> 
<dd>The name of the previously-registered icon to display with the button</dd> 
<dt>tooltip =&gt; STRING</dt> 
<dd>Descriptive text to associate with the button to further explain it</dd> 
<dt>code =&gt; CODE</dt> 
<dd>A code reference to invoke when the button is activated.</dd>
</dl>
<p>The buttons will be displayed in a group of their own, such that selecting one will deactivate all the others in the same set.</p> <h3>provides_svlist_column</h3>
<pre>  $column = Devel::MAT::UI-&gt;provides_svlist_column( type =&gt; ..., title =&gt; ... )
</pre>
<p>A tool may call this to declare that it wishes to provide a new column to display in the main SV list on the user interface. It returns an opaque column value that should be passed to &quot;set_svlist_column_values&quot; to provide data for the column.</p>
<dl> 
<dt>type =&gt; STRING</dt> 
<dd>The type of the column. This may be &quot;int&quot;, &quot;text&quot; or &quot;icon&quot;.</dd> 
<dt>title =&gt; STRING</dt> 
<dd>The title to display in the column header.</dd>
</dl> <h3>COLUMN_TYPE</h3> <h3>COLUMN_ADDR</h3> <h3>COLUMN_DESC</h3> <h3>COLUMN_SIZE</h3> <h3>COLUMN_BLESSED</h3> <h3>COLUMN_OUTREFS</h3> <h3>COLUMN_INREFS</h3>
<p>Opaque column values to represent the predefined SV list columns.</p> <h3>set_svlist_column_values</h3>
<pre>  Devel::MAT::UI-&gt;set_svlist_column_values( column =&gt; $column, from =&gt; $from )
</pre>
<p>A tool may call this to provide the values to display in the SV list column it earlier created by calling &quot;provides_svlist_column&quot;, or to replace the values in any of the predefined columns.</p>
<dl> 
<dt>column =&gt; SCALAR</dt> 
<dd>The value returned from &quot;provides_svlist_column&quot;.</dd> 
<dt>from =&gt; CODE</dt> 
<dd>A function to generate the value to store for each SV. Is invoked with each SV in the SV list, and should return the value to set in the column.  <pre>   $value = $from-&gt;( $sv )
    </pre> </dd>
</dl> <h3>provides_sv_detail</h3>
<pre>  Devel::MAT::UI-&gt;provides_sv_detail( type =&gt; $type, title =&gt; $title, render =&gt; $render )
</pre>
<p>A tool may call this to declare that it provides a section of detail about an SV.</p>
<dl> 
<dt>type =&gt; STRING</dt> 
<dd>The type of the column. This may be &quot;widget&quot;, &quot;text&quot; or &quot;icon&quot;.</dd> 
<dt>title =&gt; STRING</dt> 
<dd>The title to display alongside the detail cell on the main SV display pane.</dd> 
<dt>render =&gt; CODE</dt> 
<dd>A function to generate the display for a given SV address. It is invoked with an SV to display, and should a value whose meaning depends on the type. If it returns undef then the row is not displayed for this SV.  <pre> $value = $render-&gt;( $sv )
    </pre> </dd>
</dl>
<p>If the type is &quot;widget&quot;, any of the following &quot;make_*&quot; methods can be used by the render function to generate a widget to display.</p> <h3>make_widget_text</h3>
<pre>  $widget = Devel::MAT::UI-&gt;make_widget_text( $text )
</pre>
<p>Constructs a widget displaying a fixed text string.</p> <h3>make_widget_text_icon</h3>
<pre>  $widget = Devel::MAT::UI-&gt;make_widget_text_icon( $text, $icon )
</pre>
<p>Constructs a widget displaying a fixed text string next to an icon.</p> <h3>make_table</h3>
<pre>  $widget = Devel::MAT::UI-&gt;make_table( $label =&gt; $widget, $label =&gt; $widget, ... )
</pre>
<p>Constructs a widget displaying a labeled table of other widgets.</p> <h3>current_sv</h3>
<pre>  $sv = Devel::MAT::UI-&gt;current_sv
</pre>
<p>If the UI has a concept of the &quot;current&quot; SV that the user is viewing, this method returns it. This may be used by tools to pick a default SV on which to operate, in case one was not supplied on the commandline.</p> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
