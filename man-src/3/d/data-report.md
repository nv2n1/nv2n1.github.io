---
title: "Data::Report(3)"
name: "data-report"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-report/"
description: "Data::Report – Framework for flexible reporting"
---

<p>Data::Report – Framework for flexible reporting</p> <h2>SYNOPSIS</h2>
<pre><code>  use Data::Report;
  # Create a new reporter.
  my $rep = Data::Report::-&gt;create(type =&gt; "text"); # or "html", or "csv", ...
  # Define the layout.
  $rep-&gt;set_layout
    ([ { name =&gt; "acct", title =&gt; "Acct",        width =&gt; 6  },
       { name =&gt; "desc", title =&gt; "Description", width =&gt; 40, align =&gt; "&lt;" },
       { name =&gt; "deb",  title =&gt; "Debet",       width =&gt; 10, align =&gt; "&gt;" },
       { name =&gt; "crd",  title =&gt; "Credit",      width =&gt; 10, align =&gt; "&gt;" },
     ]);
  # Start the reporter.
  $rep-&gt;start;
  # Add data, row by row.
  $rep-&gt;add({ acct =&gt; 1234, desc =&gt; "Received", deb =&gt; "242.33"                  });
  $rep-&gt;add({ acct =&gt; 5678, desc =&gt; "Paid",                      crd =&gt; "699.45" });
  $rep-&gt;add({ acct =&gt; 1259, desc =&gt; "Taxes",    deb =&gt;  "12.00", crd =&gt; "244.00" });
  $rep-&gt;add({               desc =&gt; "TOTAL",    deb =&gt; "254.33", crd =&gt; "943.45" });
  # Finish the reporter.
  $rep-&gt;finish;</code></pre><h2>DESCRIPTION</h2>
<p>Data::Report is a flexible, plugin-driven reporting framework. It makes it easy to define reports that can be produced in text, HTML and CSV. Textual ornaments like extra empty lines, dashed lines, and cell lines can be added in a way similar to HTML style sheets.</p>
<p>The Data::Report framework consists of three parts:</p>
<dl> 
<dt>The plugins</dt> 
<dd>Plugins implement a specific type of report. Standard plugins provided are &quot;Data::Report::Plugin::Text&quot; for textual reports, &quot;Data::Report::Plugin::Html&quot; for HTML reports, and &quot;Data::Report::Plugin::Csv&quot; for CSV (comma-separated) files. <p>Users can, and are encouraged, to develop their own plugins to handle different styles and types of reports.</p> </dd> 
<dt>The base class</dt> 
<dd>The base class &quot;Data::Report::Base&quot; implements the functionality common to all reporters, plus a number of utility functions the plugins can use.</dd> 
<dt>The factory</dt> 
<dd>The actual &quot;Data::Report&quot; module is a factory that creates a reporter for a given report type by selecting the appropriate plugin and returning an instance thereof.</dd>
</dl> <h2>BASIC METHODS</h2>
<p>Note that except for the &quot;create&quot; method, all other methods are actually handled by the plugins and their base class.</p> <h3>create</h3>
<p>Reporter objects are created using the class method &quot;create&quot;. This method takes a hash (or hashref) of arguments to initialise the reporter object.</p>
<p>The actual reporter object is implemented by one of the plugin modules, selected by the &quot;type&quot; argument. Standard plugins are provided for &quot;text&quot;, &quot;HTML&quot; and &quot;CSV&quot; report types. The default type is &quot;text&quot;.</p>
<p>When looking for a plugin to support report type &quot;foo&quot;, the &quot;create&quot; method will first try to load a module &quot;My::Package::Foo&quot; where &quot;My::Package&quot; is the invocant class. If this module cannot be loaded, it will fall back to &quot;Data::Report::Plugin::Foo&quot;. Note that, unless subclassed, the current class will be &quot;Data::Report&quot;.</p>
<p>All other initialisation arguments correspond to attribute setting methods provided by the plugins. For example, the hypothetical call</p>

