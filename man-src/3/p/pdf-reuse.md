---
title: "PDF::Reuse(3)"
name: "pdf-reuse"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-reuse/"
description: "PDF::Reuse – Reuse and mass produce PDF documents"
---

<p>PDF::Reuse – Reuse and mass produce PDF documents</p> <h2>SYNOPSIS</h2>
<pre><code>   use PDF::Reuse;
   prFile('myFile.pdf');
   prText(100, 500, 'Hello World !');
   prEnd();</code></pre><h2>DESCRIPTION</h2>
<p>This module could be used when you want to mass produce similar (but not identical) PDF documents and reuse templates, JavaScripts and some other components. It is functional to be fast, and to give your programs capacity to produce many pages per second and very big PDF documents if necessary.</p>
<p>The module produces PDF-1.4 files. Some features of PDF-1.5, like &quot;object streams&quot; and &quot;cross reference streams&quot;, are supported, but only at an experimental level. More testing is needed. (If you get problems with a new document from Acrobat 6 or higher, try to save it or recreate it as a PDF-1.4 document first, before using it together with this module.)</p>
<dl> 
<dt>Templates</dt> 
<dd>Use your favorite program, probably a commercial visual tool, to produce single PDF-files to be used as templates, and then use this module to <b>mass produce</b> files from them. <p>(If you want small PDF-files or want special graphics, you can use this module also, but visual tools are often most practical.)</p> </dd> 
<dt>Lists</dt> 
<dd>The module uses &quot;XObjects&quot; extensively. This is a format that makes it possible create big lists, which are compact at the same time.</dd> 
<dt>PDF-operators</dt> 
<dd>The module gives you a good possibility to program at a &quot;low level&quot; with the basic graphic operators of PDF, if that is what you want to do. You can build your own libraries of low level routines, with PDF-directives &quot;controlled&quot; by Perl.</dd> 
<dt>Archive-format</dt> 
<dd>If you want, you get your new documents logged in a format suitable for archiving or transfer. <p>PDF::Reuse::Tutorial might show you best what you can do with this module.</p> </dd> 
<dt>JavaScript</dt> 
<dd>You can attach JavaScripts to your PDF-files. <p>You can have libraries of JavaScripts. No cutting or pasting, and those who include the scripts in documents only need to know how to initiate them. (Of course those who write the scripts have to know Acrobat JavaScript well.)</p> </dd>
</dl> <h3>Remarks about JavaScript</h3>
<p>Some of the functions handling JavaScript have to be rewritten for Acrobat 7.</p>
<p>There are many limitations with Acrobat JavaScript, and the rules often change. So what works for one version of Acrobat/Reader, might not work for another. Another complication is this: When documents are downloaded via the net by Acrobat, they are most often converted (!) and necessary JavaScripts are lost.</p> <h2>FUNCTIONS</h2>
<p>All functions which are successful return specified values or 1.</p>
<p>The module doesn't make any attempt to import anything from encrypted files.</p> <h2>Overview</h2>
<p>To write a program with PDF::Reuse, you need these components:</p> <h2>Mandatory Functions</h2> <h3>prFile - define output</h3>
<p>Alternative 1:</p>

<pre>   prFile ( $fileName );
</pre>
<p>Alternative 2 with parameters in an anonymous hash:</p>

<pre>   prFile ( { Name         =&gt; $fileName,
              HideToolbar  =&gt; 1,            # 1 or 0
              HideMenubar  =&gt; 1,            # 1 or 0
              HideWindowUI =&gt; 1,            # 1 or 0
              FitWindow    =&gt; 1,            # 1 or 0
              CenterWindow =&gt; 1   } );      # 1 or 0
</pre>
<p>Alternative 3:</p>

