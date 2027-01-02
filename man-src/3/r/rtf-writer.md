---
title: "RTF::Writer(3)"
name: "rtf-writer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtf-writer/"
description: "RTF::Writer – for generating documents in Rich Text Format"
---

<p>RTF::Writer – for generating documents in Rich Text Format</p> <h2>SYNOPSIS</h2>
<pre><code>  use RTF::Writer;
  my $rtf = RTF::Writer-&gt;new_to_file("greetings.rtf");
  $rtf-&gt;prolog( 'title' =&gt; "Greetings, hyoomon" );
  $rtf-&gt;number_pages;
  $rtf-&gt;paragraph(
    \'\fs40\b\i',  # 20pt, bold, italic
    "Hi there!"
  );
  $rtf-&gt;close;</code></pre><h2>DESCRIPTION</h2>
<p>This module is for generating documents in Rich Text Format.</p>
<p>This module is a class; an object belonging to this class acts like an output filehandle, and calling methods on it causes RTF text to be written.</p>
<p>Incidentally, this module also exports a few useful functions, upon request.</p>
<p>The following documentation assumes some familiarity with the RTF Specification. Users not already intimately familiar with RTF should look at RTF::Cookbook and/or my book <i>RTF Pocket Guide</i> from O'Reilly, &lt;http://www.oreilly.com/catalog/rtfpg/&gt;</p> <h2>METHODS</h2>
<dl> 
<dt>$h = RTF::Writer-&gt;new_to_file($filename);</dt> 
<dd>This creates a new RTF output stream object, such that sending text to this object will write to the filespec given. This is basically a wrapper around new_to_handle. If opening a write-handle to $filename fails (or if $filename is undef or zero-length), then a fatal error results.</dd> 
<dt>$h = RTF::Writer-&gt;new_to_handle(*FILEHANDLE);</dt> 
<dd>This creates a new RTF output stream object, such that sending text to this object will write to the filehandle given. The filehandle can be a glob (*FH) or a filehandle object (*FH{IO} or the value from &quot;IO::File-&gt;new(...)&quot;).</dd> 
<dt>$h = RTF::Writer-&gt;new_to_string(\$string);</dt> 
<dd>This creates a new RTF output stream object, such that sending text to this object will append to the string that you've passed a reference to.</dd> 
<dt>$h-&gt;print(...);</dt> 
<dd>This is the basic method for writing text to an RTF stream. This takes a list of items. Each item is either:</dd>
</dl> <dl> 
<dt>a plain string, like &quot;foo\n&quot;</dt> 
<dd>In this case, the value is imputed to be a plaintext string, and an rtf-escaped version of it is written. For example &quot;Stuff\n\t\tUmmm\n&quot; causes 'Stuff\line \tab \tab Umm\line ' to be written. See rtfesc(x) for further details of escaping.</dd> 
<dt>a scalar-reference, like \'\ul'</dt> 
<dd>In this case, the value is imputed to be a reference to <i>already escaped</i> text. This is the basic way to emit RTF codes. Text passed this way will be written without any additional escaping. <p>Unless $RTF::Writer::AUTO_NL (normally on) has been turned off, the item written will be followed with a (presumably harmless) newline character to delimit any code in there from any following text, <i>if</i> the last character of this string is a digit or a lowercase letter. This is so that &quot;(\'\i', &quot;foo!&quot;)&quot; emits &quot;\i[newline]foo!'&quot; (which does what you expected), instead of '\ifoo!', which looks like an RTF command &quot;ifoo&quot; followed by a plaintext &quot;!&quot;.</p> </dd> 
<dt>an array-reference, like [ \'\ul', 'foo' ]</dt> 
<dd>This emits an open-brace &quot;{&quot;, as RTF uses for opening &quot;groups&quot; (generally for delimiting the effects of character-formatting commands like '\ul', or a few formatting commands like '\footnote'); then it emits the items in the referred-to array; and then emits a closing &quot;}&quot;. I intend this to be useful is making sure that you don't emit more open-braces than close-braces, since that usually makes RTF readers immediately reject such a file. <p>You can nest these array-references, like:</p>  <pre>     $h-&gt;print(
       \'\col2',
       [ \'\pard',
         &quot;It is now &quot;,
         [ \'\f1',
           scalar(localtime), &quot; local, or &quot;,
           scalar(gmtime), &quot; GMT.&quot;,
         ],
         &quot; -- if you're &quot;,
         [ \'\i',
           &quot;keeping track.&quot;,
         ],
       ],
       \'\par\page',
     );
    </pre> </dd>