<pre>  my $rpt = Data::Report-&gt;create(foo =&gt; 1, bar =&gt; &quot;Hello!&quot;);
</pre>
<p>is identical to:</p>

<pre>  my $rpt = Data::Report-&gt;create;
  $rpt-&gt;set_foo(1);
  $rpt-&gt;set_bar(&quot;Hello!&quot;);
</pre>
<p>You can choose any combination at your convenience.</p> <h3>start</h3>
<p>This method indicates that all setup has been completed, and starts the reporter. Note that no output is generated until the &quot;add&quot; method is called.</p>
<p>&quot;start&quot; takes no arguments.</p>
<p>Although this method could be eliminated by automatically starting the reporter upon the first call to &quot;add&quot;, it turns out that an aplicit &quot;start&quot; makes the API much cleaner and makes it easier to catch mistakes.</p> <h3>add</h3>
<p>This method adds a new entry to the report. It takes one single argument, a hash ref of column names and the corresponding values. Missing columns are left blank.</p>
<p>In addition to the column names and values, you can add the special key &quot;_style&quot; to designate a particular style for this entry. What that means depends on the plugin that implements this reporter. For example, the standard HTML reporter plugin prefixes the given style with &quot;r_&quot; to form the class name for the row. The style name should be a simple name, containing letters, digits and underscores, starting with a letter.</p>
<p>Example</p>

<pre>  $rpt-&gt;add({ date   =&gt; &quot;2006-04-31&quot;,
              amount =&gt; 1000,
              descr  =&gt; &quot;First payment&quot;,
              _style =&gt; &quot;plain&quot; });
