---
title: "Excel::Template(3)"
name: "excel-template"
section: "3"
letter: "e"
url: "/docs/linux/man/3-excel-template/"
description: "Excel::Template – Excel::Template"
---

<p>Excel::Template – Excel::Template</p> <h2>SYNOPSIS</h2>
<p>First, make a template. This is an XML file, describing the layout of the spreadsheet.</p><p>For example, test.xml:</p><pre><code>  &lt;workbook&gt;
      &lt;worksheet name="tester"&gt;
          &lt;cell text="$HOME" /&gt;
          &lt;cell text="$PATH" /&gt;
      &lt;/worksheet&gt;
  &lt;/workbook&gt;</code></pre><p>Now, create a small program to use it:</p><pre><code>  #!/usr/bin/perl -w
  use strict;
  use Excel::Template;
  # Create the Excel template
  my $template = Excel::Template-&gt;new(
      filename =&gt; 'test.xml',
  );
  # Add a few parameters
  $template-&gt;param(
      HOME =&gt; $ENV{HOME},
      PATH =&gt; $ENV{PATH},
  );
  $template-&gt;write_file('test.xls');</code></pre><p>If everything worked, then you should have a spreadsheet called text.xls in your working directory that looks something like:</p><pre><code>             A                B                C
    +----------------+----------------+----------------
  1 | /home/me       | /bin:/usr/bin  |
    +----------------+----------------+----------------
  2 |                |                |
    +----------------+----------------+----------------
  3 |                |                |</code></pre><h2>DESCRIPTION</h2>
<p>This is a module used for templating Excel files. Its genesis came from the need to use the same datastructure as HTML::Template, but provide Excel files instead. The existing modules don't do the trick, as they require replication of logic that's already been done within HTML::Template.</p> <h2>MOTIVATION</h2>
<p>I do a lot of Perl/CGI for reporting purposes. In nearly every place I've been, I've been asked for HTML, PDF, and Excel. HTML::Template provides the first, and PDF::Template does the second pretty well. But, generating Excel was the sticking point. I already had the data structure for the other templating modules, but I just didn't have an easy mechanism to get that data structure into an XLS file.</p> <h2>USAGE</h2> <h3><b>new()</b></h3>
<p>This creates a Excel::Template object.</p>
<p><i>Parameters</i></p>
<ul> <li>FILE / FILENAME <p>Excel::Template will parse the template in the given file or filehandle automatically. (You can also use the <b>parse()</b> method, described below.)</p> <p>If you want to use the __DATA__ section, you can do so by passing</p>  <pre>  FILE =&gt; \*DATA
    </pre> </li> <li>RENDERER <p>The default rendering engine is Spreadsheet::WriteExcel. You may, if you choose, change that to another choice. The legal values are:</p> </li>
