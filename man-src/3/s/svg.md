---
title: "SVG(3)"
name: "svg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svg/"
description: "SVG – Perl extension for generating Scalable Vector Graphics (SVG) documents."
---

<p>SVG – Perl extension for generating Scalable Vector Graphics (SVG) documents.</p> <h2>SYNOPSIS</h2>
<pre><code>    #!/usr/bin/perl
    use strict;
    use warnings;
    use SVG;
    # create an SVG object
    my $svg= SVG-&gt;new( width =&gt; 200, height =&gt; 200);
    # use explicit element constructor to generate a group element
    my $y = $svg-&gt;group(
        id =&gt; 'group_y',
        style =&gt; {
            stroke =&gt; 'red',
            fill   =&gt; 'green'
        },
    );
    # add a circle to the group
    $y-&gt;circle( cx =&gt; 100, cy =&gt; 100, r =&gt; 50, id =&gt; 'circle_in_group_y' );
    # or, use the generic 'tag' method to generate a group element by name
    my $z = $svg-&gt;tag('g',
                    id    =&gt; 'group_z',
                    style =&gt; {
                        stroke =&gt; 'rgb(100,200,50)',
                        fill   =&gt; 'rgb(10,100,150)'
                    }
                );
    # create and add a circle using the generic 'tag' method
    $z-&gt;tag('circle', cx =&gt; 50, cy =&gt; 50, r =&gt; 100, id =&gt; 'circle_in_group_z');
    # create an anchor on a rectangle within a group within the group z
    my $k = $z-&gt;anchor(
        id      =&gt; 'anchor_k',
        -href   =&gt; 'http://test.hackmare.com/',
        target =&gt; 'new_window_0'
    )-&gt;rectangle(
        x     =&gt; 20, y      =&gt; 50,
        width =&gt; 20, height =&gt; 30,
        rx    =&gt; 10, ry     =&gt; 5,
        id    =&gt; 'rect_k_in_anchor_k_in_group_z'
    );
    # now render the SVG object, implicitly use svg namespace
    print $svg-&gt;xmlify;
    # or render a child node of the SVG object without rendering the entire object
    print $k-&gt;xmlify; #renders the anchor $k above containing a rectangle, but does not
                      #render any of the ancestor nodes of $k
    # or, explicitly use svg namespace and generate a document with its own DTD
    print $svg-&gt;xmlify(-namespace=&gt;'svg');
    # or, explicitly use svg namespace and generate an inline docunent
    print $svg-&gt;xmlify(
        -namespace =&gt; "svg",
        -pubid =&gt; "-//W3C//DTD SVG 1.0//EN",
        -inline   =&gt; 1
    );</code></pre><p>See the other modules in this distribution: SVG::DOM, SVG::XML, SVG::Element, and SVG::Extension.</p><p>See SVG::Parser for reading SVG files as "SVG" objects.</p><h3>Converting SVG to PNG and other raster image formats</h3><p>The convert command of &lt;http://www.imagemagick.org/&gt; (also via Image::Magick ) can convert SVG files to PNG and other formats.</p><p>Image::LibRSVG can convert SVG to other format.</p><h2>EXAMPLES</h2>
<p>examples/circle.pl generates the following image:</p>

<pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot; standalone=&quot;yes&quot;?&gt;
  &lt;!DOCTYPE svg PUBLIC &quot;-//W3C//DTD SVG 1.0//EN&quot; &quot;http://www.w3.org/TR/2001/REC-SVG-20010904/DTD/svg10.dtd&quot;&gt;
  &lt;svg height=&quot;200&quot; width=&quot;200&quot; xmlns=&quot;http://www.w3.org/2000/svg&quot; xmlns:svg=&quot;http://www.w3.org/2000/svg&quot; xmlns:xlink=&quot;http://www.w3.org/1999/xlink&quot;&gt;
  &lt;title &gt;I am a title&lt;/title&gt;
  &lt;g id=&quot;group_y&quot; style=&quot;fill: green; stroke: red&quot;&gt;
  &lt;circle cx=&quot;100&quot; cy=&quot;100&quot; id=&quot;circle_in_group_y&quot; r=&quot;50&quot; /&gt;
  &lt;!-- This is a comment --&gt;
  &lt;/g&gt;
  &lt;/svg&gt;
</pre>
<p>That you can either embed directly into HTML or can include it using:</p>

<pre>   &lt;object data=&quot;file.svg&quot; type=&quot;image/svg+xml&quot;&gt;&lt;/object&gt;
</pre>
<p>(The image was converted to png using Image::LibRSVG. See the svg2png.pl script in the examples directory.)</p>
<p>See also the <b>examples</b> directory in this distribution which contains several fully documented examples.</p> <h2>DESCRIPTION</h2>
<p>SVG is a 100% Perl module which generates a nested data structure containing the DOM representation of an SVG (Scalable Vector Graphics) image. Using SVG, you can generate SVG objects, embed other SVG instances into it, access the DOM object, create and access javascript, and generate SMIL animation content.</p> <h3>General Steps to generating an SVG document</h3>
<p>Generating SVG is a simple three step process:</p>
<dl> 
<dt>1 Construct a new SVG object with &quot;new&quot;.</dt> 
 
<dt>2 Call element constructors such as &quot;circle&quot; and &quot;path&quot; to create SVG elements.</dt> 
 
<dt>3 Render the SVG object into XML using the &quot;xmlify&quot; method.</dt> 

</dl>
<p>The &quot;xmlify&quot; method takes a number of optional arguments that control how SVG renders the object into XML, and in particular determine whether a standalone SVG document or an inline SVG document fragment is generated:</p> <h3>-standalone</h3>
<p>A complete SVG document with its own associated DTD. A namespace for the SVG elements may be optionally specified.</p> <h3>-inline</h3>
<p>An inline SVG document fragment with no DTD that is embedded within other XML content. As with standalone documents, an alternate namespace may be specified.</p>
<p>No XML content is generated until the third step is reached. Up until this point, all constructed element definitions reside in a DOM-like data structure from which they can be accessed and modified.</p> <h3>EXPORTS</h3>
<p>None. However, SVG permits both options and additional element methods to be specified in the import list. These options and elements are then available for all SVG instances that are created with the &quot;new&quot; constructor. For example, to change the indent string to two spaces per level:</p>