<pre>   prFile ( $r );  # For mod_perl 2 pass the request object
</pre>
<p>$fileName is optional, just like the rest of the parameters. File to create. If another file is current when this function is called, the first one is written and closed. Only one file is processed at a single moment. If $fileName is undefined, output is written to STDOUT.</p>
<p>HideToolbar, HideMenubar, HideWindowUI, FitWindow and CenterWindow control the way the document is initially displayed.</p>
<p>Look at any program in this documentation for examples. <b>prInitVars()</b> shows how this function could be used together with a web server.</p> <h3>prEnd - end/flush buffers</h3>
<pre>   prEnd ()
</pre>
<p>When the processing is going to end, the buffers of the <b>last</b> file has to be written to the disc. If this function is not called, the page structure, xref part and so on will be lost.</p>
<p>Look at any program in this documentation for an example.</p> <h2>Optional Functions</h2> <h3>prAdd - add &quot;low level&quot; instructions</h3>
<pre>    prAdd ( $string )
</pre>
<p>With this command you can add whatever you want to the current content stream. No syntactical checks are made, but if you use an internal name, the module tries to add the resource of the &quot;name object&quot; to the &quot;Resources&quot; of current page. &quot;Name objects&quot; always begin with a '/'.</p>
<p>(In this documentation I often use talk about an &quot;internal name&quot;. It denotes a &quot;name object&quot;. When PDF::Reuse creates these objects, it assigns Ft1, Ft2, Ft3 ... for fonts, Ig1, Ig2, Ig3 for images, Fo1 .. for forms, Cs1 .. for Color spaces, Pt1 .. for patterns, Sh1 .. for shading directories, Gs0 .. for graphic state parameter dictionaries. These names are kept until the program finishes, and my ambition is also to keep the resources available in internal tables.)</p>
<p>This is a simple and very powerful function. You should study the examples and the &quot;PDF-reference manual&quot;, if you want to use it.(When this text is written, a possible link to download it is: http://partners.adobe.com/asn/developer/acrosdk/docs.html)</p>
<p>This function is intended to give you detail control at a low level.</p>

<pre>   use PDF::Reuse;
   use strict;
   prFile('myFile.pdf');
   my $string = &quot;150 600 100 50 re\n&quot;;  # a rectangle
   $string   .= &quot;0 0 1 rg\n&quot;;           # blue (to fill)
   $string   .= &quot;b\n&quot;;                  # fill and stroke
   prAdd($string);
   prEnd();
</pre> <h3>prBookmark - define bookmarks</h3>
<pre>   prBookmark($reference)
</pre>
<p>Defines a &quot;bookmark&quot;. $reference refers to a hash or array of hashes which looks something like this:</p>

<pre>          {  text  =&gt; 'Document',
             act   =&gt; 'this.pageNum = 0; this.scroll(40, 500);',
             kids  =&gt; [ { text =&gt; 'Chapter 1',
                          act  =&gt; '1, 40, 600'
                        },
                        { text =&gt; 'Chapter 2',
                          act  =&gt; '10, 40, 600'
                        }
                      ]
          }
</pre>
<p>Each hash can have these components:</p>

<pre>        text    the text shown beside the bookmark
        act     the action to be triggered. Has to be a JavaScript action.
                (Three simple numbers are translated to page, x and y in the
                sentences: this.pageNum = page; this.scroll(x, y); )
        kids    will have a reference to another hash or array of hashes
        close   if this component is present, the bookmark will be closed
                when the document is opened
        color   3 numbers, RGB-colors e.g. '0.5 0.5 1' for light blue
        style   0, 1, 2, or 3. 0 = Normal, 1 = Italic, 2 = Bold, 3 = Bold Italic
</pre>
<p>Creating bookmarks for a document:</p>

<pre>    use PDF::Reuse;
    use strict;
    my @pageMarks;
    prFile('myDoc.pdf');
    for (my $i = 0; $i &lt; 100; $i++)
    {   prText(40, 600, 'Something is written');
        # ...
        my $page = $i + 1;
        my $bookMark = { text =&gt; &quot;Page $page&quot;,
                         act  =&gt; &quot;$i, 40, 700&quot; };
        push @pageMarks, $bookMark;
        prPage();
    }
    prBookmark( { text  =&gt; 'Document',
                  close =&gt; 1,
                  kids  =&gt; \@pageMarks } );
    prEnd();
</pre>
<p>Traditionally bookmarks have mainly been used for navigation within a document, but they can be used for many more things. You can e.g. use them to navigate within your data. You can let your users go to external links also, so they can &quot;drill down&quot; to other documents.</p>
<p><b>See &quot;Remarks about JavaScript&quot;</b></p> <h3>prCompress - compress/zip added streams</h3>
<pre>   prCompress (1)
</pre>
<p>'1' here is a directive to compress all <b>new</b> streams of the current file. Streams which are included with prForm, prDocForm, prDoc or prSinglePage are not changed. New JavaScripts are also created as streams and compressed, if they are at least 100 bytes long. The streams are compressed in memory, so probably there is a limit of how big they can be.</p>
<p><b>prCompress()</b>; is a directive not to compress. This is default.</p>
<p>See e.g. &quot;Starting to reuse&quot; in the tutorial for an example.</p> <h3>prDoc - include pages from a document</h3>
<pre>   prDoc ( $documentName, $firstPage, $lastPage )
</pre>
<p>or with the parameters in an anonymous hash:</p>

<pre>   prDoc ( { file  =&gt; $documentName,
             first =&gt; $firstPage,
             last  =&gt; $lastPage } );
</pre>
<p>Returns number of extracted pages.</p>
<p>If &quot;first&quot; is not given, 1 is assumed. If &quot;last&quot; is not given, you don't have any upper limit. N.B. The numbering of the pages differs from Acrobat JavaScript. In JavaScript the first page has index 0.</p>
<p>Adds pages from a document to the one you are creating. N.B. From version 0.32 of this module: If there are contents created with with prText, prImage,prAdd, prForm and so on, prDoc tries to put the contents on the first extracted page from the old document.</p>
<p>If it is the first interactive component ( <b>prDoc()</b> or <b>prDocForm()</b> ) the interactive functions are kept and also merged with JavaScripts you have added, if any. But, if you specify a first page different than 1 or a last page, no JavaScript are extracted from the document, because then there is a risk that an included JavaScript function might refer to something not included.</p>

<pre>   use PDF::Reuse;
   use strict;
   prFile('myFile.pdf');                  # file to make
   prJs('customerResponse.js');           # include a JavaScript file
   prInit('nameAddress(12, 150, 600);');  # init a JavaScript function
   prForm('best.pdf');                    # page 1 from best.pdf
   prPage();
   prDoc('long.pdf');                     # a document with 11 pages
   prForm('best.pdf');                    # page 1 from best.pdf
   prText(150, 700, 'Customer Data');     # a line of text
   prEnd();
</pre>
<p>To extract pages 2-3 and 5-7 from a document and create a new document:</p>

<pre>   use PDF::Reuse;
   use strict;
   prFile('new.pdf');
   prDoc( { file  =&gt; 'old.pdf',
            first =&gt; 2,
            last  =&gt; 3 });
   prDoc( { file  =&gt; 'old.pdf',
            first =&gt; 5,
            last  =&gt; 7 });
   prEnd();
</pre>
<p>To add a form, image and page number to each page of an 16 pages long document (The document Battery.pdf is cropped so each page is fairly small) You could also have used prSinglePage, look at a very similar example under that function.</p>

<pre>   use PDF::Reuse;
   use PDF::Reuse::Util;
   use strict;
   prFile('test.pdf');
     my $pageNumber = 0;
     for (my $page = 1; $page &lt; 17; $page++)
     {   $pageNumber++;
         prForm(  { file =&gt;'Words.pdf',
                    page =&gt; 5,
                    x    =&gt; 150,
                    y    =&gt; 150} );
         prImage( { file =&gt;'Media.pdf',
                    page =&gt; 6,
                    imageNo =&gt; 1,
                    x  =&gt; 450,
                    y  =&gt; 450 } );
         blackText();
         prText( 360, 250, $pageNumber);
         prDoc('Battery.pdf', $pageNumber, $pageNumber);
     }
   prEnd;
</pre> <h3>prDocDir - set directory for produced documents</h3>
<pre>   prDocDir ( $directoryName )
</pre>
<p>Sets directory for produced documents</p>

<pre>   use PDF::Reuse;
   use strict;
   prDocDir('C:/temp/doc');
   prFile('myFile.pdf');         # writes to C:\temp\doc\myFile.pdf
   prForm('myFile.pdf');         # page 1 from ..\myFile.pdf
   prText(200, 600, 'New text');
   prEnd();
</pre> <h3>prDocForm - use an interactive page as a form</h3>
<p>Alternative 1) You put your parameters in an anonymous hash (only <b>file</b> is really necessary, the others get default values if not given).</p>

<pre>   prDocForm ( { file     =&gt; $pdfFile,       # template file
                 page     =&gt; $page,          # page number (of imported template)
                 adjust   =&gt; $adjust,        # try to fill the media box
                 effect   =&gt; $effect,        # action to be taken
                 tolerant =&gt; $tolerant,      # continue even with an invalid form
                 x        =&gt; $x,             # $x points from the left
                 y        =&gt; $y,             # $y points from the bottom
                 rotate   =&gt; $degree,        # rotate
                 size     =&gt; $size,          # multiply everything by $size
                 xsize    =&gt; $xsize,         # multiply horizontally by $xsize
                 ysize    =&gt; $ysize } )      # multiply vertically by $ysize
Ex.:
    my $internalName = prDocForm ( {file     =&gt; 'myFile.pdf',
                                    page     =&gt; 2 } );
</pre>
<p>Alternative 2) You put your parameters in this order</p>

<pre>    prDocForm ( $pdfFile, [$page, $adjust, $effect, $tolerant, $x, $y, $degree,
            $size, $xsize, $ysize] )