</ul> <ul> <li>Excel::Template-&gt;RENDER_NML <p>This is the default of Spreadsheet::WriteExcel.</p> </li> <li>Excel::Template-&gt;RENDER_BIG <p>This attempts to load Spreadsheet::WriteExcel::Big.</p> </li> <li>Excel::Template-&gt;RENDER_XML <p>This attempts to load Spreadsheet::WriteExcelXML.</p> </li>
</ul> 
<dl> 
<dt>•</dt> 
<dd>USE_UNICODE <p>This will use Unicode::String to represent strings instead of Perl's internal string handling. You must already have Unicode::String installed on your system.</p> <p>The USE_UNICODE parameter will be ignored if you are using Perl 5.8 or higher as Perl's internal string handling is unicode-aware.</p> <p>NOTE: Certain older versions of OLE::Storage_Lite and mod_perl clash for some reason. Upgrading to the latest version of OLE::Storage_Lite should fix the problem.</p> </dd>
</dl>
<p><i>Deprecated</i></p>
<dl> 
<dt>•</dt> 
<dd>BIG_FILE <p>Instead, use RENDERER =&gt; Excel::Template-&gt;RENDER_BIG</p> </dd>
</dl> <h3><b>param()</b></h3>
<p>This method is exactly like HTML::Template's <b>param()</b> method.</p> <h3><b>parse()</b> / <b>parse_xml()</b></h3>
<p>This method actually parses the template file. It can either be called separately or through the <b>new()</b> call. It will <b>die()</b> if it runs into a situation it cannot handle.</p>
<p>If a filename is passed in (vs. a filehandle), the directory name will be passed in to XML::Parser as the <i>Base</i> parameter. This will allow for XML directives to work as expected.</p> <h3><b>write_file()</b></h3>
<p>Create the Excel file and write it to the specified filename, if possible. (This is when the actual merging of the template and the parameters occurs.)</p> <h3><b>output()</b></h3>
<p>It will act just like HTML::Template's <b>output()</b> method, returning the resultant file as a stream, usually for output to the web. (This is when the actual merging of the template and the parameters occurs.)</p> <h3><b>register()</b></h3>
<p>This allows you to register a class as handling a node. q.v. Excel::Template::Factory for more info.</p> <h2>SUPPORTED NODES</h2>
<p>This is a partial list of nodes. See the other classes in this distro for more details on specific parameters and the like.</p>
<p>Every node can set the ROW and COL parameters. These are the actual ROW/COL values that the next CELL-type tag will write into.</p>
<ul> <li>WORKBOOK <p>This is the node representing the workbook. It is the parent for all other nodes.</p> </li> <li>WORKSHEET <p>This is the node representing a given worksheet.</p> </li> <li>IF <p>This node represents a conditional expression. Its children may or may not be rendered. It behaves just like HTML::Template's TMPL_IF.</p> </li> <li>LOOP <p>This node represents a loop. It behaves just like HTML::Template's TMPL_LOOP.</p> </li> <li>ROW <p>This node represents a row of data. This is the 1 in A1. There is no COLUMN node, as of yet.</p> </li> <li>FORMAT <p>This node varies the format for its children. All formatting options supported in Spreadsheet::WriteExcel are supported here. There are also a number of formatting shortcuts, such as BOLD and ITALIC.</p> </li> <li>BACKREF <p>This refers back to a cell previously named.</p> </li> <li>CELL <p>This is the actual cell in a spreadsheet.</p> </li> <li>FORMULA <p>This is a formula in a spreadsheet.</p> </li> <li>RANGE <p>This is a BACKREF for a number of identically-named cells.</p> </li> <li>VAR <p>This is a variable. It is generally used when the 'text' attribute isn't sufficient.</p> </li>
</ul> <h2>BUGS</h2>
<p>None, that I know of.</p> <h2>SUPPORT</h2>
<p>This is production quality software, used in several production web applications.</p> <h2>MAINTAINERS</h2>
<pre>    Jens Gassmann &lt;jegade@cpan.org&gt;
    Robert Bohne &lt;rbo@cpan.org&gt;
    Rob Kinyon &lt;rkinyon@cpan.org&gt;
</pre> <h2>CONTRIBUTORS</h2>
<p>There is a mailing list at http://groups.google.com/group/ExcelTemplate or exceltemplate@googlegroups.com</p> <h3>Robert Bohne &lt;rbo@cpan.org&gt;</h3>
<ul> <li>Swichting to Module::Install</li> <li>Add autofilter to worksheet</li>
</ul> <h3>Robert Graff</h3>
<ul> <li>Finishing formats</li> <li>Fixing several bugs in worksheet naming</li>
</ul> <h3>Jens Gassmann</h3>
<dl> 
<dt>•</dt> 
<dd>Add hide_gridlines to worksheet</dd>
</dl> <h2>TEST COVERAGE</h2>
<p>I use Devel::Cover to test the coverage of my tests. Every release, I intend to improve these numbers.</p>
<p>Excel::Template is also part of the CPAN Kwalitee initiative, being one of the top 100 non-core modules downloaded from CPAN. If you wish to help out, please feel free to contribute tests, patches, and/or suggestions.</p>