</pre> <h3>finish</h3>
<p>This method indicates that report generation is complete. After this, you can call &quot;start&quot; again to initiate a new report.</p>
<p>&quot;finish&quot; takes no arguments.</p> <h3>close</h3>
<p>This is a convenience method. If the output stream was set up by the reporter itself (see &quot;set_output&quot;, below), the stream will be closed. Otherwise, this method will be a no-op.</p>
<p>&quot;close&quot; takes no arguments.</p> <h2>ATTRIBUTE HANDLING METHODS</h2> <h3>get_type</h3>
<p>The reporter type.</p> <h3>set_layout</h3>
<p>This is the most important attribute, since it effectively defines the report layout.</p>
<p>This method takes one argument, an array reference. Each element of the array is a hash reference that corresponds to one column in the report. The order of elements definines the order of the columns in the report, but see &quot;set_fields&quot; below.</p>
<p>The following keys are possible in the hash reference:</p>
<dl> 
<dt>&quot;name&quot;</dt> 
<dd>The name of this column. The name should be a simple name, containing letters, digits and underscores, starting with a letter. <p>The standard HTML reporter plugin uses the column name to form a class name for each cell by prefixing with &quot;c_&quot;. Likewise, the classes for the table headings will be formed by prefixing the column names with &quot;h_&quot;. See &quot;ADVANCED EXAMPLES&quot;, below.</p> </dd> 
<dt>&quot;title&quot;</dt> 
<dd>The title of this column. This title is placed in the column heading.</dd> 
<dt>&quot;width&quot;</dt> 
<dd>The width of this column. Relevant for textual reporters only. <p>By default, if a value does not fit in the given width, it will be spread over multiple rows in a pseudo-elegant way. See also the &quot;truncate&quot; key, below.</p> </dd> 
<dt>&quot;align&quot;</dt> 
<dd>The alignment of this column. This can be either &quot;&lt;&quot; for left-aligned columns, or &quot;&gt;&quot; to indicate a right-aligned column.</dd> 
<dt>&quot;truncate&quot;</dt> 
<dd>If true, the values in this column will be truncated to fit the width of the column. Relevant for textual reporters only.</dd>
</dl> <h3>set_style</h3>
<p>This method can be used to set an arbitrary style (a string) whose meaning depends on the implementing plugin. For example, a HTML plugin could use this as the name of the style sheet to use.</p>
<p>The name should be a simple name, containing letters, digits and underscores, starting with a letter.</p> <h3>get_style</h3>
<p>Returns the style, or &quot;default&quot; if none.</p> <h3>set_output</h3>
<p>Designates the destination for the report. The argument can be</p>
<dl> 
<dt>a SCALAR reference</dt> 
<dd>All output will be appended to the designated scalar.</dd> 
<dt>an ARRAY reference</dt> 
<dd>All output lines will be pushed onto the array.</dd> 
<dt>a SCALAR</dt> 
<dd>A file will be created with the given name, and all output will be written to this file. To close the file, use the &quot;close&quot; method described above.</dd> 
<dt>anything else</dt> 
<dd>Anything else will be considered to be a file handle, and treated as such.</dd>
</dl> <h3>set_stylist</h3>
<p>The stylist is a powerful method to control the appearance of the report at the row and cell level. The basic idea is taken from HTML style sheets. By using a stylist, it is possible to add extra spaces and lines to rows and cells in a declarative way.</p>
<p>When used, the stylist should be a reference to a possibly anonymous subroutine with three arguments: the reporter object, the style of a row (as specified with &quot;_style&quot; in the &quot;add&quot; method), and the name of a column as defined in the layout. For table headings, the row name &quot;_head&quot; is used.</p>
<p>The stylist routine will be repeatedly called by the reporter to obtain formatting properties for rows and cells. It should return either nothing, or a hash reference with properties.</p>
<p>When called with only the &quot;row&quot; argument, it should return the properties for this row.</p>
<p>When called with row equal to &quot;*&quot; and a column name, it should return the properties for the given column.</p>
<p>When called with a row and a column name, it should return the properties for the given row/column (cell).</p>
<p>All appropriate properties are merged to form the final set of properties to apply.</p>
<p>The following row properties are recognised. Between parentheses the backends that support them.</p>
<dl> 
<dt>&quot;skip_before&quot;</dt> 
<dd>(Text) Produce an empty line before printing the current row.</dd> 
<dt>&quot;skip_after&quot;</dt> 
<dd>(Text) Produce an empty line after printing the current row, but only if other data follows.</dd> 
<dt>&quot;line_before&quot;</dt> 
<dd>(Text) Draw a line of dashes before printing the current row.</dd> 
<dt>&quot;line_after&quot;</dt> 
<dd>(Text) Draw a line of dashes after printing the current row.</dd> 
<dt>&quot;cancel_skip&quot;</dt> 
<dd>(Text) Cancel the effect of a pending &quot;skip_after&quot;</dd> 
<dt>&quot;ignore&quot;</dt> 
<dd>(All) Ignore this row. Useful for CSV backends where only the raw data matters, and not the totals and such.</dd>
</dl>
<p>The following cell properties are recognised. Between parentheses the backends that support them.</p>
<dl> 
<dt>&quot;indent&quot;</dt> 
<dd>(Text) Indent the contents of this cell with the given amount.</dd> 
<dt>&quot;wrap_indent&quot;</dt> 
<dd>(Text) Indent wrapped contents of this cell with the given amount.</dd> 
<dt>&quot;truncate&quot;</dt> 
<dd>(Text) If true, truncate the contents of this cell to fit the column width.</dd> 
<dt>&quot;line_before&quot;</dt> 
<dd>(Text) Draw a line in the cell before printing the current row. The value of this property indicates the symbol to use to draw the line. If it is 1, dashes are used.</dd> 
<dt>&quot;line_after&quot;</dt> 
<dd>(Text) Draw a line in the cell after printing the current row. The value of this property indicates the symbol to use to draw the line. If it is 1, dashes are used.</dd> 
<dt>&quot;raw_html&quot;</dt> 
<dd>(Html) Do not escape special HTML characters, allowing pre-prepared HTML code to be placed in the output. Use with care.</dd> 
<dt>&quot;ignore&quot;</dt> 
<dd>(All) Ignore this column. Note that to prevent surprising results, the column must be ignored in all applicable styles, including the special style &quot;_head&quot; that controls the heading.</dd> 
<dt>&quot;class&quot;</dt> 
<dd>(Html) Class name to be used for this cell. Default class name is &quot;h_CNAME&quot; for table headings and &quot;c_CNAME&quot; for table rows, where CNAME is the name of the column.</dd>
</dl>
<p>Example:</p>