</pre>
<p>Anyway the function returns in list context: <b>$intName</b><b>, </b><b>@BoundingBox</b><b>,</b> <b></b><b>$numberOfImages</b><b></b>, in scalar context: <b></b><b>$internalName</b><b></b> of the form.</p>
<p>Look at <b>prForm()</b> for an explanation of the parameters.</p>
<p>N.B. Usually you shouldn't adjust or change size and proportions of an interactive page. The graphic and interactive components are independent of each other and there is a great risk that any coordination is lost.</p>
<p>This function redefines a page to an &quot;XObject&quot; (the graphic parts), then the page can be reused in a much better way. Unfortunately there is an important limitation here. &quot;XObjects&quot; can only have single streams. If the page consists of many streams, you should concatenate them first. Adobe Acrobat can do that. (If it is an important file, take a copy of it first. Sometimes the procedure fails.) Open the document with Acrobat. Then choose the the &quot;TouchUp Text&quot; tool (icon or from the tools menu). Select a line of text somewhere on the page. Right-click the mouse. Choose &quot;Attributes&quot;.Change font size or anything else, and then you change it back to the old value. Save the document. If there was no text on the page, use some other &quot;Touch Up&quot; tool. Alternatively, use GhostScript to convert multi-stream PDFs (see prForm documentation for the command).</p>

<pre>   use PDF::Reuse;
   use strict;
   prDocDir('C:/temp/doc');
   prFile('newForm.pdf');
   prField('Mr/Ms', 'Mr');
   prField('First_Name', 'Lars');
   prDocForm('myFile.pdf');
   prFontSize(24);
   prText(75, 790, 'This text is added');
   prEnd();
</pre>
<p>(You can use the output from the example in <b>prJs()</b> as input to this example. Remember to save that file before closing it.)</p>
<p><b>See Remarks about JavaScript</b></p> <h3>prExtract - extract an object group</h3>
<pre>   prExtract ( $pdfFile, $pageNo, $oldInternalName )
</pre>
<p><b>oldInternalName</b>, a &quot;name&quot;-object. This is the internal name you find in the original file. Returns a <b>$newInternalName</b><b></b> which can be used for &quot;low level&quot; programming. You have better look at graphObj_pl and modules it has generated for the tutorial, e.g. thermometer.pm, to see how this function can be used.</p>
<p>When you call this function, the necessary objects will be copied to your new PDF-file, and you can refer to them with the new name you receive.</p> <h3>prField - assign a value to an interactive field</h3>
<pre>    prField ( $fieldName, $value )
</pre>
<p><b>$fieldName</b><b></b> is an interactive field in the document you are creating. It has to be spelled exactly the same way here as it spelled in the document. <b></b><b>$value</b><b></b> is what you want to assigned to the field. Put all your sentences with prField early in your script. After prFile and <b>before</b> prDoc or prDocForm and of course before prEnd. Each sentence with prField is translated to JavaScript and merged with old JavaScript</p>
<p>See <b>prDocForm()</b> for an example</p>
<p>If you are going to assign a value to a field consisting of several lines, you can write like this:</p>

<pre>   my $string = &quot;This is the first line \r second line \n 3:rd line&quot;;
   prField('fieldName', $string);
</pre>
<p>You can also let '$value' be a snippet of JavaScript-code that assigns something to the field. Then you have to put 'js:' first in &quot;$value&quot; like this:</p>

<pre>   my $sentence = encrypt('This will be decrypted by &quot;unPack&quot;(JavaScript) ');
   prField('Interest_9', &quot;js: unPack('$sentence')&quot;);
</pre>
<p>If you refer to a JavaScript function, it has to be included with prJs first. (The JavaScript interpreter will simply not be aware of old functions in the PDF-document, when the initiation is done.)</p> <h3>prFont - set current font</h3>
<pre>   prFont ( $fontName )
</pre>
<p>$fontName is an &quot;external&quot; font name. The parameter is optional. In list context returns <b>$internalName</b><b>, </b><b>$externalName</b><b>, </b><b>$oldInternalName</b><b>,</b> <b></b><b>$oldExternalname</b><b></b> The first two variables refer to the current font, the two later to the font before the change. In scalar context returns b&lt;$internalName&gt;</p>
<p>If a font wasn't found, Helvetica will be set. These names are always recognized: <b>Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Courier, Courier-Bold,</b> <b>Courier-Oblique, Courier-BoldOblique, Helvetica, Helvetica-Bold, Helvetica-Oblique,</b> <b>Helvetica-BoldOblique</b> or abbreviated <b>TR, TB, TI, TBI, C, CB, CO, CBO, H, HB, HO, HBO</b>. (<b>Symbol and ZapfDingbats</b> or abbreviated <b>S, Z</b>, also belong to the predefined fonts, but there is something with them that I really don't understand. You should print them first on a page, and then use other fonts, otherwise they are not displayed.)</p>
<p>You can also use a font name from an included page. It has to be spelled exactly as it is done there. Look in the file and search for &quot;/BaseFont&quot; and the font name. But take care, e.g. the PDFMaker which converts to PDF from different Microsoft programs, only defines exactly those letters you can see on the page. You can use the font, but perhaps some of your letters were not defined.</p>
<p>In the distribution there is an utility program, 'reuseComponent_pl', which displays included fonts in a PDF-file and prints some letters. Run it to see the name of the font and if it is worth extracting.</p>

<pre>   use PDF::Reuse;
   use strict;
   prFile('myFile.pdf');
   ####### One possibility #########
   prFont('Times-Roman');     # Just setting a font
   prFontSize(20);
   prText(180, 790, &quot;This is a heading&quot;);
   ####### Another possibility #######
   my $font = prFont('C');    # Setting a font, getting an
                              # internal name
   prAdd(&quot;BT /$font 12 Tf 25 760 Td (This is some other text)Tj ET&quot;);
   prEnd();
</pre>
<p>The example above shows you two ways of setting and using a font. One simple, and one complicated with a possibility to detail control.</p> <h3>prFontSize - set current font size</h3>
<pre>   prFontSize ( $size )
</pre>
<p>Returns <b>$actualSize</b><b>, </b><b>$fontSizeBeforetheChange</b><b></b>. Without parameters <b>prFontSize()</b> sets the size to 12 points, which is default.</p> <h3>prForm - use a page from an old document as a form/background</h3>
<p>Alternative 1) You put your parameters in an anonymous hash (only <b>file</b> is really necessary, the others get default values if not given).</p>

<pre>   prForm ( { file     =&gt; $pdfFile,       # template file
              page     =&gt; $page,          # page number (of imported template)
              adjust   =&gt; $adjust,        # try to fill the media box
              effect   =&gt; $effect,        # action to be taken
              tolerant =&gt; $tolerant,      # continue even with an invalid form
              x        =&gt; $x,             # $x points from the left
              y        =&gt; $y,             # $y points from the bottom
              rotate   =&gt; $degree,        # rotate
              size     =&gt; $size,          # multiply everything by $size
              xsize    =&gt; $xsize,         # multiply horizontally by $xsize
              ysize    =&gt; $ysize } )      # multiply vertically by $ysize
Ex.:
    my $internalName = prForm ( {file     =&gt; 'myFile.pdf',
                                 page     =&gt; 2 } );
</pre>
<p>Alternative 2) You put your parameters in this order</p>

<pre>    prForm ( $pdfFile, $page, $adjust, $effect, $tolerant, $x, $y, $degree,
            $size, $xsize, $ysize )