<pre>  ---------------------------- ------ ------ ------ ------ ------ ------ ------
  File                           stmt   bran   cond    sub    pod   time  total
  ---------------------------- ------ ------ ------ ------ ------ ------ ------
  blib/lib/Excel/Template.pm     93.8   60.0   58.8  100.0  100.0   31.8   83.3
  ...ib/Excel/Template/Base.pm   94.4   50.0    n/a  100.0    0.0    4.4   80.0
  ...cel/Template/Container.pm  100.0   50.0   33.3  100.0    0.0    2.0   83.3
  ...emplate/Container/Bold.pm  100.0    n/a    n/a  100.0    0.0    0.1   95.0
  .../Container/Conditional.pm   95.9   90.0   66.7  100.0    0.0    0.3   91.0
  ...plate/Container/Format.pm  100.0    n/a    n/a  100.0    0.0    1.5   96.8
  ...plate/Container/Hidden.pm  100.0    n/a    n/a  100.0    0.0    0.0   95.0
  ...plate/Container/Italic.pm  100.0    n/a    n/a  100.0    0.0    0.0   95.0
  ...ainer/KeepLeadingZeros.pm  100.0  100.0    n/a  100.0    0.0    0.0   96.3
  ...plate/Container/Locked.pm  100.0    n/a    n/a  100.0    0.0    0.0   95.0
  ...emplate/Container/Loop.pm   96.8   50.0   50.0  100.0    0.0    0.1   82.7
  ...late/Container/Outline.pm  100.0    n/a    n/a  100.0    0.0    0.0   95.0
  ...Template/Container/Row.pm  100.0   75.0    n/a  100.0    0.0    0.1   90.6
  ...mplate/Container/Scope.pm  100.0    n/a    n/a  100.0    n/a    0.0  100.0
  ...plate/Container/Shadow.pm  100.0    n/a    n/a  100.0    0.0    0.0   95.0
  ...te/Container/Strikeout.pm  100.0    n/a    n/a  100.0    0.0    0.0   95.0
  ...ate/Container/Workbook.pm  100.0    n/a    n/a  100.0    n/a    7.0  100.0
  ...te/Container/Worksheet.pm   95.5   87.5  100.0  100.0    0.0    1.1   90.2
  ...Excel/Template/Context.pm   98.0   80.0   75.0  100.0   73.3   17.0   90.7
  ...Excel/Template/Element.pm  100.0    n/a    n/a  100.0    n/a    0.1  100.0
  ...mplate/Element/Backref.pm  100.0   50.0   33.3  100.0    0.0    0.1   87.1
  .../Template/Element/Cell.pm   97.9   75.0   80.0  100.0    0.0    5.6   88.6
  ...mplate/Element/Formula.pm  100.0    n/a    n/a  100.0    0.0    0.0   94.1
  ...te/Element/FreezePanes.pm  100.0    n/a    n/a  100.0    0.0    0.0   95.5
  ...Template/Element/Image.pm  100.0  100.0    n/a  100.0    0.0    0.0   94.3
  ...Template/Element/Range.pm  100.0   66.7    n/a  100.0    0.0    0.1   88.9
  ...l/Template/Element/Var.pm  100.0    n/a    n/a  100.0    0.0    0.0   94.1
  ...Excel/Template/Factory.pm  100.0   73.1   66.7  100.0  100.0   22.3   91.4
  .../Excel/Template/Format.pm   98.4   75.0   33.3  100.0   66.7    2.6   90.5
  ...xcel/Template/Iterator.pm   98.6   80.0   70.6  100.0   50.0    0.3   88.8
  ...el/Template/TextObject.pm   92.9   62.5   33.3  100.0    0.0    3.3   80.9
  Total                          97.8   74.7   64.6  100.0   35.7  100.0   89.4
  ---------------------------- ------ ------ ------ ------ ------ ------ ------
</pre> <h2>COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), HTML::Template, Spreadsheet::WriteExcel</p>