<pre>    use SVG (-indent =&gt; &quot;  &quot;);
</pre>
<p>With the exception of -auto, all options may also be specified to the &quot;new&quot; constructor. The currently supported options and their default value are:</p>

<pre>    # processing options
    -auto       =&gt; 0,       # permit arbitrary autoloading of all unrecognised elements
    -printerror =&gt; 1,       # print error messages to STDERR
    -raiseerror =&gt; 1,       # die on errors (implies -printerror)
    # rendering options
    -indent     =&gt; &quot;\t&quot;,    # what to indent with
    -elsep      =&gt; &quot;\n&quot;,    # element line (vertical) separator
                            #     (note that not all agents ignor trailing blanks)
    -nocredits  =&gt; 0,       # enable/disable credit note comment
    -namespace  =&gt; '',      # The root element's (and it's children's) namespace prefix
    # XML and Doctype declarations
    -inline     =&gt; 0,       # inline or stand alone
    -docroot    =&gt; 'svg',   # The document's root element
    -version    =&gt; '1.0',
    -extension  =&gt; '',
    -encoding   =&gt; 'UTF-8',
    -xml_svg    =&gt; 'http://www.w3.org/2000/svg',   # the svg xmlns attribute
    -xml_xlink  =&gt; 'http://www.w3.org/1999/xlink', # the svg tag xmlns:xlink attribute
    -standalone =&gt; 'yes',
    -pubid      =&gt; &quot;-//W3C//DTD SVG 1.0//EN&quot;,      # formerly -identifier
    -sysid      =&gt; 'http://www.w3.org/TR/2001/REC-SVG-20010904/DTD/svg10.dtd', # the system id
</pre>
<p>SVG also allows additional element generation methods to be specified in the import list. For example to generate 'star' and 'planet' element methods:</p>

<pre>    use SVG qw(star planet);
</pre>
<p>or:</p>

<pre>    use SVG (&quot;star&quot;,&quot;planet&quot;);
</pre>
<p>This will add 'star' to the list of elements supported by SVG.pm (but not of course other SVG parsers...). Alternatively the '-auto' option will allow any unknown method call to generate an element of the same name:</p>

<pre>    use SVG (-auto =&gt; 1, &quot;star&quot;, &quot;planet&quot;);
</pre>
<p>Any elements specified explicitly (as 'star' and 'planet' are here) are predeclared; other elements are defined as and when they are seen by Perl. Note that enabling '-auto' effectively disables compile-time syntax checking for valid method names.</p>

<pre>    use SVG (
        -auto       =&gt; 0,
        -indent     =&gt; &quot;  &quot;,
        -raiseerror  =&gt; 0,
        -printerror =&gt; 1,
        &quot;star&quot;, &quot;planet&quot;, &quot;moon&quot;
    );
</pre> <h3>Default SVG tag</h3>
<p>The Default SVG tag will generate the following XML:</p>

<pre>  $svg = SVG-&gt;new;
  print $svg-&gt;xmlify;
</pre>
<p>Resulting XML snippet:</p>

<pre>  &lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot; standalone=&quot;yes&quot;?&gt;
  &lt;!DOCTYPE svg PUBLIC &quot;-//W3C//DTD SVG 1.0//EN&quot; &quot;http://www.w3.org/TR/2001/REC-SVG-20010904/DTD/svg10.dtd&quot;&gt;
  &lt;svg height=&quot;100%&quot; width=&quot;100%&quot; xmlns=&quot;http://www.w3.org/2000/svg&quot; xmlns:svg=&quot;http://www.w3.org/2000/svg&quot; xmlns:xlink=&quot;http://www.w3.org/1999/xlink&quot;&gt;
      &lt;!--
        Generated using the Perl SVG Module V2.50
          by Ronan Oger
      --&gt;
</pre> <h2>METHODS</h2>
<p>SVG provides both explicit and generic element constructor methods. Explicit generators are generally (with a few exceptions) named for the element they generate. If a tag method is required for a tag containing hyphens, the method name replaces the hyphen with an underscore. ie: to generate tag &lt;column-heading id=&quot;new&quot;&gt; you would use method $svg-&gt;column_heading(id=&gt;'new').</p>
<p>All element constructors take a hash of element attributes and options; element attributes such as 'id' or 'border' are passed by name, while options for the method (such as the type of an element that supports multiple alternate forms) are passed preceded by a hyphen, e.g '-type'. Both types may be freely intermixed; see the &quot;fe&quot; method and code examples throughout the documentation for more examples.</p> <h3>new (constructor)</h3>
<p>$svg = SVG-&gt;new(%attributes)</p>
<p>Creates a new SVG object. Attributes of the document SVG element be passed as an optional list of key value pairs. Additionally, SVG options (prefixed with a hyphen) may be set on a per object basis:</p>

<pre>    my $svg1 = SVG-&gt;new;
    my $svg2 = SVG-&gt;new(id =&gt; 'document_element');
    my $svg3 = SVG-&gt;new(
        -printerror =&gt; 1,
        -raiseerror =&gt; 0,
        -indent     =&gt; '  ',
        -docroot =&gt; 'svg', #default document root element (SVG specification assumes svg). Defaults to 'svg' if undefined
        -sysid      =&gt; 'abc', #optional system identifyer
        -pubid      =&gt; &quot;-//W3C//DTD SVG 1.0//EN&quot;, #public identifyer default value is &quot;-//W3C//DTD SVG 1.0//EN&quot; if undefined
        -namespace =&gt; 'mysvg',
        -inline   =&gt; 1
        id          =&gt; 'document_element',
        width       =&gt; 300,
        height      =&gt; 200,
    );
</pre>
<p><b>SVG instance represents the document and not the </b><b>&quot;&lt;svg&gt;&quot;</b><b> root element.</b></p>
<p>Default SVG options may also be set in the import list. See &quot;EXPORTS&quot; above for more on the available options.</p>
<p>Furthermore, the following options:</p>

<pre>    -version
    -encoding
    -standalone
    -namespace Defines the document or element level namespace. The order of assignment priority is element,document .
    -inline
    -identifier
    -nostub
    -dtd (standalone)
