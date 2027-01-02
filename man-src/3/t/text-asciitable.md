---
title: "Text::ASCIITable(3)"
name: "text-asciitable"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-asciitable/"
description: "Text::ASCIITable – Create a nice formatted table using ASCII characters."
---

<p>Text::ASCIITable – Create a nice formatted table using ASCII characters.</p> <h2>SHORT DESCRIPTION</h2>
<p>Pretty nifty if you want to output dynamic text to your console or other fixed-size-font displays, and at the same time it will display it in a nice human-readable, or &quot;cool&quot; way.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::ASCIITable;
  $t = Text::ASCIITable-&gt;new({ headingText =&gt; 'Basket' });
  
  $t-&gt;setCols('Id','Name','Price');
  $t-&gt;addRow(1,'Dummy product 1',24.4);
  $t-&gt;addRow(2,'Dummy product 2',21.2);
  $t-&gt;addRow(3,'Dummy product 3',12.3);
  $t-&gt;addRowLine();
  $t-&gt;addRow('','Total',57.9);
  print $t;
  
  # Result:
  .------------------------------.
  |            Basket            |
  +----+-----------------+-------+
  | Id | Name            | Price |
  +----+-----------------+-------+
  |  1 | Dummy product 1 |  24.4 |
  |  2 | Dummy product 2 |  21.2 |
  |  3 | Dummy product 3 |  12.3 |
  +----+-----------------+-------+
  |    | Total           |  57.9 |
  '----+-----------------+-------'</code></pre><h2>FUNCTIONS</h2> <h3>new(options)</h3>
<p>Initialize a new table. You can specify output-options. For more options, check out the usage for <b>setOptions()</b></p>

<pre>  Usage:
  $t = Text::ASCIITable-&gt;new();
  Or with options:
  $t = Text::ASCIITable-&gt;new({ hide_Lastline =&gt; 1, reportErrors =&gt; 0});
</pre> <h3>setCols(@cols)</h3>
<p>Define the columns for the table(compare with &lt;TH&gt; in HTML). For example &quot;setCols(['Id','Nick','Name'])&quot;. <b>Note</b> that you cannot add Cols after you have added a row. Multiline columnnames are allowed.</p> <h3>addRow(@collist)</h3>
<p>Adds one row to the table. This must be an array of strings. If you defined 3 columns. This array must have 3 items in it. And so on. Should be self explanatory. The strings can contain newlines.</p>

<pre>  Note: It does not require argument to be an array, thus;
  $t-&gt;addRow(['id','name']) and $t-&gt;addRow('id','name') does the same thing.
</pre>
<p>This module is also overloaded to accept push. To construct a table with the use of overloading you might do the following:</p>

<pre>  $t = Text::ASCIITable-&gt;new();
  $t-&gt;setCols('one','two','three','four');
  push @$t, ( &quot;one\ntwo&quot; ) x 4; # Replaces $t-&gt;addrow();
  print $t;                     # Replaces print $t-&gt;draw();
  
  Which would construct:
   .-----+-----+-------+------.
   | one | two | three | four |
   |=----+-----+-------+-----=|
   | one | one | one   | one  |  # Note that theese two lines
   | two | two | two   | two  |  # with text are one singe row.
   '-----+-----+-------+------'
</pre>
<p>There is also possible to give this function an array of arrayrefs and hence support the output from DBI::selectall_arrayref($sql) without changes.</p>

<pre>  Example of multiple-rows pushing:
  $t-&gt;addRow([
    [ 1, 2, 3 ],
    [ 4, 5, 6 ],
    [ 7, 8, 9 ],
  ]);
</pre> <h3>addRowLine([$row])</h3>
<p>Will add a line after the current row. As an argument, you may specify after which row you want a line (first row is 1) or an array of row numbers. (HINT: If you want a line after every row, read about the drawRowLine option in <b>setOptions()</b>)</p>
<p>Example without arguments: <br/> $t-&gt;addRow('one','two','three'); <br/> $t-&gt;<b>addRowLine()</b>; <br/> $t-&gt;addRow('one','two','three');</p>
<p>Example with argument: <br/> $t-&gt;addRow('one','two','three'); <br/> $t-&gt;addRow('one','two','three'); <br/> $t-&gt;addRow('one','two','three'); <br/> $t-&gt;addRow('one','two','three'); <br/> $t-&gt;<b>addRowLine</b>(1); # or multiple: $t-&gt;addRowLine([2,3]);</p> <h3>alignCol($col,$direction) or alignCol({col1 =&gt; direction1, col2 =&gt; direction2, ... })</h3>
<p>Given a columnname, it aligns all data to the given direction in the table. This looks nice on numerical displays in a column. The column names in the table will be unaffected by the alignment. Possible directions is: left, center, right, justify, auto or your own subroutine. (Hint: Using auto(default), aligns numbers right and text left)</p> <h3>alignColName($col,$direction)</h3>
<p>Given a columnname, it aligns the columnname in the row explaining columnnames, to the given direction. (auto,left,right,center,justify or a subroutine) (Hint: Overrides the 'alignHeadRow' option for the specified column.)</p> <h3>setColWidth($col,$width,$strict)</h3>
<p>Wordwrapping/strict size. Set a max-width(in chars) for a column. If last parameter is 1, the column will be set to the specified width, even if no text is that long.</p>