<pre>  $rep-&gt;set_stylist(sub {
    my ($rep, $row, $col) = @_;
    unless ( $col ) {
        return { line_after =&gt; 1 } if $row eq &quot;total&quot;;
        return;
    }
    return { line_after =&gt; 1 } if $col eq &quot;amount&quot;;
    return;
  });
</pre>
<p>Each reporter provides a standard (dummy) stylist called &quot;_std_stylist&quot;. Overriding this method is equivalent to using &quot;set_stylist&quot;.</p> <h3>get_stylist</h3>
<p>Returns the current stylist, if any.</p> <h3>set_topheading</h3>
<p>Headings consist of two parts, the <i>top heading</i>, and the <i>standard</i> <i>heading</i>. Bij default, the top heading is empty, and the standard heading has the names of the columns with a separator line (depnendent on the plugin used).</p>
<p>This method can be used to designate a subroutine that will provide the top heading of the report.</p>
<p>Example:</p>

<pre>  $rpt-&gt;set_topheading(sub {
    my $self = shift;
    $self-&gt;_print(&quot;Title line 1\n&quot;);
    $self-&gt;_print(&quot;Title line 2\n&quot;);
    $self-&gt;_print(&quot;\n&quot;);
  });
</pre>
<p>Note the use of the reporter provided &quot;_print&quot; method to produce output.</p>
<p>When subclassing a reporter, a method &quot;_top_heading&quot; can be defined to provide the top heading. This is equivalent to an explicit call to &quot;set_topheading&quot;, but doesn't need to be repeatedly and explicitly executed for each new reporter.</p> <h3>get_topheading</h3>
<p>Returns the current top heading routine, if any.</p> <h3>set_heading</h3>
<p>This method can be used to designate a subroutine that provides the standard heading of the report.</p>
<p>In normal cases using this method is not necessary, since setting the top heading will be sufficient.</p>
<p>Each reporter plugin provides a standard heading, implemented in a method called &quot;_std_header&quot;. This is the default value for the &quot;heading&quot; attribute. A user-defined heading can use</p>

<pre>  $self-&gt;SUPER::_std_header;
</pre>
<p>to still get the original standard heading produced.</p>
<p>Example:</p>

<pre>  $rpt-&gt;set_heading(sub {
    my $self = shift;
    $self-&gt;_print(&quot;Title line 1\n&quot;);
    $self-&gt;_print(&quot;Title line 2\n&quot;);
    $self-&gt;_print(&quot;\n&quot;);
    $self-&gt;SUPER::_std_heading;
    $self-&gt;_print(&quot;\n&quot;);
  });
</pre>
<p>Note the use of the reporter provided &quot;_print&quot; method to produce output.</p>
<p>When subclassing a reporter, the method &quot;_std_heading&quot; can be overridden to provide a customized top heading. This is equivalent to an explicit call to &quot;set_topheading&quot;, but doesn't need to be repeatedly and explicitly executed for each new reporter.</p> <h3>get_heading</h3>
<p>Returns the current standard heading routine, if any.</p> <h3>set_fields</h3>
<p>This method can be used to define what columns (fields) should be included in the report and the order they should appear. It takes an array reference with the names of the desired columns.</p>
<p>Example:</p>