</pre>
<p>may also be set in xmlify, overriding any corresponding values set in the SVG-&gt;new declaration</p> <h3>xmlify (alias: to_xml render serialise serialize)</h3>
<pre>    $string = $svg-&gt;xmlify(%attributes);
</pre>
<p>Returns xml representation of svg document.</p>
<p><b>XML Declaration</b></p>

<pre>    Name               Default Value
    -version           '1.0'
    -encoding          'UTF-8'
    -standalone        'yes'
    -namespace         'svg'                - namespace for elements
    -inline            '0' - If '1', then this is an inline document.
    -pubid             '-//W3C//DTD SVG 1.0//EN';
    -dtd (standalone)  'http://www.w3.org/TR/2001/REC-SVG-20010904/DTD/svg10.dtd'
</pre> <h3>tag (alias: element)</h3>
<pre>    $tag = $svg-&gt;tag($name, %attributes)
</pre>
<p>Generic element generator. Creates the element named $name with the attributes specified in %attributes. This method is the basis of most of the explicit element generators.</p>

<pre>    my $tag = $svg-&gt;tag('g', transform=&gt;'rotate(-45)');
</pre> <h3>anchor</h3>
<pre>    $tag = $svg-&gt;anchor(%attributes)
</pre>
<p>Generate an anchor element. Anchors are put around objects to make them 'live' (i.e. clickable). It therefore requires a drawn object or group element as a child.</p>
<p><i>optional anchor attributes</i></p>
<p>The following attributes are expected for anchor tags (any any tags which use -href links):</p> <h3>-href required</h3> <h3>-type optional</h3> <h3>-role optional</h3> <h3>-title optional</h3> <h3>-show optional</h3> <h3>-arcrole optional</h3> <h3>-actuate optional</h3> <h3>target optional</h3>
<p>For more information on the options, refer to the w3c XLink specification at &lt;http://www.w3.org/TR/xlink/&gt;</p>
<p><b>Example:</b></p>

<pre>    # generate an anchor
    $tag = $SVG-&gt;anchor(
         -href=&gt;'http://here.com/some/simpler/SVG.SVG'
         -title =&gt; 'new window 2 example title',
         -actuate =&gt; 'onLoad',
         -show=&gt; 'embed',
    );
</pre>
<p>For more information about the options above, refer to Link section in the SVG recommendation: &lt;http://www.w3.org/TR/SVG11/linking.html#Links&gt;</p>

<pre>    # add a circle to the anchor. The circle can be clicked on.
    $tag-&gt;circle(cx =&gt; 10, cy =&gt; 10, r =&gt; 1);
    # more complex anchor with both URL and target
    $tag = $SVG-&gt;anchor(
          -href   =&gt; 'http://somewhere.org/some/other/page.html',
          target =&gt; 'new_window'
    );
    # generate an anchor
    $tag = $svg-&gt;anchor(
        -href=&gt;'http://here.com/some/simpler/svg.svg'
    );
    # add a circle to the anchor. The circle can be clicked on.
    $tag-&gt;circle(cx =&gt; 10, cy =&gt; 10, r =&gt; 1);
    # more complex anchor with both URL and target
    $tag = $svg-&gt;anchor(
          -href   =&gt; 'http://somewhere.org/some/other/page.html',
          target =&gt; 'new_window'
    );
</pre> <h3>circle</h3>
<pre>    $tag = $svg-&gt;circle(%attributes)
</pre>
<p>Draw a circle at (cx,cy) with radius r.</p>

<pre>    my $tag = $svg-&gt;circle(cx =&gt; 4, cy =&gt; 2, r =&gt; 1);
</pre> <h3>ellipse</h3>
<pre>    $tag = $svg-&gt;ellipse(%attributes)
</pre>
<p>Draw an ellipse at (cx,cy) with radii rx,ry.</p>

<pre>    use SVG;
    # create an SVG object
    my $svg= SVG-&gt;new( width =&gt; 200, height =&gt; 200);
    my $tag = $svg-&gt;ellipse(
        cx =&gt; 10,
        cy =&gt; 10,
        rx =&gt; 5,
        ry =&gt; 7,
        id =&gt; 'ellipse',
        style =&gt; {
            'stroke'         =&gt; 'red',
            'fill'           =&gt; 'green',
            'stroke-width'   =&gt; '4',
            'stroke-opacity' =&gt; '0.5',
            'fill-opacity'   =&gt; '0.2',
        }
    );
</pre>
<p>See The <b>example/ellipse.pl</b></p> <h3>rectangle (alias: rect)</h3>
<p>$tag = $svg-&gt;rectangle(%attributes)</p>
<p>Draw a rectangle at (x,y) with width 'width' and height 'height' and side radii 'rx' and 'ry'.</p>

<pre>    $tag = $svg-&gt;rectangle(
        x      =&gt; 10,
        y      =&gt; 20,
        width  =&gt; 4,
        height =&gt; 5,
        rx     =&gt; 5.2,
        ry     =&gt; 2.4,
        id     =&gt; 'rect_1'
    );
</pre> <h3>image</h3>
<pre>    $tag = $svg-&gt;image(%attributes)
</pre>
<p>Draw an image at (x,y) with width 'width' and height 'height' linked to image resource '-href'. See also &quot;use&quot;.</p>

<pre>    $tag = $svg-&gt;image(
        x       =&gt; 100,
        y       =&gt; 100,
        width   =&gt; 300,
        height  =&gt; 200,
        '-href' =&gt; &quot;image.png&quot;, #may also embed SVG, e.g. &quot;image.svg&quot;
        id      =&gt; 'image_1'
    );
</pre>
<p><b>Output:</b></p>

<pre>    &lt;image xlink:href=&quot;image.png&quot; x=&quot;100&quot; y=&quot;100&quot; width=&quot;300&quot; height=&quot;200&quot;/&gt;
</pre> <h3>use</h3>
<pre>    $tag = $svg-&gt;use(%attributes)
</pre>
<p>Retrieve the content from an entity within an SVG document and apply it at (x,y) with width 'width' and height 'height' linked to image resource '-href'.</p>