<pre> Usage:
  $t-&gt;setColWidth('Description',30);
</pre> <h3><b>getTableWidth()</b></h3>
<p>If you need to know how wide your table will be before you draw it. Use this function.</p> <h3>setOptions(name,value) or setOptions({ option1 =&gt; value1, option2 =&gt; value2, ... })</h3>
<p>Use this to set options like: hide_FirstLine,reportErrors, etc.</p>

<pre>  Usage:
  $t-&gt;setOptions('hide_HeadLine',1);
  
  Or set more than one option on the fly:
  $t-&gt;setOptions({ hide_HeadLine =&gt; 1, hide_HeadRow =&gt; 1 });
</pre>
<p><b>Possible Options</b></p>
<dl> 
<dt>hide_HeadRow</dt> 
<dd>Hides output of the columnlisting. Together with hide_HeadLine, this makes a table only show the rows. (However, even though the column-names will not be shown, they will affect the output if they have for example ridiculoustly long names, and the rows contains small amount of info. You would end up with a lot of whitespace)</dd> 
<dt>reportErrors</dt> 
<dd>Set to 0 to disable error reporting. Though if a function encounters an error, it will still return the value 1, to tell you that things didn't go exactly as they should.</dd> 
<dt>allowHTML</dt> 
<dd>If you are going to use Text::ASCIITable to be shown on HTML pages, you should set this option to 1 when you are going to use HTML tags to for example color the text inside the rows, and you want the browser to handle the table correct.</dd> 
<dt>allowANSI</dt> 
<dd>If you use ANSI codes like &lt;ESC&gt;[1mHi this is bold&lt;ESC&gt;[m or similar. This option will make the table to be displayed correct when showed in a ANSI compliant terminal. Set this to 1 to enable. There is an example of ANSI support in this package, named ansi-example.pl.</dd> 
<dt>alignHeadRow</dt> 
<dd>Set which direction the Column-names(in the headrow) are supposed to point. Must be left, right, center, justify, auto or a user-defined subroutine.</dd> 
<dt>hide_FirstLine, hide_HeadLine, hide_LastLine</dt> 
<dd>Speaks for it self?</dd> 
<dt>drawRowLine</dt> 
<dd>Set this to 1 to print a line between each row. You can also define the outputstyle of this line in the <b>draw()</b> function.</dd> 
<dt>headingText</dt> 
<dd>Add a heading above the columnnames/rows which uses the whole width of the table to output a heading/title to the table. The heading-part of the table is automatically shown when the headingText option contains text. <b>Note:</b> If this text is so long that it makes the table wider, it will not hesitate to change width of columns that have &quot;strict width&quot;. <p>It supports multiline, and with Text::ASCIITable::Wrap you may wrap your text before entering it, to prevent the title from expanding the table. Internal wrapping-support for headingText might come in the future.</p> </dd> 
<dt>headingAlign</dt> 
<dd>Align the heading(as mentioned above) to left, right, center, auto or using a subroutine.</dd> 
<dt>headingStartChar, headingStopChar</dt> 
<dd>Choose the startingchar and endingchar of the row where the title is. The default is '|' on both. If you didn't understand this, try reading about the <b>draw()</b> function.</dd> 
<dt>cb_count</dt> 
<dd>Set the callback subroutine to use when counting characters inside the table. This is useful to make support for having characters or codes inside the table that are not shown on the screen to the user, so the table should not count these characters. This could be for example HTML tags, or ANSI codes. Though those two examples are alredy supported internally with the allowHTML and allowANSI, options. This option expects a CODE reference. (\&amp;callback_function)</dd> 
<dt>undef_as</dt> 
<dd>Sets the replacing string that replaces an undef value sent to <b>addRow()</b> (or even the overloaded push version of <b>addRow()</b>). The default value is an empty string ''. An example of use would be to set it to '(undef)', to show that the input really was undefined.</dd> 
<dt>chaining</dt> 
<dd>Set this to 1 to support chainging of methods. The default is 0, where the methods return 1 if they come upon an error as mentioned in the reportErrors option description.  <pre>  Usage example:
  print Text::ASCIITable-&gt;new({ chaining =&gt; 1 })
    -&gt;setCols('One','Two','Three')
    -&gt;addRow([
      [ 1, 2, 3 ],
      [ 4, 5, 6 ],
      [ 7, 8, 9 ],
      ])
    -&gt;draw();
    </pre> <p>Note that -&gt;<b>draw()</b> can be omitted, since Text::ASCIITable is overloaded to print the table by default.</p> </dd>
</dl> <h3>draw([@topdesign,@toprow,@middle,@middlerow,@bottom,@rowline])</h3>
<p>All the arrays containing the layout is optional. If you want to make your own &quot;design&quot; to the table, you can do that by giving this method these arrays containing information about which characters to use where.</p>
<p><b>Custom tables</b></p>
<p>The draw method takes 6 arrays of strings to define the layout. The first, third, fifth and sixth is <b>LINE</b> layout and the second and fourth is <b>ROW</b> layout. The &quot;fourth&quot; parameter is repeated for each row in the table. The sixth parameter is only used if drawRowLine is enabled.</p>

<pre> $t-&gt;draw(&lt;LINE&gt;,&lt;ROW&gt;,&lt;LINE&gt;,&lt;ROW&gt;,&lt;LINE&gt;,[&lt;ROWLINE&gt;])
</pre>
<dl> 
<dt>LINE</dt> 
<dd>Takes an array of 4 strings. For example &quot;['|','|','-','+']&quot;</dd>
</dl> <ul> <li>LEFT - Defines the left chars. May be more than one char.</li> <li>RIGHT - Defines the right chars. May be more then one char.</li> <li>LINE - Defines the char used for the line. <b>Must be only one char</b>.</li> <li>DELIMETER - Defines the char used for the delimiters. <b>Must be only one char</b>.</li>
</ul> 
<dl> 
<dt>ROW</dt> 
<dd>Takes an array of 3 strings. You should not give more than one char to any of these parameters, if you do.. it will probably destroy the output.. Unless you do it with the knowledge of how it will end up. An example: &quot;['|','|','+']&quot;</dd>
</dl> <ul> <li>LEFT - Define the char used for the left side of the table.</li> <li>RIGHT - Define the char used for the right side of the table.</li> <li>DELIMETER - Defines the char used for the delimiters.</li>
</ul> 
<p>Examples:</p>
<p>The easiest way:</p>

<pre> print $t;
</pre>
<p>Explanatory example:</p>

<pre> print $t-&gt;draw( ['L','R','l','D'],  # LllllllDllllllR
                 ['L','R','D'],      # L info D info R
                 ['L','R','l','D'],  # LllllllDllllllR
                 ['L','R','D'],      # L info D info R
                 ['L','R','l','D']   # LllllllDllllllR
                );
</pre>
<p>Nice example:</p>

<pre> print $t-&gt;draw( ['.','.','-','-'],   # .-------------.
                 ['|','|','|'],       # | info | info |
                 ['|','|','-','-'],   # |-------------|
                 ['|','|','|'],       # | info | info |
                 [' \\','/ ','_','|'] #  \_____|_____/
                );
</pre>
<p>Nice example2:</p>

<pre> print $t-&gt;draw( ['.=','=.','-','-'],   # .=-----------=.
                 ['|','|','|'],         # | info | info |
                 ['|=','=|','-','+'],   # |=-----+-----=|
                 ['|','|','|'],         # | info | info |
                 [&quot;'=&quot;,&quot;='&quot;,'-','-']    # '=-----------='
                );
</pre>
<p>With Options:</p>

<pre> $t-&gt;setOptions('drawRowLine',1);
 print $t-&gt;draw( ['.=','=.','-','-'],   # .=-----------=.
                 ['|','|','|'],         # | info | info |
                 ['|-','-|','=','='],   # |-===========-|
                 ['|','|','|'],         # | info | info |
                 [&quot;'=&quot;,&quot;='&quot;,'-','-'],   # '=-----------='
                 ['|=','=|','-','+']    # rowseperator
                );
 Which makes this output:
   .=-----------=.
   | col1 | col2 |
   |-===========-|
   | info | info |
   |=-----+-----=| &lt;-- rowseperator between each row
   | info | info |
   '=-----------='
</pre>
<p>A tips is to enable allowANSI, and use the extra charset in your terminal to create a beautiful table. But don't expect to get good results if you use ANSI-formatted table with $t-&gt;drawPage.</p>
<p><b>User-defined subroutines for aligning</b></p>
<p>If you want to format your text more throughoutly than &quot;auto&quot;, or think you have a better way of aligning text; you can make your own subroutine.</p>

<pre>  Here's a exampleroutine that aligns the text to the right.
  
  sub myownalign_cb {
    my ($text,$length,$count,$strict) = @_;
    $text = (&quot; &quot; x ($length - $count)) . $text;
    return substr($text,0,$length) if ($strict);
    return $text;
  }
  $t-&gt;alignCol('Info',\&amp;myownalign_cb);
</pre>
<p><b>User-defined subroutines for counting</b></p>
<p>This is a feature to use if you are not happy with the internal allowHTML or allowANSI support. Given is an example of how you make a count-callback that makes ASCIITable support ANSI codes inside the table. (would make the same result as setting allowANSI to 1)</p>

<pre>  $t-&gt;setOptions('cb_count',\&amp;myallowansi_cb);
  sub myallowansi_cb {
    $_=shift;
    s/\33\[(\d+(;\d+)?)?[musfwhojBCDHRJK]//g;
    return length($_);
  }
</pre> <h3>drawPage($page,@topdesign,@toprow,@middle,@middlerow,@bottom,@rowline)</h3>
<p>If you don't want your table to be wider than your screen you can use this with $t-&gt;setOptions('outputWidth',40) to set the max size of the output.</p>
<p>Example:</p>

<pre>  $t-&gt;setOptions('outputWidth',80);
  for my $page (1..$t-&gt;pageCount()) {
    print $t-&gt;drawPage($page).&quot;\n&quot;;
    print &quot;continued..\n\n&quot;;
  }
</pre> <h2>FEATURES</h2>
<p>In case you need to know if this module has what you need, I have made this list of features included in Text::ASCIITable.</p>
<dl> 
<dt>Configurable layout</dt> 
<dd>You can easily alter how the table should look, in many ways. There are a few examples in the <b>draw()</b> section of this documentation. And you can remove parts of the layout or even add a heading-part to the table.</dd> 
<dt>Text Aligning</dt> 
<dd>Align the text in a column auto(matically), left, right, center or justify. Usually you want to align text to right if you only have numbers in that row. The 'auto' direction aligns text to left, and numbers to the right. The 'justify' alignment evens out your text on each line, so the first and the last word always are at the beginning and the end of the current line. This gives you the newspaper paragraph look. You can also use your own subroutine as a callback-function to align your text.</dd> 
<dt>Multiline support in rows</dt> 
<dd>With the \n(ewline) character you can have rows use more than just one line on the output. (This looks nice with the drawRowLine option enabled)</dd> 
<dt>Wordwrap support</dt> 
<dd>You can set a column to not be wider than a set amount of characters. If a line exceedes for example 30 characters, the line will be broken up in several lines.</dd> 
<dt>HTML support</dt> 
<dd>If you put in &lt;HTML&gt; tags inside the rows, the output would usually be broken when viewed in a browser, since the browser &quot;execute&quot; the tags instead of displaying it. But if you enable allowHTML. You are able to write html tags inside the rows without the output being broken if you display it in a browser. But you should not mix this with wordwrap, since this could make undesirable results.</dd> 
<dt>ANSI support</dt> 
<dd>Allows you to decorate your tables with colors or bold/underline when you display your tables to a terminal window.</dd> 
<dt>Page-flipping support</dt> 
<dd>If you don't want the table to get wider than your terminal-width.</dd> 
<dt>Errorreporting</dt> 
<dd>If you write a script in perl, and don't want users to be notified of the errormessages from Text::ASCIITable. You can easily turn of error reporting by setting reportErrors to 0. You will still get an 1 instead of undef returned from the function.</dd>
</dl> <h2>REQUIRES</h2>
<p>Exporter, Carp</p> <h2>AUTHOR</h2>
<p>Haakon Nessjoen, &lt;lunatic@cpan.org&gt;</p> <h2>VERSION</h2>
<p>Current version is 0.22.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2002-2011 by Haakon Nessjoen. All rights reserved. This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Text::FormatTable, Text::Table, Text::SimpleTable</p>