</pre>
<p>Anyway the function returns in list context: <b>$intName</b><b>, </b><b>@BoundingBox</b><b>,</b> <b></b><b>$numberOfImages</b><b></b>, in scalar context: <b></b><b>$internalName</b><b></b> of the form.</p>
<p><b>file</b> can be a filename, an IO::String object, a filehandle, or a scalar reference to PDF data in memory.</p>
<p>if <b>page</b> is excluded 1 is assumed.</p>
<p><b>adjust</b>, could be 1, 2 or 0/nothing. If it is 1, the program tries to adjust the form to the current media box (paper size) and keeps the proportions unchanged. If it is 2, the program tries to fill as much of the media box as possible, without regards to the original proportions. If this parameter is given, &quot;x&quot;, &quot;y&quot;, &quot;rotate&quot;, &quot;size&quot;, &quot;xsize&quot; and &quot;ysize&quot; will be ignored.</p>
<p><b>effect</b> can have 3 values: <b>'print'</b>, which is default, loads the page in an internal table, adds it to the document and prints it to the current page. <b>'add'</b>, loads the page and adds it to the document. (Now you can &quot;manually&quot; manage the way you want to print it to different pages within the document.) <b>'load'</b> just loads the page in an internal table. (You can now take <i>parts</i> of a page like fonts and objects and manage them, without adding all the page to the document.)You don't get any defined internal name of the form, if you let this parameter be 'load'.</p>
<p><b>tolerant</b> can be nothing or something. If it is undefined, you will get an error if your program tries to load a page which the system cannot really handle, if it e.g. consists of many streams. If it is set to something, you have to test the first return value $internalName to know if the function was successful. Look at the program 'reuseComponent_pl' for an example of usage.</p>
<p><b>x</b> where to start along the x-axis (cannot be combined with &quot;adjust&quot;)</p>
<p><b>y</b> where to start along the y-axis (cannot be combined with &quot;adjust&quot;)</p>
<p><b>rotate</b> A degree 0-360 to rotate the form counter-clockwise. (cannot be combined with &quot;adjust&quot;) Often the form disappears out of the media box if degree &gt;= 90. Then you can move it back with the x and y-parameters. If degree == 90, you can add the width of the form to x, If degree == 180 add both width and height to x and y, and if degree == 270 you can add the height to y.</p>
<p><b>rotate</b> can also by one of 'q1', 'q2' or 'q3'. Then the system rotates the form clockwise 90, 180 or 270 degrees and tries to keep the form within the media box.</p>
<p>The rotation takes place after the form has been resized or moved.</p>

<pre>   Ex. To rotate from portrait (595 x 842 pt) to landscape (842 x 595 pt)
   use PDF::Reuse;
   use strict;
   prFile('New_Report.pdf');
   prMbox(0, 0, 842, 595);
   prForm({file   =&gt; 'cert1.pdf',
           rotate =&gt; 'q1' } );
   prEnd();
</pre>
<p>The same rotation can be achieved like this:</p>

<pre>   use PDF::Reuse;
   use strict;
   prFile('New_Report.pdf');
   prMbox(0, 0, 842, 595);
   prForm({file   =&gt; 'cert1.pdf',
           rotate =&gt; 270,
           y      =&gt; 595 } );
   prEnd();
</pre>
<p><b>size</b> multiply every measure by this value (cannot be combined with &quot;adjust&quot;)</p>
<p><b>xsize</b> multiply horizontally by this value (cannot be combined with &quot;adjust&quot;)</p>
<p><b>ysize</b> multiply vertically by $ysize (cannot be combined with &quot;adjust&quot;)</p>
<p>This function redefines a page to an &quot;XObject&quot; (the graphic parts), then the page can be reused and referred to as a unit. Unfortunately there is an important limitation here. &quot;XObjects&quot; can only have single streams. If the page consists of many streams, you should concatenate them first. Adobe Acrobat can do that. (If it is an important file, take a copy of it first. Sometimes the procedure fails.) Open the document with Acrobat. Then choose the &quot;TouchUp Text&quot; tool. Select a line of text somewhere. Right-click the mouse. Choose &quot;Attributes&quot;. Change font size or anything else, and then you change it back to the old value. Save the document. You could alternatively save the file as Postscript and redistill it with the distiller or with Ghost script, but this is a little more risky. You might loose fonts or something else. Another alternative could be to use <b>prSinglePage()</b>.</p>
<p>Alternatively, GhostScript can be used to convert multi-stream PDFs into single-stream format compatible with prForm:</p>

<pre>    gs -sDEVICE=pdfwrite -dCompatibilityLevel=1.4 -dPDFSETTINGS=/default \
       -dNOPAUSE -dQUIET -dBATCH -dDetectDuplicateImages \
       -dCompressFonts=true -r150 -sOutputFile=output.pdf input.pdf
   use PDF::Reuse;
   use strict;
   prFile('myFile.pdf');
   prForm('best.pdf');    # Takes page No 1
   prText(75, 790, 'Dear Mr Gates');
   # ...
   prPage();
   prMbox(0, 0, 900, 960);
   my @vec = prForm(   { file =&gt; 'EUSA.pdf',
                         adjust =&gt; 1 } );
   prPage();
   prMbox();
   prText(35, 760, 'This is the final page');
   # More text ..
   #################################################################
   # We want to put a miniature of EUSA.pdf, 35 points from the left
   # 85 points up, and in the format 250 X 200 points
   #################################################################
   my $xScale = 250 / ($vec[3] - $vec[1]);
   my $yScale = 200 / ($vec[4] - $vec[2]);
   prForm ({ file =&gt; 'EUSA.pdf',
             xsize =&gt; $xScale,
             ysize =&gt; $yScale,
             x     =&gt; 35,
             y     =&gt; 85 });
   prEnd();
</pre>
<p>The first <b>prForm()</b>, in the code, is a simple and &quot;normal&quot; way of using the the function. The second time it is used, the size of the imported page is changed. It is adjusted to the media box which is current at that moment. Also data about the form is taken, so you can control more in detail how it will be displayed.</p> <h3>prGetLogBuffer - get the log buffer.</h3>
<p>prGetLogBuffer ()</p>
<p>returns a <b>$buffer</b><b></b> of the log of the current page. (It could be used e.g. to calculate a MD5-digest of what has been registered that far, instead of accumulating the single values) A log has to be active, see <b>prLogDir()</b> below</p>
<p>Look at &quot;Using the template&quot; and &quot;Restoring a document from the log&quot; in the tutorial for examples of usage.</p> <h3>prGraphState - define a graphic state parameter dictionary</h3>
<pre>   prGraphState ( $string )
</pre>
<p>This is a &quot;low level&quot; function. Returns <b>$internalName</b><b></b>. The <b></b><b>$string</b><b></b> has to be a complete dictionary with initial &quot;&lt;&lt;&quot; and terminating &quot;&gt;&gt;&quot;. No syntactical checks are made. Perhaps you will never have to use this function.</p>