</dl> <p>The return value of the <b>print()</b> method is currently always the value 1, although this may change.</p> <dl> 
<dt>$h-&gt;prolog(...);</dt> 
<dd>This writes an RTF prolog to $h. You are free to make your own prolog using just $h-&gt;print(\'...your own code...'), but I find in easier to automate this task, particularly with some sane defaults. <p>Since emitting a prolog opens a &quot;{&quot;-group, calling $h-&gt;prolog(...) sets a flag in $h so that when you call $h-&gt;<b>close()</b>, a closing &quot;}&quot; will automatically be written before the stream object is actually closed.</p> <p>The options to the <b>prolog()</b> method are passed as a list of keys and values, for controlling the contents of the prolog written. The options are listed below, roughly with the most important options first.</p> <p>(Be careful with the spelling of these options. Some are rather odd, because they are (mostly) based on the name of the relevent RTF command, and a systematic naming scheme for commands is one thing you won't find in RTF!)</p> </dd>
</dl> <dl> 
<dt>'fonts' =&gt; [ &quot;Courier New&quot;, &quot;Georgia&quot;, &quot;Whatever&quot;...],</dt> 
<dd>This value is for the font table section of the prolog. If the value is an arrayref, then it should be a reference to an array whose items should be either plain text strings, like &quot;Times Roman&quot;, which are the (unescaped) names of fonts; or the items in the array can be scalar-refs, for expressing RTF control words along with the (escaped) font name, as in &quot;\'\froman Times New Roman'&quot;. If the value of the &quot;fonts&quot; parameters is a scalar ref, then it is taken to be a reference to code of your own that expresses the whole font table. If you don't specify a value for the &quot;font&quot; option, then you get a font table with one entry, &quot;Times New Roman&quot;. <p>You should be sure to declare all fonts that you switch to in your document (as with \'\f3', to change the current font to what's declared in entry 3 (counting from 0) in the font table).</p> </dd> 
<dt>'deff' =&gt; INTEGER,</dt> 
<dd>This is for expressing, in the prolog, the font-table number of the default font for this document. The default is 0, which is an often useful value.</dd> 
<dt>'colors' =&gt; [ undef, [0,142,252], [200,32,0], ...],</dt> 
<dd>This value is for expressing the document's (generally optional) color table. If you stipulate an arrayref value, then each item of the array should be either an RGB triplet expressed as an arrayref like [200,32,0], or undef, for a null color-entry. If you stipulate a scalar-ref value for 'colors', then it is taken to be a reference to code of your own that expresses the whole font table. <p>If you don't stipulate any value for 'colors', then you get a table consisting of three colors: null/default (undef), 100% red ([2550,0,0]), and 100% blue ([0,0,255]).</p> <p>You can freely ignore concerns of color tables if you don't use color-changing codes in your document (like \'\cf2', to switch the text foreground color to what's declared at entry 2 (starting from 0) in the color table).</p> </dd> 
<dt>'stylesheet' =&gt; STRING,</dt> 
 
<dt>'filetbl' =&gt; STRING,</dt> 
 
<dt>'listtables' =&gt; STRING,</dt> 
 
<dt>'revtbl' =&gt; STRING,</dt> 
<dd>These are for expressing, in the prolog, code constituting the document's style sheet, table-of-files, table-of-lists, and table-of-revisions, respectively. The default value of each of these is empty-string. None of these are needed by a typical RTF document.</dd> 
<dt>'more_default' =&gt; STRING,</dt> 
<dd>This is for inserting any additional code just after the '\deffN' in the start of the prolog, before the font table. A common useful value here is \'\deflang1033', to express the default language (1033 = RTFese for US English) for the document, although my reading of the RTF spec leads me to believe that this doesn't need to be in the prolog here (where many writers put it, as apparently accepted by many RTF readers), but should (instead?) go just after the prolog, with other &quot;document formatting&quot; commands described in the &quot;Document Formatting Properties&quot; section of the RTF Specification.</dd> 
<dt>'doccomm' =&gt; STRING,</dt> 
<dd>This value is for the &quot;document comment&quot; metainformation item in the prolog, which appears as the &quot;Comment&quot; field in the &quot;File Properties&quot; panel in MSWord, or as the &quot;Abstract&quot; field in the &quot;File Properties&quot; window in WordPerfect. <p>If no value is specified, then RTF::Writer puts a string noting the value of $0 (typically the filespec to the current Perl program), and the version of RTF::Writer used.</p> </dd> 
<dt>'title' =&gt; STRING,</dt> 
 
<dt>'subject' =&gt; STRING,</dt> 
 
<dt>'author' =&gt; STRING,</dt> 
 
<dt>'manager' =&gt; STRING,</dt> 
 
<dt>'company' =&gt; STRING,</dt> 
 
<dt>'operator' =&gt; STRING,</dt> 
 
<dt>'category' =&gt; STRING,</dt> 
 
<dt>'keywords' =&gt; STRING,</dt> 
 
<dt>'hlinkbase' =&gt; STRING,</dt> 
 
<dt>'comment' =&gt; STRING,</dt> 
<dd>These are for stipulating the string values of these various optional document metainformation items. 'operator' is for the name of the person who last made changes to the document; 'hlinkbase' is which is the URL or path that is used for for resolving any all relative hyperlinks in the document; 'comment' is reportedly just ignored (cf. the 'doccomm' attribute, which is <i>not</i> ignored); and you can guess the rest. <p>The meanings of all of these are explained in greater detail in the RTF spec.</p> </dd> 
<dt>'revtim' =&gt; EPOCH_NUMBER,</dt> 
<dd>This value is for the document metainformation section of the prolog. It signifies the last-modified time of the document. EPOCH_NUMBER is the number of seconds since the epoch, such as one gets from &quot;(stat($thing)[9])&quot; or &quot;time()&quot;; or you may pass a reference a timelist, like [localtime($whatever)]. <p>If no defined value for revtime is stipulated in the call to prolog(...) then the current value of <b>time()</b> is used. Explicitly pass a value of undef to suppress emitting any 'creatim' value.</p> </dd> 
<dt>'creatim' =&gt; EPOCH_NUMBER,</dt> 
<dd>This value is for the document metainformation section of the prolog. It signifies the last-modified time of the document. If no defined value for 'creatim' is stipulated in the call to prolog(...) then the current value of <b>time()</b> is used. Explicitly pass a value of undef to suppress emitting any 'creatim' value.</dd> 
<dt>'printim' =&gt; EPOCH_NUMBER,</dt> 
<dd>This value is for the document metainformation section of the prolog. It signifies the time when this document was last printed. If you don't stipulate a defined value here, no 'printim' metainformation is written.</dd> 
<dt>'buptim' =&gt; EPOCH_NUMBER,</dt> 
<dd>This value is for the document metainformation section of the prolog. It signifies the &quot;backup time&quot; of this document. If you don't stipulate a defined value here, no 'buptim' metainformation is written.</dd> 
<dt>'version' =&gt; INTEGER,</dt> 
 
<dt>'vern' =&gt; INTEGER,</dt> 
 
<dt>'edmins' =&gt; INTEGER,</dt> 
 
<dt>'nofpages' =&gt; INTEGER,</dt> 
 
<dt>'nofwords' =&gt; INTEGER,</dt> 
 
<dt>'nofchars' =&gt; INTEGER,</dt> 
 
<dt>'nofcharsws' =&gt; INTEGER,</dt> 
 
<dt>'id' =&gt; INTEGER,</dt> 
<dd>These are for stipulating the integer values of these various optional (and not terribly useful, for most purposes!) document metainformation items. The meanings of all of these are explained in the RTF spec.</dd> 
<dt>'charset' =&gt; STRING,</dt> 
<dd>This is for expressing, in the prolog, RTF codename for the character set being used in this document. The default is &quot;ansi&quot;, and don't stipulate anything else (like &quot;mac&quot;, &quot;pc&quot;, or &quot;pca&quot;) unless you know what you're doing.</dd> 
<dt>'rtf_version' =&gt; INTEGER,</dt> 
<dd>This is for expressing, in the prolog, what major version of RTF is being used in this document. The default is 1, and don't use anything else unless you really know what you're doing.</dd>
</dl> 
<dl> 
<dt>$h-&gt;printf('format', ...items...);</dt> 
<dd>This is just short for $h-&gt;print(sprintf('format', ...items...)</dd> 
<dt>$h-&gt;printf(\'format', ...items...);</dt> 
<dd>In this case, 'format' is assumed to contain already-escaped RTF code. The items in ...items... are escaped as necessary, and then interpolated. I.e., this is rather like: $h-&gt;print(\sprintf 'format', map rtfesc($_), ...items...)) except that numeric items don't get escaped (and don't need to be). Example:  <pre>    $h-&gt;printf(
      \'{\i &quot;%s&quot;} was found in %2.2f percent of matches\par',
      $word, 100 * $count / $total
    );
    </pre> </dd> 