<pre>  $rpt-&gt;set_fields([qw(descr amount date)]);
</pre> <h3>get_fields</h3>
<p>Returns the current set of selected columns.</p> <h3>set_width</h3>
<p>This method defines the width for one or more columns. It takes a hash reference with column names and widths. The width may be an absolute number, a relative number (to increase/decrease the width, or a percentage.</p>
<p>Example:</p>

<pre>  $rpt-&gt;set_width({ amount =&gt; 10, desc =&gt; '80%' });
</pre> <h3>get_widths</h3>
<p>Returns a hash with all column names and widths.</p> <h2>ADVANCED EXAMPLES</h2>
<p>This example subclasses Data::Report with an associated plugin for type &quot;text&quot;. Note the use of overriding &quot;_top_heading&quot; and &quot;_std_stylist&quot; to provide special defaults for this reporter.</p>

<pre>  package POC::Report;
  use base qw(Data::Report);
  package POC::Report::Text;
  use base qw(Data::Report::Plugin::Text);
  sub _top_heading {
      my $self = shift;
      $self-&gt;_print(&quot;Title line 1\n&quot;);
      $self-&gt;_print(&quot;Title line 2\n&quot;);
      $self-&gt;_print(&quot;\n&quot;);
  }
  sub _std_stylist {
      my ($rep, $row, $col) = @_;
      if ( $col ) {
          return { line_after =&gt; &quot;=&quot; }
            if $row eq &quot;special&quot; &amp;&amp; $col =~ /^(deb|crd)$/;
      }
      else {
          return { line_after =&gt; 1 } if $row eq &quot;total&quot;;
      }
      return;
  }
</pre>
<p>It can be used as follows:</p>

<pre>  my $rep = POC::Report::-&gt;create(type =&gt; &quot;text&quot;);
  $rep-&gt;set_layout
    ([ { name =&gt; &quot;acct&quot;, title =&gt; &quot;Acct&quot;,   width =&gt; 6  },
       { name =&gt; &quot;desc&quot;, title =&gt; &quot;Report&quot;, width =&gt; 40, align =&gt; &quot;&lt;&quot; },
       { name =&gt; &quot;deb&quot;,  title =&gt; &quot;Debet&quot;,  width =&gt; 10, align =&gt; &quot;&lt;&quot; },
       { name =&gt; &quot;crd&quot;,  title =&gt; &quot;Credit&quot;, width =&gt; 10, align =&gt; &quot;&gt;&quot; },
     ]);
  $rep-&gt;start;
  $rep-&gt;add({ acct =&gt; &quot;one&quot;, desc =&gt; &quot;two&quot;, deb =&gt; &quot;three&quot;, crd =&gt; &quot;four&quot;, _style =&gt; &quot;normal&quot; });
  $rep-&gt;add({ acct =&gt; &quot;one&quot;, desc =&gt; &quot;two&quot;, deb =&gt; &quot;three&quot;, crd =&gt; &quot;four&quot;, _style =&gt; &quot;normal&quot; });
  $rep-&gt;add({ acct =&gt; &quot;one&quot;, desc =&gt; &quot;two&quot;, deb =&gt; &quot;three&quot;, crd =&gt; &quot;four&quot;, _style =&gt; &quot;special&quot;});
  $rep-&gt;add({ acct =&gt; &quot;one&quot;, desc =&gt; &quot;two&quot;, deb =&gt; &quot;three&quot;, crd =&gt; &quot;four&quot;, _style =&gt; &quot;total&quot;  });
  $rep-&gt;finish;
</pre>
<p>The output will look like:</p>

<pre>  Title line 1
  Title line 2
  Acct                                      Report  Debet           Credit
  ------------------------------------------------------------------------
  one                                          two  three             four
  one                                          two  three             four
  one                                          two  three             four
                                                    ==========  ==========
  one                                          two  three             four
  ------------------------------------------------------------------------
</pre>
<p>This is a similar example for a HTML reporter:</p>

<pre>  package POC::Report;
  use base qw(Data::Report);
  package POC::Report::Html;
  use base qw(Data::Report::Plugin::Html);
  sub start {
      my $self = shift;
      $self-&gt;{_title1} = shift;
      $self-&gt;{_title2} = shift;
      $self-&gt;{_title3} = shift;
      $self-&gt;SUPER::start;
  }
  sub _top_heading {
      my $self = shift;
      $self-&gt;_print(&quot;&lt;html&gt;\n&quot;,
                    &quot;&lt;head&gt;\n&quot;,
                    &quot;&lt;title&gt;&quot;, $self-&gt;_html($self-&gt;{_title1}), &quot;&lt;/title&gt;\n&quot;,
                    '&lt;link rel=&quot;stylesheet&quot; href=&quot;css/', $self-&gt;get_style, '.css&quot;&gt;', &quot;\n&quot;,
                    &quot;&lt;/head&gt;\n&quot;,
                    &quot;&lt;body&gt;\n&quot;,
                    &quot;&lt;p class=\&quot;title\&quot;&gt;&quot;, $self-&gt;_html($self-&gt;{_title1}), &quot;&lt;/p&gt;\n&quot;,
                    &quot;&lt;p class=\&quot;subtitle\&quot;&gt;&quot;, $self-&gt;_html($self-&gt;{_title2}), &quot;&lt;br&gt;\n&quot;,
                    $self-&gt;_html($self-&gt;{_title3}), &quot;&lt;/p&gt;\n&quot;);
  }
  sub finish {
      my $self = shift;
      $self-&gt;SUPER::finish;
      $self-&gt;_print(&quot;&lt;/body&gt;\n&lt;/html&gt;\n&quot;);
  }
</pre>
<p>Note that it defines an alternative &quot;start&quot; method, that is used to pass in additional parameters for title fields.</p>
<p>The method &quot;_html&quot; is a convenience method provided by the framework. It returns its argument with sensitive characters escaped by HTML entities.</p>
<p>It can be used as follows:</p>

<pre>  package main;
  my $rep = POC::Report::-&gt;create(type =&gt; &quot;html&quot;);
  $rep-&gt;set_layout
    ([ { name =&gt; &quot;acct&quot;, title =&gt; &quot;Acct&quot;,   width =&gt; 6  },
       { name =&gt; &quot;desc&quot;, title =&gt; &quot;Report&quot;, width =&gt; 40, align =&gt; &quot;&lt;&quot; },
       { name =&gt; &quot;deb&quot;,  title =&gt; &quot;Debet&quot;,  width =&gt; 10, align =&gt; &quot;&lt;&quot; },
       { name =&gt; &quot;crd&quot;,  title =&gt; &quot;Credit&quot;, width =&gt; 10, align =&gt; &quot;&gt;&quot; },
     ]);
  $rep-&gt;start(qw(Title_One Title_Two Title_Three_Left&amp;Right));
  $rep-&gt;add({ acct =&gt; &quot;one&quot;, desc =&gt; &quot;two&quot;, deb =&gt; &quot;three&quot;, crd =&gt; &quot;four&quot;, _style =&gt; &quot;normal&quot; });
  $rep-&gt;add({ acct =&gt; &quot;one&quot;, desc =&gt; &quot;two&quot;, deb =&gt; &quot;three&quot;, crd =&gt; &quot;four&quot;, _style =&gt; &quot;normal&quot; });
  $rep-&gt;add({ acct =&gt; &quot;one&quot;, desc =&gt; &quot;two&quot;, deb =&gt; &quot;three&quot;, crd =&gt; &quot;four&quot;, _style =&gt; &quot;normal&quot; });
  $rep-&gt;add({ acct =&gt; &quot;one&quot;, desc =&gt; &quot;two&quot;, deb =&gt; &quot;three&quot;, crd =&gt; &quot;four&quot;, _style =&gt; &quot;total&quot;  });
  $rep-&gt;finish;
</pre>
<p>The output will look like this:</p>

<pre>  &lt;html&gt;
  &lt;head&gt;
  &lt;title&gt;Title_One&lt;/title&gt;
  &lt;link rel=&quot;stylesheet&quot; href=&quot;css/default.css&quot;&gt;
  &lt;/head&gt;
  &lt;body&gt;
  &lt;p class=&quot;title&quot;&gt;Title_One&lt;/p&gt;
  &lt;p class=&quot;subtitle&quot;&gt;Title_Two&lt;br&gt;
  Title_Three_Left&amp;amp;Right&lt;/p&gt;
  &lt;table class=&quot;main&quot;&gt;
  &lt;tr class=&quot;head&quot;&gt;
  &lt;th align=&quot;left&quot; class=&quot;h_acct&quot;&gt;Acct&lt;/th&gt;
  &lt;th align=&quot;left&quot; class=&quot;h_desc&quot;&gt;Report&lt;/th&gt;
  &lt;th align=&quot;right&quot; class=&quot;h_deb&quot;&gt;Debet&lt;/th&gt;
  &lt;th align=&quot;right&quot; class=&quot;h_crd&quot;&gt;Credit&lt;/th&gt;
  &lt;/tr&gt;
  &lt;tr class=&quot;r_normal&quot;&gt;
  &lt;td align=&quot;left&quot; class=&quot;c_acct&quot;&gt;one&lt;/td&gt;
  &lt;td align=&quot;left&quot; class=&quot;c_desc&quot;&gt;two&lt;/td&gt;
  &lt;td align=&quot;right&quot; class=&quot;c_deb&quot;&gt;three&lt;/td&gt;
  &lt;td align=&quot;right&quot; class=&quot;c_crd&quot;&gt;four&lt;/td&gt;
  &lt;/tr&gt;
  &lt;tr class=&quot;r_normal&quot;&gt;
  &lt;td align=&quot;left&quot; class=&quot;c_acct&quot;&gt;one&lt;/td&gt;
  &lt;td align=&quot;left&quot; class=&quot;c_desc&quot;&gt;two&lt;/td&gt;
  &lt;td align=&quot;right&quot; class=&quot;c_deb&quot;&gt;three&lt;/td&gt;
  &lt;td align=&quot;right&quot; class=&quot;c_crd&quot;&gt;four&lt;/td&gt;
  &lt;/tr&gt;
  &lt;tr class=&quot;r_normal&quot;&gt;
  &lt;td align=&quot;left&quot; class=&quot;c_acct&quot;&gt;one&lt;/td&gt;
  &lt;td align=&quot;left&quot; class=&quot;c_desc&quot;&gt;two&lt;/td&gt;
  &lt;td align=&quot;right&quot; class=&quot;c_deb&quot;&gt;three&lt;/td&gt;
  &lt;td align=&quot;right&quot; class=&quot;c_crd&quot;&gt;four&lt;/td&gt;
  &lt;/tr&gt;
  &lt;tr class=&quot;r_total&quot;&gt;
  &lt;td align=&quot;left&quot; class=&quot;c_acct&quot;&gt;one&lt;/td&gt;
  &lt;td align=&quot;left&quot; class=&quot;c_desc&quot;&gt;two&lt;/td&gt;
  &lt;td align=&quot;right&quot; class=&quot;c_deb&quot;&gt;three&lt;/td&gt;
  &lt;td align=&quot;right&quot; class=&quot;c_crd&quot;&gt;four&lt;/td&gt;
  &lt;/tr&gt;
  &lt;/table&gt;
  &lt;/body&gt;
  &lt;/html&gt;
</pre>
<p>See also the examples in &quot;t/09poc*.t&quot;.</p> <h2>AUTHOR</h2>
<p>Johan Vromans, &quot;&lt;jvromans at squirrel.nl&gt;&quot;</p> <h2>BUGS</h2>
<p><i>Disclaimer: This module is derived from actual working code, that I</i> <i>turned into a generic CPAN module. During the process, some features</i> <i>may have become unstable, but that will be cured in time. Also, it is</i> <i>possible that revisions of the API will be necessary when new</i> <i>functionality is added.</i></p>
<p>Please report any bugs or feature requests to &quot;bug-data-report at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Data-Report&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>Development of this module takes place on GitHub: &lt;https://github.com/sciurius/perl-Data-Report&gt;.</p>
<p>After installing, you can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Data::Report
</pre>
<p>Please report any bugs or feature requests using the issue tracker on GitHub.</p>  <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2006,2008,2020 Squirrel Consultancy, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