<pre>    $tag = $svg-&gt;use(
        x       =&gt; 100,
        y       =&gt; 100,
        width   =&gt; 300,
        height  =&gt; 200,
        '-href' =&gt; &quot;pic.svg#image_1&quot;,
        id      =&gt; 'image_1'
    );
</pre>
<p><b>Output:</b></p>

<pre>    &lt;use xlink:href=&quot;pic.svg#image_1&quot; x=&quot;100&quot; y=&quot;100&quot; width=&quot;300&quot; height=&quot;200&quot;/&gt;
</pre>
<p>According to the SVG specification, the 'use' element in SVG can point to a single element within an external SVG file.</p> <h3>polygon</h3>
<pre>    $tag = $svg-&gt;polygon(%attributes)
</pre>
<p>Draw an n-sided polygon with vertices at points defined by a string of the form 'x1,y1,x2,y2,x3,y3,... xy,yn'. The &quot;get_path&quot; method is provided as a convenience to generate a suitable string from coordinate data.</p>

<pre>    # a five-sided polygon
    my $xv = [0, 2, 4, 5, 1];
    my $yv = [0, 0, 2, 7, 5];
    my $points = $svg-&gt;get_path(
        x     =&gt;  $xv,
        y     =&gt;  $yv,
        -type =&gt;'polygon'
    );
    my $poly = $svg-&gt;polygon(
        %$points,
        id    =&gt; 'pgon1',
        style =&gt; \%polygon_style
    );
</pre>
<p>SEE ALSO:</p>
<p>&quot;polyline&quot;, &quot;path&quot;, &quot;get_path&quot;.</p> <h3>polyline</h3>
<pre>    $tag = $svg-&gt;polyline(%attributes)
</pre>
<p>Draw an n-point polyline with points defined by a string of the form 'x1,y1,x2,y2,x3,y3,... xy,yn'. The &quot;get_path&quot; method is provided as a convenience to generate a suitable string from coordinate data.</p>

<pre>    # a 10-pointsaw-tooth pattern
    my $xv = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9];
    my $yv = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1];
    my $points = $svg-&gt;get_path(
        x       =&gt; $xv,
        y       =&gt; $yv,
        -type   =&gt; 'polyline',
        -closed =&gt; 'true' #specify that the polyline is closed.
    );
    my $tag = $svg-&gt;polyline (
        %$points,
        id    =&gt;'pline_1',
        style =&gt; {
            'fill-opacity' =&gt; 0,
            'stroke'       =&gt; 'rgb(250,123,23)'
        }
    );
</pre> <h3>line</h3>
<pre>    $tag = $svg-&gt;line(%attributes)
</pre>
<p>Draw a straight line between two points (x1,y1) and (x2,y2).</p>

<pre>    my $tag = $svg-&gt;line(
        id =&gt; 'l1',
        x1 =&gt;  0,
        y1 =&gt; 10,
        x2 =&gt; 10,
        y2 =&gt;  0,
    );
</pre>
<p>To draw multiple connected lines, use &quot;polyline&quot;.</p> <h3>text</h3>
<pre>    $text = $svg-&gt;text(%attributes)-&gt;cdata();
    $text_path = $svg-&gt;text(-type=&gt;'path');
    $text_span = $text_path-&gt;text(-type=&gt;'span')-&gt;cdata('A');
    $text_span = $text_path-&gt;text(-type=&gt;'span')-&gt;cdata('B');
    $text_span = $text_path-&gt;text(-type=&gt;'span')-&gt;cdata('C');
</pre>
<p>Define the container for a text string to be drawn in the image.</p>
<p><b>Input:</b></p>

<pre>    -type     = path type (path | polyline | polygon)
    -type     = text element type  (path | span | normal [default])
    my $text1 = $svg-&gt;text(
        id =&gt; 'l1',
        x  =&gt; 10,
        y  =&gt; 10
    )-&gt;cdata('hello, world');
    my $text2 = $svg-&gt;text(
        id     =&gt; 'l1',
        x      =&gt; 10,
        y      =&gt; 10,
        -cdata =&gt; 'hello, world',
    );
    my $text = $svg-&gt;text(
        id    =&gt; 'tp',
        x     =&gt; 10,
        y     =&gt; 10,
        -type =&gt; path,
    )
      -&gt;text(id=&gt;'ts' -type=&gt;'span')
      -&gt;cdata('hello, world');
</pre>
<p>SEE ALSO:</p>
<p>&quot;desc&quot;, &quot;cdata&quot;.</p> <h3>title</h3>
<pre>    $tag = $svg-&gt;title(%attributes)
</pre>
<p>Generate the title of the image.</p>

<pre>    my $tag = $svg-&gt;title(id=&gt;'document-title')-&gt;cdata('This is the title');
</pre> <h3>desc</h3>
<pre>    $svg-&gt;desc(id =&gt; 'image-description')-&gt;cdata('This image shows a red circle');
</pre>
<p>Add a description element to the SVG document. The &lt;desc&gt; element provides a text-accessible description of the container or graphics element. It is primarily used for accessibility (screen readers) and is not rendered visually.</p> <h3>comment</h3>
<pre>    $svg-&gt;comment('Single comment');
    $svg-&gt;comment('Part 1', 'Part 2', 'Part 3');
</pre>
<p>Add a comment to the SVG document. Comments are rendered as standard XML comments. If multiple strings are provided, they are concatenated with spaces. Unlike the 'desc' element, comments are generally ignored by user agents and are not part of the DOM tree for accessibility.</p> <h3>pi (Processing Instruction)</h3>
<pre>    $tag = $svg-&gt;pi(@pi)
</pre>
<p>Generate a set of processing instructions</p>

<pre>    my $tag = $svg-&gt;pi('instruction one','instruction two','instruction three');
    returns:
      &lt;lt&gt;?instruction one?&lt;gt&gt;
      &lt;lt&gt;?instruction two?&lt;gt&gt;
      &lt;lt&gt;?instruction three?&lt;gt&gt;
</pre> <h3>script</h3>
<pre>    $tag = $svg-&gt;script(%attributes)
</pre>
<p>Generate a script container for dynamic (client-side) scripting using ECMAscript, Javascript or other compatible scripting language.</p>