<dt>$h-&gt;<b>number_pages()</b>;</dt> 
 
<dt>$h-&gt;number_pages(...);</dt> 
<dd>This is just a handy wrapper for some code that turns on page numbering. If you call this method, you should call it right after you emit a prolog. <p>The page numbering consists of just putting the page number at the top-right of each page. If you provide items in the list (...), then that is pre-pended to the page number. Example:</p>  <pre>    $h-&gt;number_pages(&quot;Lexicon, p.&quot;);
    </pre> <p>Or:</p>  <pre>    $h-&gt;number_pages(\'\b\fs30\f2', &quot;page &quot;);
    </pre> </dd> 
<dt>$trdecl = RTF::Writer::TableRowDecl-&gt;new( ...options... )</dt> 
<dd>This constructs an object representing a declaration for a table row. You can have to use it in calls to $h-&gt;row($tabldecl,...), and can reuse it on subsequent calls. This object is for declaring the dimensions of table rows. <p>The work that a declaration has to do, is best explained in this diagram of a bordered three-cell table (first cell containing &quot;Foo ya!&quot;), placed near a left margin (shown as the line of colons). The things in brackets are not on the page, but just for our reference:</p>  <pre>  :    [..w1...]
  :            [......w2.......]
  :                            [...w3....]
  [.A..]     [.B.]           [.B.]
  :
  :    +-------+---------------+---------+
  :    |  Foo  |  Bar baz      |  Yee!   |
  :    |  ya!  |  quuxi quuxo  |         |
  :    |       |  quaqua.      |         |
  :    +-------+---------------+---------+
  :
  [.A..]     [.B.]           [.B.]
  [..r1........]
  [.....r2.....................]
  [........r3............................]
    </pre> <p>Here the horizontal dimensions of the three-celled table are expressed in terms of: A, the distance from the current left margin; B, the minimum distance between the content of the cells (or you can think of this as twice the internal left or right borders in each cell); and then EITHER [w1, w2, w3], expressing the width of each cell, OR [r1, r2, r3], expressing each cell's right end's distance from the current left margin. All distances are, of course, in twips.</p> <p>Options to RTF::Writer::TableRowDecl-&gt;new( ...options... ) are:</p> </dd>