<pre>   use PDF::Reuse;
   use strict;
   prFile('myFile.pdf');
   ###################################################
   # Draw a triangle with Gs0 (automatically defined)
   ###################################################
   my $str = &quot;q\n&quot;;
   $str   .= &quot;/Gs0 gs\n&quot;;
   $str   .= &quot;150 700 m\n&quot;;
   $str   .= &quot;225 800 l\n&quot;;
   $str   .= &quot;300 700 l\n&quot;;
   $str   .= &quot;150 700 l\n&quot;;
   $str   .= &quot;S\n&quot;;
   $str   .= &quot;Q\n&quot;;
   prAdd($str);
   ########################################################
   # Define a new graph. state param. dic. and draw a new
   # triangle further down
   ########################################################
   $str = '&lt;&lt;/Type/ExtGState/SA false/SM 0.02/TR2 /Default'
                      . '/LW 15/LJ 1/ML 1&gt;&gt;';
   my $gState = prGraphState($str);
   $str  = &quot;q\n&quot;;
   $str .= &quot;/$gState gs\n&quot;;
   $str .= &quot;150 500 m\n&quot;;
   $str .= &quot;225 600 l\n&quot;;
   $str .= &quot;300 500 l\n&quot;;
   $str .= &quot;150 500 l\n&quot;;
   $str .= &quot;S\n&quot;;
   $str .= &quot;Q\n&quot;;
   prAdd($str);
   prEnd();
</pre> <h3>prImage - reuse an image from an old PDF document</h3>
<p>Alternative 1) You put your parameters in an anonymous hash (only <b>file</b> is really necessary, the others get default values if not given).</p>

<pre>   prImage( { file     =&gt; $pdfFile,       # template file
              page     =&gt; $page,          # page number
              imageNo  =&gt; $imageNo        # image number
              adjust   =&gt; $adjust,        # try to fill the media box
              effect   =&gt; $effect,        # action to be taken
              x        =&gt; $x,             # $x points from the left
              y        =&gt; $y,             # $y points from the bottom
              rotate   =&gt; $degree,        # rotate
              size     =&gt; $size,          # multiply everything by $size
              xsize    =&gt; $xsize,         # multiply horizontally by $xsize
              ysize    =&gt; $ysize } )      # multiply vertically by $ysize
Ex.:
   prImage( { file    =&gt; 'myFile.pdf',
              page    =&gt; 10,
              imageNo =&gt; 2 } );
</pre>
<p>Alternative 2) You put your parameters in this order</p>

<pre>    prImage ( $pdfFile, [$page, $imageNo, $effect, $adjust, $x, $y, $degree,
            $size, $xsize, $ysize] )
</pre>
<p>Returns in scalar context <b>$internalName</b><b></b> As a list <b></b><b>$internalName</b><b>, </b><b>$width</b><b>,</b> <b></b><b>$height</b><b></b></p>
<p>Assumes that $pageNo and $imageNo are 1, if not specified. If $effect is given and anything else then 'print', the image will be defined in the document, but not shown at this moment.</p>
<p>For all other parameters, look at <b>prForm()</b>.</p>