<pre>    my $tag = $svg-&gt;script(-type=&gt;&quot;text/ecmascript&quot;);
    #or my $tag = $svg-&gt;script();
    #note that type ecmascript is not Mozilla compliant
    # populate the script tag with cdata
    # be careful to manage the javascript line ends.
    # Use qq{text} or q{text} as appropriate.
    # make sure to use the CAPITAL CDATA to poulate the script.
    $tag-&gt;CDATA(qq{
        function d() {
        //simple display function
          for(cnt = 0; cnt &lt; d.length; cnt++)
            document.write(d[cnt]);//end for loop
        document.write(&quot;&lt;BR&gt;&quot;);//write a line break
        }
    });
</pre> <h3>path</h3>
<pre>    $tag = $svg-&gt;path(%attributes)
</pre>
<p>Draw a path element. The path vertices may be provided as a parameter or calculated using the &quot;get_path&quot; method.</p>

<pre>    # a 10-pointsaw-tooth pattern drawn with a path definition
    my $xv = [0,1,2,3,4,5,6,7,8,9];
    my $yv = [0,1,0,1,0,1,0,1,0,1];
    $points = $svg-&gt;get_path(
        x =&gt; $xv,
        y =&gt; $yv,
        -type   =&gt; 'path',
        -closed =&gt; 'true'  #specify that the polyline is closed
    );
    $tag = $svg-&gt;path(
        %$points,
        id    =&gt; 'pline_1',
        style =&gt; {
            'fill-opacity' =&gt; 0,
            'fill'   =&gt; 'green',
            'stroke' =&gt; 'rgb(250,123,23)'
        }
    );
</pre>
<p>SEE ALSO: &quot;get_path&quot;.</p> <h3>get_path</h3>
<pre>    $path = $svg-&gt;get_path(%attributes)
</pre>
<p>Returns the text string of points correctly formatted to be incorporated into the multi-point SVG drawing object definitions (path, polyline, polygon)</p>
<p><b>Input:</b> attributes including:</p>

<pre>    -type     = path type (path | polyline | polygon)
    x         = reference to array of x coordinates
    y         = reference to array of y coordinates
</pre>
<p><b>Output:</b> a hash reference consisting of the following key-value pair:</p>

<pre>    points    = the appropriate points-definition string
    -type     = path|polygon|polyline
    -relative = 1 (define relative position rather than absolute position)
    -closed   = 1 (close the curve - path and polygon only)
    #generate an open path definition for a path.
    my ($points,$p);
    $points = $svg-&gt;get_path(x=&amp;gt\@x,y=&amp;gt\@y,-relative=&amp;gt1,-type=&amp;gt'path');
    #add the path to the SVG document
    my $p = $svg-&gt;path(%$path, style=&gt;\%style_definition);
    #generate an closed path definition for a a polyline.
    $points = $svg-&gt;get_path(
        x=&gt;\@x,
        y=&gt;\@y,
        -relative=&gt;1,
        -type=&gt;'polyline',
        -closed=&gt;1
    ); # generate a closed path definition for a polyline
    # add the polyline to the SVG document
    $p = $svg-&gt;polyline(%$points, id=&gt;'pline1');
</pre>
<p><b>Note:</b> The attribute returned depends on the element type: &quot;-type =&gt; 'path'&quot; returns &quot;{ d =&gt; ... }&quot;, while &quot;-type =&gt; 'polygon'&quot; and &quot;-type =&gt; 'polyline'&quot; return &quot;{ points =&gt; ... }&quot;.</p>
<p><b>Aliases:</b> get_path set_path</p> <h3>animate</h3>
<pre>    $tag = $svg-&gt;animate(%attributes)
</pre>
<p>Generate an SMIL animation tag. This is allowed within any nonempty tag. Refer to the W3C for detailed information on the subtleties of the animate SMIL commands.</p>
<p><b>Inputs:</b> -method = Transform | Motion | Color</p>

<pre>  my $an_ellipse = $svg-&gt;ellipse(
      cx     =&gt; 30,
      cy     =&gt; 150,
      rx     =&gt; 10,
      ry     =&gt; 10,
      id     =&gt; 'an_ellipse',
      stroke =&gt; 'rgb(130,220,70)',
      fill   =&gt;'rgb(30,20,50)'
  );
  $an_ellipse-&gt; animate(
      attributeName =&gt; &quot;cx&quot;,
      values        =&gt; &quot;20; 200; 20&quot;,
      dur           =&gt; &quot;10s&quot;,
      repeatDur     =&gt; 'indefinite'
  );
  $an_ellipse-&gt; animate(
      attributeName =&gt; &quot;rx&quot;,
      values        =&gt; &quot;10;30;20;100;50&quot;,
      dur           =&gt; &quot;10s&quot;,
      repeatDur     =&gt; 'indefinite',
  );
  $an_ellipse-&gt; animate(
      attributeName =&gt; &quot;ry&quot;,
      values        =&gt; &quot;30;50;10;20;70;150&quot;,
      dur           =&gt; &quot;15s&quot;,
      repeatDur     =&gt; 'indefinite',
  );
  $an_ellipse-&gt; animate(
      attributeName=&gt;&quot;rx&quot;,values=&gt;&quot;30;75;10;100;20;20;150&quot;,
      dur=&gt;&quot;20s&quot;, repeatDur=&gt;'indefinite');
  $an_ellipse-&gt; animate(
      attributeName=&gt;&quot;fill&quot;,values=&gt;&quot;red;green;blue;cyan;yellow&quot;,
      dur=&gt;&quot;5s&quot;, repeatDur=&gt;'indefinite');
  $an_ellipse-&gt; animate(
      attributeName=&gt;&quot;fill-opacity&quot;,values=&gt;&quot;0;1;0.5;0.75;1&quot;,
      dur=&gt;&quot;20s&quot;,repeatDur=&gt;'indefinite');
  $an_ellipse-&gt; animate(
      attributeName=&gt;&quot;stroke-width&quot;,values=&gt;&quot;1;3;2;10;5&quot;,
      dur=&gt;&quot;20s&quot;,repeatDur=&gt;'indefinite');
</pre> <h3>group</h3>
<pre>    $tag = $svg-&gt;group(%attributes)
</pre>
<p>Define a group of objects with common properties. Groups can have style, animation, filters, transformations, and mouse actions assigned to them.</p>