</dl> <dl> 
<dt>left_start =&gt; TWIPS,</dt> 
<dd>This declares the distance between the left margin, and the left end of the table. Default is 0.</dd> 
<dt>inbetween =&gt; TWIPS,</dt> 
<dd>This declares the distance labelled &quot;B&quot;, above. Default is 120, which is 6 points, 1/12th-inch, about 2mm.</dd> 
<dt>widths =&gt; [TWIPS, TWIPS, TWIPS, ... ],</dt> 
<dd>This expresses the widths of each of the cells in this row, starting from the leftmost.</dd> 
<dt>reaches =&gt; [TWIPS, TWIPS, TWIPS, ... ],</dt> 
<dd>This expresses the rightmost extreme of each of the cells in this row.</dd> 
<dt>align =&gt; <i>alignmentspecs</i>,</dt> 
<dd>This is explained in detail in the section &quot;Cell Alignment Syntax&quot;, below.</dd> 
<dt>borders =&gt; <i>borderspecs</i>,</dt> 
<dd>This is explained in detail in the section &quot;Cell Border Syntax&quot;, below.</dd>
</dl> 
<dl> 
<dt>$h-&gt;paragraph(...);</dt> 
<dd>This makes the items in the list (...) into a paragraph. Basically just a wrapper for $h-&gt;print([ \'{\par', ..., \'\pard}', ])</dd> 
<dt>$h-&gt;row($trdecl, ...items...);</dt> 
<dd>This emits a table row, with dimensions as stipulated by the $trdecl object, and with row content from the items given. <p>You must provide a value for $trdecl, or a fatal error results.</p> <p>If you provide <i>fewer</i> items than $trdecl declares cells, then you get empty cells to fill out the row. If you provide <i>more</i> items than $trdecl declares cells, then the width of the last declared row is used in figuring the width of the additional cells for this row.</p> <p>Example:</p>  <pre>    my $decl = RTF::Writer::TableRowDecl-&gt;new('widths' =&gt; [1500,1900]);
    $h-&gt;row($decl, &quot;Stuff&quot;, &quot;Hmmm&quot;);
    $h-&gt;row($decl, [\'\ul', 'Foo'], 'Bar', \'\bullet');
    $h-&gt;row($decl, &quot;Hooboy.&quot;);
    </pre> <p>This creates a table resembing:</p>  <pre>    +-------------+-------------------+
    | Stuff       | Hmm               |
    +-------------+-------------------+-------------------+
    | _Foo_       | Bar               | *                 |
    +-------------+-------------------+-------------------+
    | &quot;Hooboy.&quot;   |                   |
    +-------------+-------------------+
    </pre> <p>Note that you <i>MUST NOT</i> use '\par' commands in any items you emit in row cells!</p> <p>The $h-&gt;row(...) method is a wrapper for producing elementary tables in RTF, with the minimum of parameters; the myriad other options that tables can have (for example, changing borders) are not supported. If you really need to generate tables fancier than what $h-&gt;row(...) can produce, start off reading the RTF spec, reading the source for <b>row()</b> (and the RTF::Writer::TableRowDecl class), and progress from there. Note that MSWord has been known to crash when given malformed RTF table code.</p> </dd> 