<pre>   use PDF::Reuse;
   use strict;
   prFile('myFile.pdf');
   my @vec = prImage({ file  =&gt; 'best.pdf',
                       x     =&gt; 10,
                       y     =&gt; 400,
                       xsize =&gt; 0.9,
                       ysize =&gt; 0.8 } );
   prText(35, 760, 'This is some text');
   # ...
   prPage();
   my @vec2 = prImage( { file    =&gt; 'destiny.pdf',
                         page    =&gt; 1,
                         imageNo =&gt; 1,
                         effect  =&gt; 'add' } );
   prText(25, 760, &quot;There shouldn't be any image on this page&quot;);
   prPage();
   ########################################################
   #  Now we make both images so that they could fit into
   #  a box 300 X 300 points, and they are displayed
   ########################################################
   prText(25, 800, 'This is the first image :');
   my $xScale = 300 / $vec[1];
   my $yScale = 300 / $vec[2];
   if ($xScale &lt; $yScale)
   {  $yScale = $xScale;
   }
   else
   {  $xScale = $yScale;
   }
   prImage({ file   =&gt; 'best.pdf',
             x      =&gt; 25,
             y      =&gt; 450,
             xsize  =&gt; $xScale,
             ysize  =&gt; $yScale} );
   prText(25, 400, 'This is the second image :');
   $xScale = 300 / $vec2[1];
   $yScale = 300 / $vec2[2];
   if ($xScale &lt; $yScale)
   {  $yScale = $xScale;
   }
   else
   {  $xScale = $yScale;
   }
   prImage({ file   =&gt; 'destiny.pdf',
             x      =&gt; 25,
             y      =&gt; 25,
             xsize  =&gt; $xScale,
             ysize  =&gt; $yScale} );
   prEnd();
</pre>
<p>On the first page an image is displayed in a simple way. While the second page is processed, <b>prImage()</b>, loads an image, but it is not shown here. On the 3:rd page, the two images are scaled and shown.</p>
<p>In the distribution there is an utility program, 'reuseComponent_pl', which displays included images in a PDF-file and their &quot;names&quot;.</p> <h3>prInit - add JavaScript to be executed at initiation</h3>
<pre>   prInit ( $string, $duplicateCode )
</pre>
<p><b>$string</b><b></b> can be any JavaScript code, but you can only refer to functions included with prJs. The JavaScript interpreter will not know other functions in the document. Often you can add new things, but you can't remove or change interactive fields, because the interpreter hasn't come that far, when initiation is done.</p>
<p><b>$duplicateCode</b><b></b> is undefined or anything. It duplicates the JavaScript code which has been used at initiation, so you can look at it from within Acrobat and debug it. It makes the document bigger. This parameter is <b>deprecated</b>.</p>

<pre>   use PDF::Reuse;
   use strict;
   prFile('myFile.pdf');
   prInit('app.alert(&quot;This is displayed when opening the document&quot;);');
   prEnd();
</pre>
<p>Remark: Avoid to use &quot;return&quot; in the code you use at initiation. If your user has downloaded a page with Web Capture, and after that opens a PDF-document where a JavaScript is run at initiation and that JavaScript contains a return-statement, a bug occurs. The JavaScript interpreter &quot;exits&quot; instead of returning, the execution of the JavaScript might finish to early. This is a bug in Acrobat/Reader 5.</p> <h3>prInitVars - initiate global variables and internal tables</h3>
<pre>   prInitVars(1)
</pre>
<p>If you run programs with PDF::Reuse as persistent procedures, you probably need to initiate global variables. If you have '1' or anything as parameter, internal tables for forms, images, fonts and interactive functions are <b>not</b> initiated. The module &quot;learns&quot; offset and sizes of used objects, and can process them faster, but at the same time the size of the program grows.</p>

<pre>   use PDF::Reuse;
   use strict;
   prInitVars();     # To initiate ALL global variables and tables
   # prInitVars(1);  # To make it faster, but more memory consuming
   $| = 1;
   print STDOUT &quot;Content-Type: application/pdf \n\n&quot;;
   prFile();         # To send the document uncatalogued to STDOUT
   prForm('best.pdf');
   prText(25, 790, 'Dear Mr. Anders Persson');
   # ...
   prEnd();
</pre>
<p>If you call this function without parameters all global variables, including the internal tables, are initiated.</p> <h3>prAltJpeg - import a low-res jpeg-image for display and a high-res jpeg-image for printing</h3>
<pre>   prAltJpeg ( $imageData, $width, $height, $format, $altImageData, $altWidth, $altHeight, $altFormat )
</pre>
<p><b>$imageData</b><b></b> contains 1 single jpeg-image. <b></b><b>$width</b><b></b> and <b></b><b>$height</b><b></b> also have to be specified. <b></b><b>$format</b><b></b> indicates the format the image data takes: 0 for file, 1 for binary string. <b></b><b>$altImageData</b><b></b> etc. follows the same foramt. Returns the <b></b><b>$internalName</b><b></b></p>

<pre>   use PDF::Reuse;
   use Image::Info qw(image_info dim);
   use strict;
   my $file = 'myImage.jpg';
   my $info = image_info($file);
   my ($width, $height) = dim($info);    # Get the dimensions
   my $colortype = $info-&gt;{color_type};  # get color space
   my $alt_file = 'myImage.jpg';
   my $alt_info = image_info($alt_file);
   my ($alt_width, $alt_height) = dim($alt_info);
   prFile('myFile.pdf');
   my $intName = prAltJpeg(&quot;$file&quot;,         # Define the image
                            $width,         # in the document
                            $height,
                            0,
                            &quot;$alt_file&quot;,
                            $alt_width,
                            $alt_height,
                            0);
   my $str = &quot;q\n&quot;;
   $str   .= &quot;$width 0 0 $height 10 10 cm\n&quot;;
   $str   .= &quot;/$intName Do\n&quot;;
   $str   .= &quot;Q\n&quot;;
   prAdd($str);
   prEnd();
</pre> <h3>prJpeg - import a jpeg-image</h3>
<pre>   prJpeg ( $imageData, $width, $height, $format )
</pre>
<p><b>$imageData</b><b></b> contains 1 single jpeg-image. <b></b><b>$width</b><b></b> and <b></b><b>$height</b><b></b> also have to be specified. <b></b><b>$format</b><b></b> indicates the format the image data takes: 0 for file, 1 for binary string. Returns the <b></b><b>$internalName</b><b></b></p>

<pre>   use PDF::Reuse;
   use Image::Info qw(image_info dim);
   use strict;
   my $file = 'myImage.jpg';
   my $info = image_info($file);
   my ($width, $height) = dim($info);    # Get the dimensions
   prFile('myFile.pdf');
   my $intName = prJpeg(&quot;$file&quot;,         # Define the image
                         $width,         # in the document
                         $height,
                         0);
   my $str = &quot;q\n&quot;;
   $str   .= &quot;$width 0 0 $height 10 10 cm\n&quot;;
   $str   .= &quot;/$intName Do\n&quot;;
   $str   .= &quot;Q\n&quot;;
   prAdd($str);
   prEnd();
</pre>
<p>This is a little like an extra or reserve routine to add images to the document. The most simple way is to use <b>prImage()</b></p> <h3>prJs - add JavaScript</h3>
<pre>   prJs ( $string|$fileName )
</pre>
<p>To add JavaScript to your new document. <b>$string</b><b></b> has to consist only of JavaScript functions: function a (..){ ... } function b (..) { ...} and so on If <b></b><b>$string</b><b></b> doesn't contain '{', <b></b><b>$string</b><b></b> is interpreted as a filename. In that case the file has to consist only of JavaScript functions.</p>
<p><b>See &quot;Remarks about JavaScript&quot;</b></p> <h3>prLink - add a hyper link</h3>
<pre>   prLink( { page   =&gt; $pageNo,     # Starting with 1  !
             x      =&gt; $x,
             y      =&gt; $y,
             width  =&gt; $width,
             height =&gt; $height,
             URI    =&gt; $URI     } );
</pre>
<p>You can also call prLink like this:</p>

<pre>   prLink($page, $x, $y, $width, $height, $URI);
</pre>
<p>You have to put prLink <b>after prFile and before the sentences where its' page</b> <b>is created</b>. The links are created at the page-breaks. If the page is already created, no new link will be inserted.</p>
<p>Here is an example where the links of a 4 page document are preserved, and a link is added at the end of the document. We assume that there is some suitable text at that place (x = 400, y = 350):</p>

<pre>   use strict;
   use PDF::Reuse;
   prFile('test.pdf');
   prLink( {page   =&gt; 4,
            x      =&gt; 400,
            y      =&gt; 350,
            width  =&gt; 105,
            height =&gt; 15,
            URI    =&gt; 'http://www.purelyInvented.com/info.html' } );
   prDoc('fourPages.pdf');
   prEnd();
</pre>
<p>( If you are creating each page of a document separately, you can also use 'hyperLink' from PDF::Reuse::Util. Then you get an external text in Helvetica-Oblique, underlined and in blue.</p>

<pre>  use strict;
  use PDF::Reuse;
  use PDF::Reuse::Util;
  prFile('test.pdf');
  prForm('template.pdf', 5);
  my ($from, $pos) = prText(25, 700, 'To get more information  ');
  $pos = hyperLink( $pos, 700, 'Press this link',
                    'http://www.purelyInvented.com/info.html' );
  ($from, $pos) = prText( $pos, 700, ' And get connected');
  prEnd();
</pre>
<p>'hyperLink' has a few parameters: $x, $y, $textToBeShown, $hyperLink and $fontSize (not shown in the example). It returns current x-position. )</p> <h3>prLog - add a string to the log</h3>
<pre>   prLog ( $string )
</pre>
<p>Adds whatever you want to the current log (a reference No, a commentary, a tag ?) A log has to be active see <b>prLogDir()</b></p>
<p>Look at &quot;Using the template&quot; and &quot;Restoring the document from the log&quot; in the tutorial for an example.</p> <h3>prLogDir - set directory for the log</h3>
<pre>   prLogDir ( $directory )
</pre>
<p>Sets a directory for the logs and activates the logging. A little log file is created for each PDF-file. Normally it should be much, much more compact then the PDF-file, and it should be possible to restore or verify a document with the help of it. (Of course you could compress or store the logs in a database to save even more space.)</p>

<pre>   use PDF::Reuse;
   use strict;
   prDocDir('C:/temp/doc');
   prLogDir('C:/run');
   prFile('myFile.pdf');
   prForm('best.pdf');
   prText(25, 790, 'Dear Mr. Anders Persson');
   # ...
   prEnd();
</pre>
<p>In this example a log file with the name 'myFile.pdf.dat' is created in the directory 'C:\run'. If that directory doesn't exist, the system tries to create it. (But, just as mkdir does, it only creates the last level in a directory tree.)</p> <h3>prMbox - define the format (MediaBox) for a new page.</h3>
<pre>   prMbox ( $lowerLeftX, $lowerLeftY, $upperRightX, $upperRightY )
</pre>
<p>If the function or the parameters are missing, they are set to 0, 0, 595, 842 points respectively. Only for new pages. Pages created with prDoc and prSinglePage keep their media boxes unchanged.</p>
<p>See <b>prForm()</b> for an example.</p> <h3>prPage - create/insert a page</h3>
<pre>   prPage ($noLog)
</pre>
<p>Don't use the optional parameter, it is only used internally, not to clutter the log, when automatic page breaks are made.</p>
<p>See <b>prForm()</b> for an example.</p> <h3>prSinglePage - take single pages, one by one, from an old document</h3>
<pre>   prSinglePage($file, $pageNumber)
</pre>
<p>$pageNumber is optional. If not given, next page is assumed Returns number of remaining pages. This function is a variant of prDoc for single pages, with the addition that it has a counter of last page read, and total number of pages of the old document, so it can be used to loop through a document.</p>
<p>To add a form, image and page number to each page of a document (The document Battery.pdf is cropped so each page is fairly small) You could also have used prDoc, but only if you knew in advance the number of pages of the old document</p>

<pre>   use PDF::Reuse;
   use PDF::Reuse::Util;
   use strict;
   prFile('test.pdf');
   my $pageNumber = 0;
   my $left = 1;            # Every valid PDF-document has at least 1 page,
                            # so that can be assumed
   while ($left)
   {   $pageNumber++;
       prForm(  { file =&gt;'Words.pdf',
                  page =&gt; 5,
                  x    =&gt; 150,
                  y    =&gt; 150} );
       prImage( { file    =&gt;'Media.pdf',
                  page    =&gt; 6,
                  imageNo =&gt; 1,
                  x       =&gt; 450,
                  y       =&gt; 450 } );
       blackText();
       prText( 360, 250, $pageNumber);
       $left = prSinglePage('Battery.pdf');
    }
    prEnd;
</pre>
<p>prSinglePage creates a new page from an old document and adds new content (to the array of streams of that page). Most often you can add new contents to the page like the example above, and it works fine, but sometimes you get surprises. There can e.g. be instructions in the earlier contents to make filling color white, and then you will probably not see added new text. That is why <b>PDF::Reuse::Util::blackText()</b> is used in the example. There can be other instructions like moving or rotating the user space. Also new contents can end up outside the crop-box. Of course all new programs should be tested. If prSinglePage can't be used, try to use prForm followed by prPage instead.</p> <h3>prStrWidth - calculate the string width</h3>
<pre>   prStrWidth($string, $font, $fontSize)
</pre>
<p>Returns string width in points. Should be used in conjunction with one of these predefined fonts of Acrobat/Reader: Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic, Courier, Courier-Bold, Courier-Oblique, Courier-BoldOblique, Helvetica, Helvetica-Bold, Helvetica-Oblique, Helvetica-BoldOblique or with a TrueType font embedded with prTTFont. If some other font is given, Helvetica is used, and the returned value will at the best be approximate.</p> <h3>prText - add a text-string</h3>
<pre>   prText ( $x, $y, $string, $align, $rotation )
</pre>
<p>Puts <b>$string</b><b></b> at position <b></b><b>$x</b><b>, </b><b>$y</b><b></b> Returns 1 in scalar context. Returns ($xFrom, $xTo) in list context. $xTo will not be defined together with a rotation. <b>prStrWidth()</b> is used to calculate the length of the strings, so only the predefined fonts together with Acrobat/Reader, or embedded TrueType fonts will give reliable values for $xTo.</p>
<p>$align can be 'left' (= default), 'center' or 'right'. The parameter is optional.</p>
<p>$rotation can be a degree 0 - 360, 'q1', 'q2' or 'q3'. Also optional.</p>
<p>Current font and font size are used. (If you use <b>prAdd()</b> before this function, many other things could also influence the text.)</p>

<pre>   use strict;
   use PDF::Reuse;
   prFile('test.pdf');
   #####################################
   # Use a &quot;curser&quot; ($pos) along a line
   #####################################
   my ($from, $pos) = prText(25, 800, 'First write this. ');
   ($from, $pos) = prText($pos, 800, 'Then write this. ');
   prText($pos, 800, 'Finally write this.');
   #####################################
   # Right adjust and center sentences
   #####################################
   prText( 200, 750, 'A short sentence', 'right');
   prText( 200, 735, 'This is a longer sentence', 'right');
   prText( 200, 720, 'A word', 'right');
   prText( 200, 705, 'Centered around a point 200 points from the left', 'center');
   prText( 200, 690, 'The same center', 'center');
   prText( 200, 675, '-&gt;.&lt;-', 'center');
   ############
   # Rotation
   ############
   prText( 200, 550, ' Rotate 0 degrees','', 0);
   prText( 200, 550, ' Rotate 60 degrees','', 60);
   prText( 200, 550, ' Rotate 120 degrees','', 120);
   prText( 200, 550, ' Rotate 180 degrees','', 180);
   prText( 200, 550, ' Rotate 240 degrees','', 240);
   prText( 200, 550, ' Rotate 300 degrees','', 300);
   prText( 400, 430, 'Rotate 90 degrees clock-wise','','q1');
   prText( 400, 430, 'Rotate 180 degrees clock-wise','', 'q2');
   prText( 400, 430, 'Rotate 270 degrees clock-wise','', 'q3');
   ##########################
   # Rotate and right adjust
   ##########################
   prText( 200, 230, 'Rotate 90 degrees clock-wise ra-&gt;','right','q1');
   prText( 200, 230, 'Rotate 180 degrees clock-wise ra-&gt;','right', 'q2');
   prText( 200, 230, 'Rotate 270 degrees clock-wise ra-&gt;','right', 'q3');
   prEnd();
</pre> <h3>prTTFont - select and embed a TrueType font</h3>
<pre>  prTTFont ( &quot;/path/to/font/file.ttf&quot; )
</pre>
<p>This function is equivalent to &quot;prFont&quot; except that rather than restricting you to the list of core built-in fonts, it allows you to select an external TrueType font file and have it embedded in your PDF document. Using TrueType fonts also enables the &quot;prText&quot; function to accept UTF-8 strings, which allows you to use characters outside the Mac-Roman/Win-ANSI character sets used by the built-in fonts.</p>
<p>You can specify the same font path multiple times in one document and only one copy will be embedded. Alternatively, &quot;prTTFont&quot; returns an identifier which can be used to select the same font again:</p>

<pre>  my $arial = prTTFont('/path/to/Arial.ttf');
  prFontSize(20);
  prText(20, 700, 'Some text in Arial');
  #
  # ... later ...
  #
  prPage();
  prTTFont($arial);
  prFontSize(12);
  prText(20, 700, 'Some more text in Arial');
  #
  #  to pass a UTF8 string to prText
  #
  prText(20, 675, &quot;T\x{113}n\x{101} koutou&quot;);  # T?n? Koutou
</pre>
<p>In list context this function returns $internalName, $externalName, $oldInternalName, $oldExternalname. The first two variables refer to the current font, the last two refer to the font before the change. In scalar context only $internalName is returned.</p>
<p>Note: To use this function, you must have the Font::TTF and Text::PDF modules installed.</p>
<p>Text set in an embedded TrueType font is searchable and copyable: a /ToUnicode CMap mapping the embedded glyphs back to Unicode is generated automatically and written with the font. Only the glyphs actually used are mapped, so the mapping costs nothing for characters the document does not contain. Code points outside the Basic Multilingual Plane are encoded as UTF-16BE surrogate pairs, as the PDF specification requires.</p>
<p>No option is provided to suppress the CMap. It is small, it is what makes the text usable, and a PDF whose text cannot be extracted is rarely what anyone wants.</p> <h2>INTERNAL OR DEPRECATED FUNCTIONS</h2>
<dl> 
<dt>prBar - define and paint bars for bar fonts</dt> 
<dd> <pre>   prBar ($x, $y, $string)
    </pre> <p>Prints a bar font pattern at the current page. Returns $internalName for the font. $x and $y are coordinates in points and $string should consist of the characters '0', '1' and '2' (or 'G'). '0' is a white bar, '1' is a dark bar. '2' and 'G' are dark, slightly longer bars, guard bars. You can use e.g. GD::Barcode or one module in that group to calculate the bar code pattern. prBar &quot;translates&quot; the pattern to white and black bars.</p>  <pre>   use PDF::Reuse;
   use GD::Barcode::Code39;
   use strict;
   prFile('myFile.pdf');
   my $oGdB = GD::Barcode::Code39-&gt;new('JOHN DOE');
   my $sPtn = $oGdB-&gt;barcode();
   prBar(100, 600, $sPtn);
   prEnd();
    </pre> <p>Internally the module uses a font for the bars, so you might want to change the font size before calling this function. In that case, use <b>prFontSize()</b> . If you call this function without arguments it defines the bar font but does not write anything to the current page.</p> <p><b>An easier and often better way to produce bar codes is to use PDF::Reuse::Barcode.</b> Look at that module!</p> </dd> 
<dt>prCid - define time stamp/check id</dt> 
<dd> <pre>   prCid ( $timeStamp )
    </pre> <p>An internal function. Don't bother about it. It is used in automatic routines when you want to restore a document. It gives modification time of the next PDF-file or JavaScript. See &quot;Restoring a document from the log&quot; in the tutorial for more about the time stamp</p> </dd> 
<dt>prId - define id-string of a PDF document</dt> 
<dd> <pre>   prId ( $string )
    </pre> <p>An internal function. Don't bother about it. It is used e.g. when a document is restored and an id has to be set, not calculated.</p> </dd> 
<dt>prIdType - define id-type</dt> 
<dd> <pre>   prIdType ( $string )
    </pre> <p>An internal function. Avoid using it. <b>$string</b><b></b> could be &quot;Rep&quot; for replace or &quot;None&quot; to avoid calculating an id.</p> <p>Normally you don't use this function. Then an id is calculated with the help of Digest::MD5::md5_hex and some data from the run.</p> </dd> 
<dt>prTouchUp - make changes and reuse more difficult</dt> 
<dd> <pre>   prTouchUp (1);
    </pre> <p>By default and after you have issued <b>prTouchUp</b>(1), you can change the document with the TouchUp tool from within Acrobat. If you want to switch off this possibility, you use <b>prTouchUp()</b> without any parameter. Then the user shouldn't be able to change anything graphic by mistake. He has to do something premeditated and perhaps with a little effort. He could still save it as Postscript and redistill, or he could remove or add single pages. (Here is a strong reason why the log files, and perhaps also check sums, are needed. It would be very difficult to forge a document unless the forger also has access to your computer and knows how the check sums are calculated.)</p> <p><b>Avoid to switch off the TouchUp tool for your templates.</b> It creates an extra level within the PDF-documents . Use this function for your final documents.</p> <p>See &quot;Using the template&quot; in the tutorial for an example.</p> <p>This function works for pages created with prPage, but mot with prDoc and prSinglePage, So it is more or less deprecated as these function have developed.</p> <p>(To encrypt your documents: use the batch utility within Acrobat)</p> </dd> 
<dt>prVers - check version of log and program</dt> 
<dd> <pre>   prVers ( $versionNo )
    </pre> <p>To check version of this module in case a document has to be restored.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<pre>   PDF::Reuse::Tutorial
   PDF::Reuse::Barcode
   PDF::Reuse::OverlayChart
</pre>
<p>To program with PDF-operators, look at &quot;The PDF-reference Manual&quot; which probably is possible to download from http://partners.adobe.com/asn/tech/pdf/specifications.jsp Look especially at chapter 4 and 5, Graphics and Text, and the Operator summary.</p>
<p>Technical Note # 5186 contains the &quot;Acrobat JavaScript Object Specification&quot;. I downloaded it from http://partners.adobe.com/asn/developer/technotes/acrobatpdf.html</p>
<p>If you are serious about producing PDF-files, you probably need Adobe Acrobat sooner or later. It has a price tag. Other good programs are GhostScript and GSview. I got them via http://www.cs.wisc.edu/~ghost/index.html Sometimes they can replace Acrobat. A nice little detail is e.g. that GSview shows the x- and y-coordinates better then Acrobat. If you need to convert HTML-files to PDF, HTMLDOC is a possible tool. Download it from http://www.easysw.com . A simple tool for vector graphics is Mayura Draw 2.04, download it from http://www.mayura.com. It is free. I have used it to produce the graphic OO-code in the tutorial. It produces postscript which the Acrobat Distiller (you get it together with Acrobat) or Ghostscript can convert to PDF.(The commercial product, Mayura Draw 4.01 or something higher can produce PDF-files straight away)</p>
<p>If you want to import jpeg-images, you might need</p>

<pre>   Image::Info
</pre>
<p>To get definitions for e.g. colors, take them from</p>

<pre>   PDF::API2::Util
</pre> <h2>LIMITATIONS</h2>
<p>Meta data, info and many other features of the PDF-format have not been implemented in this module.</p>
<p>Many things can be added afterwards, after creating the files. If you e.g. need files to be encrypted, you can use a standard batch routine within Adobe Acrobat.</p> <h2>THANKS TO</h2>
<p>Martin Langhoff, Matisse Enzer, Yunliang Yu and others who have contributed with code, suggestions and error reports.</p>
<p>Grant McLean has implemented font embedding by grafting Font::TTF and Text::PDF::TTFont0 onto the PDF::Reuse API. He has written the embedded packages PDF::Reuse::DocProxy and PDF::Reuse::TTFont.</p>
<p>The functionality of prDoc and prSinglePage to include new contents was developed for a specific task with support from the Electoral Enrolment Centre, Wellington, New Zealand</p> <h2>MAILING LIST</h2>
<pre>   http://groups.google.com/group/PDF-Reuse
</pre> <h2>AUTHOR</h2>
<p>Lars Lundberg larslund@cpan.org Chris Nighswonger cnighs@cpan.org</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003 - 2004 Lars Lundberg, Solidez HB. Copyright (C) 2005 Karin Lundberg. Copyright (C) 2006 - 2010 Lars Lundberg, Solidez HB. Copyright (C) 2010 - 2019 Chris Nighswonger This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER</h2>
<p>You get this module free as it is, but nothing is guaranteed to work, whatever implicitly or explicitly stated in this document, and everything you do, you do at your own risk - I will not take responsibility for any damage, loss of money and/or health that may arise from the use of this module.</p>