<pre>    $tag = $svg-&gt;group(
        id        =&gt; 'xvs000248',
        style     =&gt; {
            'font'      =&gt; [ qw( Arial Helvetica sans ) ],
            'font-size' =&gt; 10,
            'fill'      =&gt; 'red',
        },
        transform =&gt; 'rotate(-45)'
    );
</pre> <h3>defs</h3>
<pre>    $tag = $svg-&gt;defs(%attributes)
</pre>
<p>define a definition segment. A Defs requires children when defined using SVG.pm</p>

<pre>    $tag = $svg-&gt;defs(id  =&gt;  'def_con_one',);
</pre> <h3>style</h3>
<pre>    $svg-&gt;tag('style', %styledef);
</pre>
<p>Sets/adds style-definition for the following objects being created.</p>
<p>Style definitions apply to an object and all its children for all properties for which the value of the property is not redefined by the child.</p>

<pre>    $tag = $SVG-&gt;style(%attributes)
</pre>
<p>Generate a style container for inline or xlink:href based styling instructions</p>

<pre>    my $tag = $SVG-&gt;style(type=&gt;&quot;text/css&quot;);
    # Populate the style tag with cdata.
    # Be careful to manage the line ends.
    # Use qq{text}, where text is the script
    $tag1-&gt;CDATA(qq{
        rect     fill:red;stroke:green;
        circle   fill:red;stroke:orange;
        ellipse  fill:none;stroke:yellow;
        text     fill:black;stroke:none;
    });
    # Create a external CSS stylesheet reference
    my $tag2 = $SVG-&gt;style(type=&gt;&quot;text/css&quot;, -href=&quot;/resources/example.css&quot;);
</pre> <h3>mouseaction</h3>
<pre>    $svg-&gt;mouseaction(%attributes)
</pre>
<p>Sets/Adds mouse action definitions for tag</p> <h3>attrib</h3>
<pre>    $svg-&gt;attrib($name, $value)
</pre>
<p>Sets/adds attributes of an element.</p>
<p>Retrieve an attribute:</p>

<pre>    $svg-&gt;attrib($name);
</pre>
<p>Set a scalar attribute:</p>

<pre>    $SVG-&gt;attrib $name, $value
</pre>
<p>Set a list attribute:</p>

<pre>    $SVG-&gt;attrib $name, \@value
</pre>
<p>Set a hash attribute (i.e. style definitions):</p>

<pre>    $SVG-&gt;attrib $name, \%value
</pre>
<p>Remove an attribute:</p>

<pre>    $svg-&gt;attrib($name,undef);
</pre>
<p><b>Aliases:</b> attr attribute</p>
<p>Sets/replaces attributes for a tag.</p> <h3>cdata</h3>
<pre>    $svg-&gt;cdata($text)
</pre>
<p>Sets cdata to $text. SVG.pm allows you to set cdata for any tag. If the tag is meant to be an empty tag, SVG.pm will not complain, but the rendering agent will fail. In the SVG DTD, cdata is generally only meant for adding text or script content.</p>

<pre>    $svg-&gt;text(
        style =&gt; {
            'font'      =&gt; 'Arial',
            'font-size' =&gt; 20
        })-&gt;cdata('SVG.pm is a perl module on CPAN!');
    my $text = $svg-&gt;text( style =&gt; { 'font' =&gt; 'Arial', 'font-size' =&gt; 20 } );
    $text-&gt;cdata('SVG.pm is a perl module on CPAN!');
</pre>
<p><b>Result:</b></p>

<pre>    &lt;text style=&quot;font: Arial; font-size: 20&quot;&gt;SVG.pm is a perl module on CPAN!&lt;/text&gt;
</pre>
<p>SEE ALSO:</p>
<p>&quot;CDATA&quot;, &quot;desc&quot;, &quot;title&quot;, &quot;text&quot;, &quot;script&quot;.</p> <h3>cdata_noxmlesc</h3>
<pre>    $script = $svg-&gt;script();
    $script-&gt;cdata_noxmlesc($text);
</pre>
<p>Generates cdata content for text and similar tags which do not get xml-escaped. In othe words, does not parse the content and inserts the exact string into the cdata location.</p> <h3>CDATA</h3>
<pre>    $script = $svg-&gt;script();
    $script-&gt;CDATA($text);
</pre>
<p>Generates a &lt;![CDATA[ ... ]]&gt; tag with the contents of $text rendered exactly as supplied. SVG.pm allows you to set cdata for any tag. If the tag is meant to be an empty tag, SVG.pm will not complain, but the rendering agent will fail. In the SVG DTD, cdata is generally only meant for adding text or script content.</p>

<pre>      my $text = qq{
        var SVGDoc;
        var groups = new Array();
        var last_group;
        /*****
        *
        *   init
        *
        *   Find this SVG's document element
        *   Define members of each group by id
        *
        *****/
        function init(e) {
            SVGDoc = e.getTarget().getOwnerDocument();
            append_group(1, 4, 6); // group 0
            append_group(5, 4, 3); // group 1
            append_group(2, 3);    // group 2
        }};
        $svg-&gt;script()-&gt;CDATA($text);
</pre>
<p><b>Result:</b></p>

<pre>    E&lt;lt&gt;script E&lt;gt&gt;
      &lt;gt&gt;![CDATA[
        var SVGDoc;
        var groups = new Array();
        var last_group;
        /*****
        *
        *   init
        *
        *   Find this SVG's document element
        *   Define members of each group by id
        *
        *****/
        function init(e) {
            SVGDoc = e.getTarget().getOwnerDocument();
            append_group(1, 4, 6); // group 0
            append_group(5, 4, 3); // group 1
            append_group(2, 3);    // group 2
        }
        ]]E&lt;gt&gt;
</pre>
<p>SEE ALSO: &quot;cdata&quot;, &quot;script&quot;.</p> <h3>xmlescp and xmlescape</h3>
<pre>    $string = $svg-&gt;xmlescp($string)
    $string = $svg-&gt;xmlesc($string)
    $string = $svg-&gt;xmlescape($string)