<dt>$h-&gt;table($trdecl, [...row1 items...], [...row2 items...], ... );</dt> 
 
<dt>$h-&gt;table([...row1 items...], [...row2 items...], ... );</dt> 
<dd>This is a wrapper around $h-&gt;row. It takes a list of arrayrefs, which are fed to calls to h-&gt;row($tr_decl, @$each_arrayref). You should provide a $trdecl, but if you don't, then one is <i>crudely</i> guessed at, based on the maximum number of columns in all rows.</dd> 
<dt>$h-&gt;image( <i>image_parameters</i> )</dt> 
<dd>This returns a scalar-reference to RTF-code representing the given image with given parameters. For example:  <pre>  $h-&gt;paragraph(
    &quot;See here: &quot;,
    $h-&gt;image( 'filename' =&gt; &quot;foo.png&quot;, ),
  );
    </pre> <p>The legal options are explained below:</p> </dd>
</dl> <dl> 
<dt>filename =&gt; FILENAME,</dt> 
<dd>This should be the path to a readable filename. You have to specify this. If you don't specify this, or if the value isn't a readable file, then a fatal error results. Currently, only JPEGs and PNGs are allowed; specifying any other kind of file causes a fatal error. <p>(The &quot;filename&quot; option above is required, but the following options are all generally optional -- altho some RTF processors may be finicky if you set some of the following but not others, for no apparent reason. When in doubt, test.)</p> </dd> 
<dt>wgoal =&gt; TWIPS,</dt> 
<dd>The desired width of the image</dd> 
<dt>hgoal =&gt; TWIPS,</dt> 
<dd>The desired height of the image</dd> 
<dt>scalex =&gt; PERCENT,</dt> 
 
<dt>scaley =&gt; PERCENT,</dt> 
<dd>Respectively, the horizontal (X) or vertical (Y) scaling value. The argument is an integer representing a percentage. (The default is 100 percent)</dd> 
<dt>cropt =&gt; TWIPS,</dt> 
 
<dt>cropb =&gt; TWIPS,</dt> 
 
<dt>cropl =&gt; TWIPS,</dt> 
 
<dt>cropr =&gt; TWIPS,</dt> 
<dd>These specify the top, bottom, left, and right cropping values. A positive value crops <i>toward</i> the center of the image. A negative value crops <i>away</i> from the center, adding a padding space around the image. <p>(The default is to do neither, as you'd get from a cropping value of 0.)</p> </dd> 
<dt>picspecs =&gt; \SCALARVALUE,</dt> 
<dd>This overrides generation of the normal image values based the image and the above parameters, and instead uses whatever value you pass a reference to. You normally shouldn't need to use this.</dd>
</dl> 
<dl> 
<dt>$h-&gt;image_paragraph( <i>image_parameters</i> );</dt> 
<dd>This take the same options as &quot;$h-&gt;image(...)&quot;, but has three differences: First, it is a shortcut for this:  <pre>   $h-&gt;paragraph( \'\qc',
     $h-&gt;image( ...params...),
   );
    </pre> <p>Secondly, whereas &quot;$h-&gt;image(...)&quot; returns the image data (as an RTF scalarref), &quot;$h-&gt;image_paragraph(...)&quot; doesn't return much of anything.</p> <p>Thirdly, &quot;$h-&gt;image_paragraph(...)&quot; is often much more memory-efficient, since it can write the image data to a file as it's RTF-ified, instead of building it all up in memory.</p> </dd> 
<dt>$h-&gt;<b>close()</b>;</dt> 
<dd>This completes writing to the stream denoted by the object in $h; this generally (assuming you'd called $h-&gt;prolog) involves just writing a final close-brace to $h, and then closing whatever filehandle or file $h writes to (unless we're writing to a string, in which case we just discard $h's reference to it). After you call &quot;$h-&gt;close&quot;, you should not call any other methods with $h! <p>Note that you don't <i>have</i> to explicitly call &quot;$h-&gt;close&quot; -- when an unclosed RTF::Writer object goes out of scope (or, more precisely speaking, when if its refcount hits zero), then something equivalent to calling &quot;$h-&gt;close&quot; is done automatically for you.</p> </dd>
</dl> <h2>AUTOMETHODS</h2>
<p>In addition to any of the above methods, you can use any RTF command (and optional integer arguments) as a valid method name, by just capitalizing its first letter, as shown below:</p>
<dl> 
<dt>$h-&gt;<b>Foo()</b>;</dt> 
<dd>The same as $h-&gt;print( \'\foo' ); <p>For example, $h-&gt;<b>Page()</b> is the same as $h-&gt;print(\'\page')</p> </dd> 
<dt>$h-&gt;Foo(...);</dt> 
<dd>(Where &quot;...&quot; is a non-empty list.) <p>The same as $h-&gt;print( [ \'\foo', ... ] );</p> <p>For example: &quot;$h-&gt;I('stuff')&quot; is the same as $h-&gt;print([\'\i', 'stuff'])</p> </dd> 
<dt>$h-&gt;<b>Foo123()</b>;</dt> 
<dd>The same as $h-&gt;print( \'\foo123' ). I.e., command word &quot;\foo&quot; with an integer argument of 123. <p>For example: $h-&gt;<b>Cols2()</b> is the same as $h-&gt;print(\'\cols2')</p> </dd> 
<dt>$h-&gt;Foo123(...);</dt> 
<dd>(Where &quot;...&quot; is a non-empty list.) <p>The same as $h-&gt;print( [ \'\foo123', ... ] );</p> <p>For example: $h-&gt;F2('stuff') is the same as $h-&gt;print([\'\f2', 'stuff']).</p> </dd> 
<dt>$h-&gt;<b>Foo_123()</b>;</dt> 
<dd>The same as $h-&gt;print( \'\foo-123' );, i.e., command word &quot;\foo&quot; with an integer argument of negative 123. (You can't have a &quot;-&quot; in a method name, so I use an underscore instead.) <p>For example: $h-&gt;<b>Li_1440()</b> is the same as $h-&gt;print([\'\li-1440', 'stuff'])</p> </dd> 
<dt>$h-&gt;Foo_123(...);</dt> 
<dd>(Where &quot;...&quot; is a non-empty list.) <p>The same as $h-&gt;print( [ \'\foo-123', ... ] );</p> </dd>
</dl> <h2>FUNCTIONS</h2>
<p>None of these functions are exported by default, but they can be exported on request, as in:</p>

<pre>  use RTF::Writer qw(inches cm rtfesc);
</pre>
<dl> 
<dt>inch($x), inches($x), in($x)</dt> 
<dd>These synonymous functions all construe the numeric value in $x as inches, and return the equivalent number of twips. For example, &quot;inches(1.5)&quot; returns 2160, because an inch and a half is exactly 2160 twips. The return value of these functions is always an integer, as fractions of twips are not used in RTF.</dd> 
<dt>point($x), points($x), pt($x)</dt> 
<dd>These synonymous functions all construe the numeric value in $x as points, and return the equivalent number of twips. For example, &quot;points(54)&quot; returns 1080, because fifty-four points is exactly 1080 twips. The return value of these functions is always an integer, as fractions of twips are not used in RTF.</dd> 
<dt>cm(x)</dt> 
<dd>This function construes the numeric value in $x as centimeters, and returns the equivalent number of twips. For example, &quot;cm(1.5)&quot; returns 850, because 1.5cm is approximately 850 twips (i.e., it's 850, when rounded to the nearest whole number). Since twips and points are both are defined in terms of inches (1440 twips = 72 points = 1 inch), conversion between cm and these other units is approximate. <p>The return value of &quot;cm($x)&quot; is always an integer, as fractions of twips are not used in RTF.</p> </dd> 
<dt>rtfesc($text); # void context</dt> 
 
<dt>rtfesc($x, $y); # void context</dt> 
 
<dt>rtfesc(@z); # void context</dt> 
 
<dt>$escaped = rtfesc($x);</dt> 
 
<dt>@escaped = rtfesc($x, $y, ...);</dt> 
<dd>This escapes some plaintext so it's good RTF. E.g., it turns &quot;Foo\nBar\\&quot; into &quot;Foo\n\\line Bar\\'5c&quot; (since a plaintext backslash needs to be escaped in RTF, and a &quot;\n&quot;'s RTF equivalent is the '\line' command). <p>In void context (i.e., where you aren't capturing the return value), this in-place alters the values you pass it.</p> <p>In scalar or list context, doesn't alter the original(s), but returns an escaped copy of what you pass in.</p> </dd>
</dl> <h3>Cell Alignment Syntax</h3>
<p>To control alignment of cells, specify &quot;align =&gt; &quot;<i>direction</i> <i>direction direction...</i>&quot;&quot;, where each direction is one of these alphametic strings for the given directions (based on the abbreviated English names for map directions and canvas directions):</p>

<pre>    NW  N  NE        TL  T  TR
      \ | /            \ | /
    W - C - E        L - C - R
      / | \            / | \
    SW  S  SE        BL  B  BR
</pre>
<p>For example, &quot;align =&gt; &quot;nw c&quot;&quot; means that the first cell will be aligned to the <b></b><b><i>n</i></b><b></b>orth<b></b><b><i>w</i></b><b></b>est (a.k.a. the <b></b><b><i>t</i></b><b></b>op-<b></b><b><i>l</i></b><b></b>eft), and that the second cell (and any cells thereafter) will be aligned to the <b></b><b><i>c</i></b><b></b>enter.</p>
<p>An acceptable alternate syntax is to &quot;align =&gt; ['nw', 'c']&quot; -- i.e., to pass a reference to an array of <i>'direction'</i> items, instead of just passing a single scalar of whitespace-padded directions.</p>
<p>(Note that alignment syntax and cell border syntax, may look a bit alike, but are really very different; try not to mix them up.)</p> <h3>Cell Border Syntax</h3>
<p>To specify what borders occur on cells, use one of the following syntaxes:</p>
<dl> 
<dt>&quot;borders =&gt; 1,&quot; or &quot;borders =&gt; 'all',&quot; to turn on a simple border for all sides of all cells. <b>This is the default --</b> so if you don't specify a &quot;borders =&gt; <i>something</i>&quot; option, it will be as if you specified &quot;borders =&gt; 1&quot;.</dt> 
 
<dt>&quot;borders =&gt; 0,&quot; or &quot;borders =&gt; 'none',&quot; to turn off all borders for all cells. <b>In previous versions of RTF::Writer, this </b><b><i>was</i></b><b> the default.</b></dt> 

</dl>
<p>or use this complex syntax for finer control:</p>
<dl> 
<dt>&quot;borders =&gt; [ <i>cellborders, cellborders, ...</i> ],&quot;</dt> 

</dl>
<p>...where each &quot;cellborders&quot; is a string in the form &quot;<i>border border border</i>&quot;, where, in turn, each <i>border</i> is a substring in the form <i>&quot;direction-thickness-type&quot;,</i> <i>&quot;direction-type&quot;</i> <i>&quot;direction-thickness&quot;,</i> or <i>&quot;direction&quot;.</i> Alternately, &quot;cellborders&quot; can be one of these shorter values:</p>
<dl> 
<dt>the value &quot;none&quot; -- meaning no borders in any direction</dt> 
 
<dt>an integer between 2 and 75 -- meaning a simple border that's that many twips thick, on all sides. (So specifying &quot;22&quot; is synonymous with &quot;all-22-s&quot; in the longer syntax.)</dt> 
 
<dt>empty-string or undef -- meaning a simple border of the default thickness on all sides. (So specifying &quot;&quot; is synonymous with &quot;all&quot;, which is in turn synonymous with &quot;nsew-15-s&quot;.)</dt> 

</dl>
<p><i>direction</i> is either &quot;all&quot;, or a combination of some of the uppercase or lowercase letters N, S, E, W, T, B, R, L. (Of course, the first four are synonymous with the other four, respectively.)</p>
<p><i>thickness</i> (by default, 15) is an integer between 1 and 75, specifying the thickness of the border, in twips.</p>
<p>And <i>type</i> (by default, &quot;s&quot;) is one of these, as specified in the RTF spec:</p>

<pre>           s : Single-thickness border
          th : Double-thickness border
          sh : Shadowed border
          db : Double border
         dot : Dotted border
        hair : Hairline border
        dash : Dashed border
       inset : Inset border
      dashsm : Dashed border (small)
       dashd : Dot-dashed border
      dashdd : Dot-dot-dashed border
      outset : Outset border
      triple : Triple border
      tnthsg : Thick-thin border (small)
      thtnsg : Thin-thick border (small)
    tnthtnsg : Thin-thick thin border (small)
      tnthmg : Thick-thin border (medium)
      thtnmg : Thin-thick border (medium)
    tnthtnmg : Thin-thick thin border (medium)
      tnthlg : Thick-thin border (large)
      thtnlg : Thin-thick border (large)
    tnthtnlg : Thin-thick-thin border (large)
        wavy : Wavy border
      wavydb : Double wavy border
  dashdotstr : Striped border
      emboss : Embossed border
     engrave : Engraved border
       frame : Border resembles a &quot;frame&quot;
</pre>
<p>Not all of the above are supported by all RTF readers. If you're concerned about portability, consider sticking to the core set of just the first six listed above.</p>
<p>Also, the syntax &quot;borders =&gt; cellspec&quot; is accepted as a synonym for &quot;borders =&gt; [cellspec]&quot;, for when you're specifying just a single cellspec, for use the the first and all subsequent cells.</p>
<p>Cell border syntax is best shown by example:</p>

<pre>  borders=&gt; [ &quot;ns-30-db w-25&quot;, &quot;all-10-wavy&quot;, &quot;none&quot;, 13 ],
</pre>
<p>That means to that the first cell should have a 30-twip-thick double border on the top and bottom (north and south) and a 25-twip-thick single border on the west (and no border on the east side); the second cell should have a 10-twip-thick wavy border on all sides; the third cell should have no borders on any sides; and the fourth (and any additional) cells should have a 13-twip-thick single border on all sides.</p>
<p>Incidentally, when a particular <i>cellspec</i> contains apparently contradictory declarations, the last one is the one that has an effect. For example, consider &quot;all-20-db w-10-s&quot; -- the first part turns on 20-twip double borders on all sides, and the second part turns on a 10-twip single border on the west side. Since the second part is last, that's the one that has an effect -- so just the north, south, and east sides actually get a 20-twip double border, and the west side gets the 10-twip single border.</p>
<p>(This means that if you say &quot;w-10-s all-20-db&quot;, the first part will have no effect, because the second part will override the west-side declaration.)</p> <h3>Cell Border Syntax, Formally</h3>
<p>If you'd prefer a more formal grammar for this all, this should help:</p>

<pre>    borderdec := 
       'borders' =&gt;  '0'    # no borders at all
                   | '1'    # same as [&quot;all-15-s&quot;]
                   | [ cellspec, cellspec, ... ]
                   | cellspec   # default for one-cell form of the above
    cellspec :=  &quot;&quot; | undef    # same as &quot;all-15-s&quot;
                 | int         # same as &quot;all-INT-s&quot; (note: 2 &lt;= int &lt;= 75)
                 | &quot;none&quot;      # no borders on this cell
                 | (border ( ', ' . border )* )
                      # a list of border expressions separated by
                      # a comma (and/or whitespace, in fact)
    border    := direction-thickness-type # For example, &quot;nse-15-s&quot;
                 | direction-type         #  same as &quot;DIR-15-TYPE&quot;
                 | direction-thickness    #  same as &quot;DIR-THICK-s&quot;
                 | direction              #  same as &quot;DIR-15-s&quot;
    direction := &quot;all&quot; | qr/^[nsewtblrNSEWTBLR]+$/
       # Note that &quot;nw&quot; doesn't mean the direction northwest, but
       # simultaneously the north and west sides.
    
    thickness := integer in the range 1 - 75
    
    type  :=  &quot;s&quot; | &quot;th&quot; | &quot;sh&quot; | &quot;db&quot; | &quot;dot&quot; | &quot;hair&quot; | (etc)
</pre> <h2>SEE ALSO</h2>
<p>RTF::Cookbook</p>
<p>The book <i>RTF Pocket Guide</i> from O'Reilly. &lt;http://www.oreilly.com/catalog/rtfpg/&gt;</p> <h2>COPYRIGHT AND DISCLAIMER</h2>
<p>Copyright 2001,2,3 Sean M. Burke.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
<p>The author of this document is not affiliated with the Microsoft corporation.</p>
<p>Product and company names mentioned in this document may be the trademarks or service marks of their respective owners. Trademarks and service marks are not identified, although this must not be construed as the author's expression of validity or invalidity of each trademark or service mark.</p> <h2>AUTHOR</h2>
<p>Sean M. Burke, &lt;sburke@cpan.org&gt;</p>