</pre>
<p>SVG module does not xml-escape characters that are incompatible with the XML specification. <b>xmlescp</b> and <b>xmlescape</b> provides this functionality. It is a helper function which generates an XML-escaped string for reserved characters such as ampersand, open and close brackets, etcetera.</p>
<p>The behaviour of xmlesc is to apply the following transformation to the input string $s:</p>

<pre>    $s=~s/&amp;(?!#(x\w\w|\d+?);)/&amp;amp;/g;
    $s=~s/&gt;/&amp;gt;/g;
    $s=~s/&lt;/&amp;lt;/g;
    $s=~s/\&quot;/&amp;quot;/g;
    $s=~s/\'/&amp;apos;/g;
    $s=~s/([\x00-\x08\x0b\x1f])/''/eg;
    $s=~s/([\200-\377])/'&amp;#'.ord($1).';'/ge;
</pre> <h3>filter</h3>
<pre>    $tag = $svg-&gt;filter(%attributes)
</pre>
<p>Generate a filter. Filter elements contain &quot;fe&quot; filter sub-elements.</p>

<pre>    my $filter = $svg-&gt;filter(
        filterUnits=&gt;&quot;objectBoundingBox&quot;,
        x=&gt;&quot;-10%&quot;,
        y=&gt;&quot;-10%&quot;,
        width=&gt;&quot;150%&quot;,
        height=&gt;&quot;150%&quot;,
        filterUnits=&gt;'objectBoundingBox'
    );
    $filter-&gt;fe();
</pre>
<p>SEE ALSO: &quot;fe&quot;.</p> <h3>fe</h3>
<pre>    $tag = $svg-&gt;fe(-type=&gt;'type', %attributes)
</pre>
<p>Generate a filter sub-element. Must be a child of a &quot;filter&quot; element.</p>

<pre>    my $fe = $svg-&gt;fe(
        -type     =&gt; 'DiffuseLighting'  # required - element name omitting 'fe'
        id        =&gt; 'filter_1',
        style     =&gt; {
            'font'      =&gt; [ qw(Arial Helvetica sans) ],
            'font-size' =&gt; 10,
            'fill'      =&gt; 'red',
        },
        transform =&gt; 'rotate(-45)'
    );
</pre>
<p>Note that the following filter elements are currently supported: Also note that the elelemts are defined in lower case in the module, but as of version 2.441, any case combination is allowed.</p> <h3>* feBlend</h3> <h3>* feColorMatrix</h3> <h3>* feComponentTransfer</h3> <h3>* feComposite</h3> <h3>* feConvolveMatrix</h3> <h3>* feDiffuseLighting</h3> <h3>* feDisplacementMap</h3> <h3>* feDistantLight</h3> <h3>* feFlood</h3> <h3>* feFuncA</h3> <h3>* feFuncB</h3> <h3>* feFuncG</h3> <h3>* feFuncR</h3> <h3>* feGaussianBlur</h3> <h3>* feImage</h3> <h3>* feMerge</h3> <h3>* feMergeNode</h3> <h3>* feMorphology</h3> <h3>* feOffset</h3> <h3>* fePointLight</h3> <h3>* feSpecularLighting</h3> <h3>* feSpotLight</h3> <h3>* feTile</h3> <h3>* feTurbulence</h3>
<p>SEE ALSO: &quot;filter&quot;.</p> <h3>pattern</h3>
<pre>    $tag = $svg-&gt;pattern(%attributes)
</pre>
<p>Define a pattern for later reference by url.</p>

<pre>    my $pattern = $svg-&gt;pattern(
        id     =&gt; &quot;Argyle_1&quot;,
        width  =&gt; &quot;50&quot;,
        height =&gt; &quot;50&quot;,
        patternUnits        =&gt; &quot;userSpaceOnUse&quot;,
        patternContentUnits =&gt; &quot;userSpaceOnUse&quot;
    );
</pre> <h3>set</h3>
<pre>    $tag = $svg-&gt;set(%attributes)
</pre>
<p>Set a definition for an SVG object in one section, to be referenced in other sections as needed.</p>

<pre>    my $set = $svg-&gt;set(
        id     =&gt; &quot;Argyle_1&quot;,
        width  =&gt; &quot;50&quot;,
        height =&gt; &quot;50&quot;,
        patternUnits        =&gt; &quot;userSpaceOnUse&quot;,
        patternContentUnits =&gt; &quot;userSpaceOnUse&quot;
    );
</pre> <h3>stop</h3>
<pre>    $tag = $svg-&gt;stop(%attributes)
</pre>
<p>Define a stop boundary for &quot;gradient&quot;</p>

<pre>   my $pattern = $svg-&gt;stop(
       id     =&gt; &quot;Argyle_1&quot;,
       width  =&gt; &quot;50&quot;,
       height =&gt; &quot;50&quot;,
       patternUnits        =&gt; &quot;userSpaceOnUse&quot;,
       patternContentUnits =&gt; &quot;userSpaceOnUse&quot;
   );
</pre> <h3>gradient</h3>
<pre>    $tag = $svg-&gt;gradient(%attributes)
</pre>
<p>Define a color gradient. Can be of type <b>linear</b> or <b>radial</b></p>

<pre>    my $gradient = $svg-&gt;gradient(
        -type =&gt; &quot;linear&quot;,
        id    =&gt; &quot;gradient_1&quot;
    );
</pre> <h2>GENERIC ELEMENT METHODS</h2>
<p>The following elements are generically supported by SVG:</p> <h3>* altGlyph</h3> <h3>* altGlyphDef</h3> <h3>* altGlyphItem</h3> <h3>* clipPath</h3> <h3>* color-profile</h3> <h3>* cursor</h3> <h3>* definition-src</h3> <h3>* font-face-format</h3> <h3>* font-face-name</h3> <h3>* font-face-src</h3> <h3>* font-face-url</h3> <h3>* foreignObject</h3> <h3>* glyph</h3> <h3>* glyphRef</h3> <h3>* hkern</h3> <h3>* marker</h3> <h3>* mask</h3> <h3>* metadata</h3> <h3>* missing-glyph</h3> <h3>* mpath</h3> <h3>* switch</h3> <h3>* symbol</h3> <h3>* tref</h3> <h3>* view</h3> <h3>* vkern</h3>
<p>See e.g. &quot;pattern&quot; for an example of the use of these methods.</p> <h2>METHODS IMPORTED BY SVG::DOM</h2>
<p>The following SVG::DOM elements are accessible through SVG:</p> <h3>* getChildren</h3> <h3>* getFirstChild</h3> <h3>* getNextChild</h3> <h3>* getLastChild</h3> <h3>* getParent</h3> <h3>* getParentElement</h3> <h3>* getSiblings</h3> <h3>* getElementByID</h3> <h3>* getElementID</h3> <h3>* getElements</h3> <h3>* getElementName</h3> <h3>* getType</h3> <h3>* getAttributes</h3> <h3>* getAttribute</h3> <h3>* setAttributes</h3> <h3>* setAttribute</h3> <h3>* insertBefore</h3> <h3>* insertAfter</h3> <h3>* insertSiblingBefore</h3> <h3>* insertSiblingAfter</h3> <h3>* replaceChild</h3> <h3>* removeChild</h3> <h3>* cloneNode</h3> <h2>Methods</h2>
<p>SVG provides both explicit and generic element constructor methods. Explicit generators are generally (with a few exceptions) named for the element they generate. If a tag method is required for a tag containing hyphens, the method name replaces the hyphen with an underscore. ie: to generate tag &lt;column-heading id=&quot;new&quot;&gt; you would use method $svg-&gt;column_heading(id=&gt;'new').</p>
<p>All element constructors take a hash of element attributes and options; element attributes such as 'id' or 'border' are passed by name, while options for the method (such as the type of an element that supports multiple alternate forms) are passed preceded by a hyphen, e.g '-type'. Both types may be freely intermixed; see the &quot;fe&quot; method and code examples throughout the documentation for more examples.</p> <h3>new (constructor)</h3>
<p>$svg = SVG-&gt;new(%attributes)</p>
<p>Creates a new SVG object. Attributes of the document SVG element be passed as an optional list of key value pairs. Additionally, SVG options (prefixed with a hyphen) may be set on a per object basis:</p>

<pre>    my $svg1 = SVG-&gt;new;
    my $svg2 = SVG-&gt;new(id =&gt; 'document_element');
    my $svg3 = SVG-&gt;new(
        -printerror =&gt; 1,
        -raiseerror =&gt; 0,
        -indent     =&gt; '  ',
        -elsep      =&gt; &quot;\n&quot;,  # element line (vertical) separator
        -docroot    =&gt; 'svg', # default document root element (SVG specification assumes svg). Defaults to 'svg' if undefined
        -xml_xlink  =&gt; 'http://www.w3.org/1999/xlink', # required by Mozilla's embedded SVG engine
        -sysid      =&gt; 'abc', # optional system identifier
        -pubid      =&gt; &quot;-//W3C//DTD SVG 1.0//EN&quot;, # public identifier default value is &quot;-//W3C//DTD SVG 1.0//EN&quot; if undefined
        -namespace  =&gt; 'mysvg',
        -inline     =&gt; 1
        id          =&gt; 'document_element',
        width       =&gt; 300,
        height      =&gt; 200,
    );
</pre>
<p>Default SVG options may also be set in the import list. See &quot;EXPORTS&quot; above for more on the available options.</p>
<p>Furthermore, the following options:</p>

<pre>    -version
    -encoding
    -standalone
    -namespace
    -inline
    -pubid (formerly -identifier)
    -sysid (standalone)
</pre>
<p>may also be set in xmlify, overriding any corresponding values set in the SVG-&gt;new declaration</p> <h3>xmlify (alias: to_xml render serialize serialise )</h3>
<p>$string = $svg-&gt;xmlify(%attributes);</p>
<p>Returns xml representation of svg document.</p>
<p><b>XML Declaration</b></p>

<pre>    Name               Default Value
    -version           '1.0'
    -encoding          'UTF-8'
    -standalone        'yes'
    -namespace         'svg' - namespace prefix for elements.
                               Can also be used in any element method to over-ride
                               the current namespace prefix. Make sure to have
                               declared the prefix before using it.
    -inline            '0' - If '1', then this is an inline document.
    -pubid             '-//W3C//DTD SVG 1.0//EN';
    -sysid             'http://www.w3.org/TR/2001/REC-SVG-20010904/DTD/svg10.dtd'
</pre> <h3>perlify ()</h3>
<p>return the perl code which generates the SVG document as it currently exists.</p> <h3>toperl ()</h3>
<p>Alias for method <b>perlify()</b></p> <h2>AUTHOR</h2>
<p>Ronan Oger, RO IT Systemms GmbH, cpan@roitsystems.com</p> <h2>MAINTAINER</h2>
<p>Mohammad Sajid Anwar &lt;https://manwar.org/&gt;</p> <h2>CREDITS</h2>
<p>I would like to thank the following people for contributing to this module with patches, testing, suggestions, and other nice tidbits:</p>
<p>Peter Wainwright, Excellent ideas, beta-testing, writing SVG::Parser and much of SVG::DOM. Fredo, http://www.penguin.at0.net/~fredo/ - provided example code and initial feedback for early SVG.pm versions and the idea of a simplified svg generator. Adam Schneider Brial Pilpré Ian Hickson Steve Lihn Allen Day Martin Owens - SVG::DOM improvements in version 3.34</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2001- Ronan Oger</p>
<p>The modules in the SVG distribution are distributed under the same license as Perl itself. It is provided free of warranty and may be re-used freely.</p> <h2>ARTICLES</h2>
<p>SVG using Perl &lt;http://szabgab.com/svg-using-perl.html&gt;</p>
<p>SVG - Scalable Vector Graphics with Perl &lt;http://perlmaven.com/scalable-vector-graphics-with-perl&gt;</p>
<p>Combining SVG and PSGI &lt;http://perlmaven.com/combining-svg-and-psgi&gt;</p> <h2>SEE ALSO</h2>
<p>SVG::DOM, SVG::XML, SVG::Element, SVG::Parser, SVG::Extension</p>
<p>For Commercial Perl/SVG development, refer to the following sites: SVG at the W3C &lt;http://www.w3c.org/Graphics/SVG/&gt;.</p>
