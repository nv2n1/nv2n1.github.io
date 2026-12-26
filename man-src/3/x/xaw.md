---
title: "xaw(3)"
name: "xaw"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xaw/"
description: "Xaw – X Athena Widgets"
---

<p>Xaw – X Athena Widgets</p> <h2>DESCRIPTION</h2>
<p><b>Xaw</b> is a widget set based on the X Toolkit Intrinsics (Xt) Library. This release by the X.Org Foundation includes additions and modifications originally made for The XFree86 Project, Inc. This manual page describes these changes as well as some of the common interfaces between its version and the previous X Consortium release (Xaw6).</p>
<p>The bulk of the Xaw documentation is located in the API specification which may be installed in /usr/share/doc/libxaw7-dev, or found on the X.Org website.</p> <h2>ACTIONS</h2>
<p>All of the <i>Xaw</i> widgets now have the additional translations <b>call-proc, declare, get-values</b> and <b>set-values</b>. The syntax for these actions is:</p>
<p><i>action-name <b>(</b><i>boolean-expression</i><b>, </b><i>arguments</i><b>)</b></i></p>
<p><i>action-name</i> is one of <b>call-proc</b>, <b>declare</b>, <b>get-values</b> or <b>set-values</b>.</p>
<p><i>boolean-expression</i> is composed with the operators</p> <dl> 
<dt><b>|</b> (or),</dt> 
 
<dt><b>&amp;</b> (and),</dt> 
 
<dt><b>^</b> (xor), and</dt> 
 
<dt><b>~</b> (not).</dt> 

<dd>Its operands can be</dd></dl> <ul> <li>a variable name, which starts with a <i>$</i>,</li> <li>a resource name without the bindings <i>.</i> or <i>*</i>, or</li> <li>a constant name, including</li>
</ul> <ul> <li><i>mine</i> (event-&gt;xany.window == XtWindow(widget)),</li> <li><i>faked</i> (event-&gt;xany.send_event != 0),</li> <li><i>true</i> (1) and</li> <li><i>false</i> (0).</li>
</ul> <p><i>arguments</i> are self-explanatory:</p> <ul> <li>when starting with a <i>$</i> they name a variable,</li> <li>otherwise they indicate a resource name.</li>
</ul> <dl> 
<dt><b>call-proc <i>(</i><i>boolean-expression</i><i>, </i><i>procedure-name</i><i>)</i></b></dt> 
<dd>This action allows the evaluation of a boolean expression in the first parameter before calling a action procedure. The procedure is only called if the expression evaluates as true. Example: <pre><b>call-proc</b>(&quot;$inside &amp; $pressed&quot;, notify)
    </pre> </dd> 
<dt><b>declare <b>(</b><i>boolean-expression</i><b>, </b><i>variable</i><b>, </b><i>value</i><b>, ...)</b></b></dt> 
<dd>This action is used to create new variables or change their values. Any number of variable-value tuples may be specified. Example: <pre><b>declare</b>(1, $pressed, 1)
    </pre> </dd> 
<dt><b>get-values <b>(</b><i>boolean-expression</i><b>, </b><i>variable</i><b>, </b><i>value</i><b>, ...)</b></b></dt> 
<dd>This action reads a widget resource value into a variable. Any number of variable-value tuples may be specified. Example: <pre><b>get-values</b>(1, $fg, foreground, $bg, background)
    </pre> </dd> 
<dt><b>set-values <b>(</b><i>boolean-expression</i><b>, </b><i>variable</i><b>, </b><i>value</i><b>, ...)</b></b></dt> 
<dd>This action sets a widget resource to the given value, which may be a variable. Any number of variable-value tuples may be specified. Example: <pre><b>set-values</b>(1, foreground, $bg, background, $fg)
    </pre> </dd>
</dl>
<p>Here is a sample translation to make a label widget behave like a button:</p>

<pre>&lt;Map&gt;:      get-values(1, $fg, foreground, $bg, background)\n\
&lt;Btn1Down&gt;: set-values(1, foreground, yellow, background, gray30)\n\
&lt;Btn1Up&gt;:   set-values(1, foreground, $fg, background, $bg)
</pre> <h2>DISPLAY LISTS</h2>
<p>All of the <b>Xaw</b> widgets have now the additional resource <i>displayList</i>. This resource allows drawing the widget decorations using commands embedded in a resource string. The displayList resource has the syntax:</p>
<p><i>[class-name:]function-name arguments[[{;\n}]...]</i></p>
<p><i>class-name</i> is any registered set of functions to draw in the widget. Currently the only existing class is <b>xlib</b>, which provides access to the Xlib drawing primitives.</p>
<p><i>function-name</i> is the drawing or configuration function to be called, described below.</p>
<p><i>arguments</i> may be anything suitable to the displayList function being called. When the function requires a coordinate, the syntax is</p>
<dl> 
 
<dd> <pre><i>{+-}&lt;integer&gt;</i> or
<i>&lt;integer&gt;/&lt;integer&gt;</i>.
    </pre> </dd> 
 
<dd>Examples:</dd>
</dl> <pre>+0,+0      top, left
-0,-0      bottom, right
-+10,-+10  bottom+10, right+10
+0,1/2     left, vertical-center
</pre> <dl> 
<dt><b>arc-mode <i>mode</i></b></dt> 
<dd>Sets the arc mode. Accepted <i>mode</i>s are &quot;pieslice&quot; and &quot;chord&quot;, which set the arc to ArcPieSlice or ArcChord, respectively. Example: <pre><b>arc-mode</b> chord
    </pre> </dd> 
<dt><b>bg <i>color-spec</i></b></dt> 
 
<dt><b>background <i>color-spec</i></b></dt> 
<dd>Sets the background color. <i>color-spec</i> must a valid color specification. Example: <pre><b>background</b> red
    </pre> </dd> 
<dt><b>cap-style <i>style</i></b></dt> 
<dd>Sets the cap style. Accepted <i>style</i>s are &quot;notlast&quot;, &quot;butt&quot;, &quot;round&quot;, and &quot;projecting&quot;, which set the cap style to CapNotLast, CapBut, CapRound or CapProjecting, respectively. Example: <pre><b>cap-style</b> round
    </pre> </dd> 
<dt><b>clip-mask <i>pixmap-spec</i></b></dt> 
<dd>Sets the pixmap for the clip mask. Requires a pixmap parameter, as described in the <b>PIXMAPS</b> section below. Example: <pre><b>clip-mask</b> xlogo11
    </pre> </dd> 
<dt><b>clip-origin <i>x,y</i></b></dt> 
<dd>Sets the clip x and y origin. Requires two arguments, the x and y coordinates. Example: <pre><b>clip-origin</b> 10,10
    </pre> </dd> 
<dt><b>clip-rects <b>x1,y1,x2,y2 [...,xn,yn]</b></b></dt> 
 
<dt><b>clip-rectangles <b>x1,y1,x2,y2 [...,xn,yn]</b></b></dt> 
<dd>Sets a list of rectangles to the clip mask. The number of arguments must be a multiple of four. The arguments are coordinates. The parser calculates the width and height of the rectangles. Example: <pre><b>clip-rects</b> 0,0,10,20, 20,10,30,30
    </pre> </dd> 
<dt><b>coord-mode <b>mode</b></b></dt> 
<dd>Changes the coordinate mode for <i>fill-polygon</i>, <i>draw-lines</i>, and <i>draw-points</i>. Accepted parameters are &quot;modeorigin&quot; and &quot;previous&quot;, that sets the coord mode to CoordModeOrigin or CoordModePrevious, respectively. Example: <pre><b>coord-mode</b> previous
    </pre> </dd> 
<dt><b>copy-area <b>{pixmap-spec|.},dstx,dsty[,x2,y2,srcx,srcy]</b></b></dt> 
<dd>Calls XCopyArea. The character <i>.</i> means copy the window contents; pixmap-spec is as defined in the <b>PIXMAPS</b> section below. <i>X2</i> and <i>y2</i> are the coordinates of the end copy, not the width and height; if not defined, the parser calculates them. <i>src_x</i> and <i>src_y</i> default to zero. Example: <pre><b>copy-area</b> Term,10,10
    </pre> </dd> 
<dt><b>copy-plane <b>{pixmap-spec|.},dstx,dsty[,x2,y2,srcx,srcy,plane]</b></b></dt> 
<dd>Calls XCopyPlane. The character <i>.</i> means copy the window contents; pixmap-spec is as defined in the <b>PIXMAPS</b> section below. <i>X2</i> and <i>y2</i> are the coordinates of the end copy, not the width and height; if not defined, the parser calculates them. <i>src_x</i> and <i>src_y</i> default to zero. <i>Plane</i> defaults to one. Example: <pre><b>copy-plane</b> star,10,10
    </pre> </dd> 
<dt><b>dashes <b>i1[...,in]</b></b></dt> 
<dd>Sets the dashes for line drawing. Accepts up to 127 arguments. Example: <pre><b>dashes</b> 3,7 9,10
    </pre> </dd> 
<dt><b>draw-arc <b>x1,y1,x2,y2[,start-angle,end-angle]</b></b></dt> 
<dd>Draws an arc. The four first arguments are the rectangle enclosing the arc. The two remaining arguments, if specified, are the start and end angle, in degrees. Example: <pre><b>draw-arc</b> +0,+0,-1,-1,0,90
    </pre> </dd> 
<dt><b>draw-rect <b>x1,y1,x2,y2</b></b></dt> 
 
<dt><b>draw-rectangle <b>x1,y1,x2,y2</b></b></dt> 
<dd>Draws a rectangle. Requires four arguments, which are the start and end coordinate pairs. Example: <pre><b>draw-rect</b> +1,+1,-5,-5
    </pre> </dd> 
<dt><b>draw-string <b>x,y,&quot;string&quot;</b></b></dt> 
<dd>Draws a text string. Requires three arguments, a x coordinate, a y coordinate, and a string. Strings that have white space can be quoted with the <i>&quot;</i> character; the backslash character <i>\</i> can also be used, but it will be necessary escape it twice. Example: <pre><b>draw-string</b> 10,10, &quot;Hello world!&quot;<b></b>
    </pre> </dd> 
<dt><b>exposures <b>boolean</b></b></dt> 
<dd>Sets graphics exposures in the GC. Allowed parameters are a integer or the strings &quot;true&quot;, &quot;false&quot;, &quot;on&quot; and &quot;off&quot;. Example: <pre><b>exposures</b> true
    </pre> </dd> 
<dt><b>fill-arc <b>x1,y1,x2,y2[,start-angle,end-angle]</b></b></dt> 
<dd>Like <i>draw-arc</i>, but fills the contents of the arc with the currently selected foreground. Example: <pre><b>fill-arc</b> +0,+0,-1,-1,0,180
    </pre> </dd> 
<dt><b>fill-poly <b>x1,y1 [...,xn,yn]</b></b></dt> 
 
<dt><b>fill-polygon <b>x1,y1 [...,xn,yn]</b></b></dt> 
<dd>Like <i>draw-lines</i>, but fills the enclosed polygon and joins the first and last point, if they are not at the same position. Example: <pre><b>fill-poly</b> +0,+10, +10,+20, +30,+0
    </pre> </dd> 
<dt><b>fill-rect <b>x1,y1,x2,y2</b></b></dt> 
 
<dt><b>fill-rectangle <b>x1,y1,x2,y2</b></b></dt> 
<dd>Like <i>draw-rect</i>, but fills the contents of the rectangle with the selected foreground color. Example: <pre><b>fill-rect</b> +10,+10,-20,-20
    </pre> </dd> 
<dt><b>fill-rule <b>rule</b></b></dt> 
<dd>Sets the fill rule. Accepted parameters are &quot;evenodd&quot; and &quot;winding&quot;, which set the fill rule to EvenOddRule or WindingRule, respectively. Example: <pre><b>fill-rule</b> winding
    </pre> </dd> 
<dt><b>fill-style <b>style</b></b></dt> 
<dd>Sets the fill style. Allowed parameters are &quot;solid&quot;, &quot;tiled&quot;, &quot;stippled&quot; and &quot;opaquestippled&quot;, which set the fill style to FillSolid, FillTiled, FillStippled or FillOpaqueStippled, respectively. Example: <pre><b>fill-style</b> tiled
    </pre> </dd> 
<dt><b>font <b>font-spec</b></b></dt> 
<dd>Sets the font for text functions. Example: <pre><b>font</b> -*-*-*-R-*-*-*-120-*-*-*-*-ISO8859-1
    </pre> </dd> 
<dt><b>fg <b>color-spec</b></b></dt> 
 
<dt><b>foreground <b>color-spec</b></b></dt> 
<dd>Like <i>background</i>, but sets the current foreground color. Example: <pre><b>foreground</b> blue
    </pre> </dd> 
<dt><b>mask</b></dt> 
<dd>This command is useful when you want to draw only in the region that really needs to be repainted. It requires no arguments.</dd> 
<dt><b>function <b>function-spec</b></b></dt> 
<dd>Sets the specific GC function. Allowed parameters are &quot;set&quot;, &quot;clear&quot;, &quot;and&quot;, &quot;andreverse&quot;, &quot;copy&quot;, &quot;andinverted&quot;, &quot;noop&quot;, &quot;xor&quot;, &quot;or&quot;, &quot;nor&quot;, &quot;equiv&quot;, &quot;invert&quot;, &quot;orreverse&quot;, &quot;copyinverted&quot; and &quot;nand&quot;, which set the function to GXset, GXclear, GXand, GXandReverse, GXcopy, GXandInverted, GXnoop, GXxor, GXor, GXnor, GXequiv, GXinvert, GXorReverse, GXcopyInverted or GXnand, respectively. Example: <pre><b>function</b> xor
    </pre> </dd> 
<dt><b>join-style <b>style</b></b></dt> 
<dd>Sets the join style. Allowed parameters are &quot;miter&quot;, &quot;round&quot; and &quot;bevel&quot;, which set the join style to JoinMiter, JoinRound and JoinBevel, respectively. Example: <pre><b>join-style</b> round
    </pre> </dd> 
<dt><b>image <b>{pixmap-spec},xs,ys,[xe,ye]</b></b></dt> 
<dd>This function is implemented as a way to quickly compose complex decorations in widgets. <i>Pixmap-spec</i> is as defined in the <b>PIXMAPS</b> section below. <i>xs</i> and <i>ys</i> are the coordinates from where to start copying the pixmap; <i>xe</i> and <i>ye</i> are optional (they default to xs + pixmap.width and ys + pixmap.height, respectively). If the pixmap has a mask, the copy is masked accordingly. Example: <pre><b>image</b> pixmap.xpm,0,0,20,20
    </pre> </dd> 
<dt><b>line <b>x1,y1,x2,y2</b></b></dt> 
 
<dt><b>draw-line <b>x1,y1,x2,y2</b></b></dt> 
<dd>Draws a line with the current foreground color. Requires four arguments, the starting and ending coordinate pairs. Example: <pre><b>line</b> +0,+0, -1,-1
    </pre> </dd> 
<dt><b>line-width <b>integer</b></b></dt> 
<dd>Selects a line width for drawing. Example: <pre><b>line-width</b> 2
    </pre> </dd> 
<dt><b>line-style <b>style</b></b></dt> 
<dd>Sets the line style. Accepted parameters are &quot;solid&quot;, &quot;onoffdash&quot; and &quot;doubledash&quot;, which set the line style to LineSolid, LineOnOffDash or LineDoubleDash, respectively. Example: <pre><b>line-style</b> onoffdash
    </pre> </dd> 
<dt><b>lines <b>x1,y1,x2,y2 [...,xn,yn]</b></b></dt> 
 
<dt><b>draw-lines <b>x1,y1,x2,y2 [...,xn,yn]</b></b></dt> 
<dd>Draws a list of lines. Any number of argument pairs may be supplied. Example: <pre><b>lines</b> +0,-1, -1,-1, -1,+0
    </pre> </dd> 
<dt><b>paint-string <b>x,y,&quot;string&quot;</b></b></dt> 
<dd>Identical to draw-string, but also uses the background color. Example: <pre><b>paint-string</b> 10,20, &quot;Sample text&quot;<b></b>
    </pre> </dd> 
<dt><b>point <b>x,y</b></b></dt> 
 
<dt><b>draw-point <b>x,y</b></b></dt> 
<dd>Draws a point. Requires two arguments, a coordinate pair. Example: <pre><b>point</b> +10,+10
    </pre> </dd> 
<dt><b>plane-mask <b>integer</b></b></dt> 
<dd>Sets the plane mask. Requires an integer parameter. Example: <pre><b>plane-mask</b> -1
    </pre> </dd> 
<dt><b>points <b>x1,y1 [...,xn,yn]</b></b></dt> 
 
<dt><b>draw-points <b>x1,y1 [...,xn,yn]</b></b></dt> 
<dd>Draws a list of points at the specified coordinates. Example: <pre><b>points</b> +1,+2, +1,+4, +1,+6
    </pre> </dd> 
<dt><b>segments <b>x1,y1,x2,y2 [...,xn,yn]</b></b></dt> 
 
<dt><b>draw-segments <b>x1,y1,x2,y2 [...,xn,yn]</b></b></dt> 
<dd>Draws a list of segment lines. The number of parameters must be multiple of 4. Example: <pre><b>segments</b> +1,+2,+1,-3, +2,-2,-3,-2
    </pre> </dd> 
<dt><b>shape-mode <b>mode</b></b></dt> 
<dd>Sets the shape mode used in <i>fill-polygon</i>. Accepted parameters are &quot;complex&quot;, &quot;convex&quot; or &quot;nonconvex&quot;, which set the shape mode to Complex, Convex or Nonconvex, accordingly. Example: <pre><b>shape-mode</b> convex
    </pre> </dd> 
<dt><b>stipple <b>pixmap-spec</b></b></dt> 
<dd>Sets the pixmap for a stipple. Requires a pixmap parameter, as described in the <b>PIXMAPS</b> section below. Example: <pre><b>stipple</b> plaid
    </pre> </dd> 
<dt><b>subwindow-mode <b>mode</b></b></dt> 
<dd>Sets the subwindow mode in the GC. Accepted parameters are &quot;includeinferiors&quot; and &quot;clipbychildren&quot;, which set the subwindow mode to IncludeInferiors or ClipByChildren, respectively. Example: <pre><b>subwindow-mode</b> includeinferiors
    </pre> </dd> 
<dt><b>tile <b>pixmap-spec</b></b></dt> 
<dd>Sets the pixmap for a tile. Requires a pixmap parameter, as described in the <b>PIXMAPS</b> section below. Example: <pre><b>tile</b> xlogo11?foreground=red&amp;background=gray80
    </pre> </dd> 
<dt><b>ts-origin <b>x,y</b></b></dt> 
<dd>Sets the tile stipple x and y origin. Requires two arguments, a x and y coordinate. Example: <pre><b>ts-origin</b> 10,10
    </pre> </dd> 
<dt><b>umask</b></dt> 
<dd>Disables the GC mask, if it has been set with the command <i>mask</i>. Requires no arguments.</dd>
</dl>
<p>Example for drawing a shadow effect in a widget:</p>

<pre><b>foreground</b> gray30;\
<b>draw-lines</b> +1,-1,-1,-1,-1,+1;\
<b>foreground</b> gray85;\
<b>draw-lines</b> -1,+0,+0,+0,+0,-1
</pre> <h2>PIXMAPS</h2>
<p>A String to Pixmap converter has been added to <b>Xaw</b>. This converter is meant to be extended, and has enough abstraction to allow loading several image formats. It uses a format that resembles a <i>URL</i>, with the syntax:</p>
<p><i>[type:]name[?arg=val[{&amp;}...]]</i></p>
<dl> 
<dt><i>type</i></dt> 
<dd>can be one of <i>bitmap</i>, <i>gradient</i> or <i>xpm</i>.</dd> 
<dt><i>name</i></dt> 
<dd>may be a file name, or, in the case of type <i>gradient</i>, may be either <i>vertical</i> or <i>horizontal</i>.</dd> 
<dt><i>arg=val</i></dt> 
<dd>is a list of arguments to the converter.</dd>
<dd>An argument list is preceded by a question mark, and multiple arguments are separated by ampersands.</dd> 
 
<dd>The most common arguments are <i>foreground</i> and <i>background</i>.</dd> 
 
<dd>Gradients also support the arguments <i>start</i> and <i>end</i> (colors with which to start and end the gradient), the <i>steps</i> argument (to allow using fewer colors), and the <i>dimension</i> argument (to specify the size of the gradient).</dd> 
 
<dd>The <i>xpm</i> converter understands the <i>closeness</i> argument, which aids in using fewer colors (useful if you have a limited colormap).</dd></dl> <h2>TEXT WIDGET</h2>
<p>Most of the changes to this version of the Xaw library were done in the TextWidget, TextSrcObject, TextSinkObject and related files.</p>
<p>A couple of highly visible changes in the Text widget are due to many bugs in the Xaw6 implementation involving scrollbars and auto-resizing. Scrollbars being added or removed caused several problems in keeping the text cursor visible, and in Xaw6 it was very easy to have a widget thinking the cursor was visible, when it was not. Also, permitting automatic resizing of the widget to a larger geometry created other problems, making it difficult to have a consistent layout in the application, and, if the window manager did not interfere, windows larger than the screen could result. Therefore, some functionality involving scrollbars and auto-resizing has been disabled; see the section on new and modified Text widget resources below.</p>
<p>The Text widget's default key bindings were originally based on the Emacs text editor. In this release, even more operations familiar to Emacs users have been added. New text actions include:</p>
<dl> 
<dt><b>indent</b></dt> 
<dd>Indents text blocks. Not bound by default. The Text widget also does not attempt to perform auto-indentation of its source object by default.</dd> 
<dt><b>keyboard-reset</b></dt> 
<dd>Resets the keyboard state. Reverts the action multiplier to 1, and if undo is enabled, toggles between undo and redo. Bound by default to <i>Control&lt;Key&gt;G</i>.</dd> 
<dt><b>kill-ring-yank</b></dt> 
<dd>In this version of Xaw, text killed in any text field is kept in memory, allowing cut and paste operations internally to the program between text fields. Bound by default to <i>Meta&lt;Key&gt;Y</i>.</dd> 
<dt><b>numeric</b></dt> 
<dd>Listed here only for purposes of documentation. Called by default when one of the characters <i>1, 2, 3, 4, 5, 6, 7, 8, 9, 0,</i> or <i>-</i> is typed, allowing composition of the multiplication number of text actions.</dd> 
<dt><b>set-keyboard-focus</b></dt> 
<dd>Sets the input focus of the top level widget to the text field. Not enabled by default, but bound to the <i>&lt;Btn1Down&gt;</i> event.</dd> 
<dt><b>toggle-overwrite</b></dt> 
<dd>Toggles overwrite mode. In overwrite mode, any text inserted in a text field will replace existing text. Bound by default to <i>&lt;Key&gt;Insert</i>.</dd> 
<dt><b>undo</b></dt> 
<dd>Sets the <i>enableUndo</i> resource of the textSrcObject. Not enabled by default, but bound to <i>Control&lt;Key&gt;_</i>.</dd>
</dl>
<p>New and modified Text widget resources include:</p>
<dl> 
<dt><b>justify (<i>Class</i><b> Justify)</b></b></dt> 
<dd>Sets the text justification. Can be one of <i>left, right, center</i>, or <i>full</i>. Only enabled when the <i>autoFill</i> resource is set, and the resources <i>leftColumn</i> and <i>rightColumn</i> are correctly set.</dd> 
<dt><b>leftColumn (<i>Class</i><b> Column)</b></b></dt> 
<dd>Specifies the left column at which to break text. Text lines started with an alphanumeric character will automatically start at this column.</dd> 
<dt><b>positionCallback (<b>Class</b><b> Callback)</b></b></dt> 
<dd>Allows installation of a callback to be called every time the cursor is moved, and/or the file changes its size. The callback is called with a pointer to a structure containing the following data:</dd>
</dl> 
<pre>typedef struct {
    int line_number;
    int column_number;
    XawTextPosition insert_position;
    XawTextPosition last_position;
    Boolean overwrite_mode;
} XawTextPositionInfo;
</pre> <dl> 
 
<dd>This callback is intended to help programmers write text editors based on the Xaw widget set.</dd>
</dl>
<dl> 
<dt><b>resize (<b>Class</b><b> Resize)</b></b></dt> 
<dd>No longer supported, but recognized for backward compatibility with resource specifications written for the Xaw6 Text widget.</dd> 
<dt><b>rightColumn (<b>Class</b><b> Column)</b></b></dt> 
<dd>Specifies the right column at which to break text. Text lines started with an alphanumeric character will automatically end at this column.</dd> 
<dt><b>scrollHorizontal (<b>Class</b><b> Scroll)</b></b></dt> 
 
<dt><b>scrollVertical (<b>Class</b><b> Scroll)</b></b></dt> 
<dd>These resources control the placement of scrollbars on the left and bottom edges of the Text widget. They accept the values <i>XawtextScrollAlways</i> and <i>XawtextScrollNever</i>. A converter is registered for this resource that will convert the following strings: <i>always</i> and <i>never</i>. The value <i>XawtextScrollWhenNeeded</i> (and <i>whenNeeded</i>, recognized by the converter), is accepted for backwards compatibility with resource specifications written for the Xaw6 Text widget, but ignored (effectively treated as <i>XawtextScrollNever</i>).</dd>
</dl> <h2>TEXT SOURCE OBJECT</h2>
<p>The textSrcObject allows display of its contents to more than one window, and also stores undo information. The new resources for the textSrcObject are:</p>
<dl> 
<dt><b>callback (<i>Class</i><b> Callback)</b></b></dt> 
<dd>Previous versions of Xaw had this resource in subclasses of the TextSource object. This was changed to make it possible to tell the callback the state of the text when undo is enabled.</dd> 
<dt><b>enableUndo (<b>Class</b><b> Undo)</b></b></dt> 
<dd>A boolean resource that enables or disables the undo function. The default value is False.</dd> 
<dt><b>sourceChanged (<b>Class</b><b> Changed)</b></b></dt> 
<dd>Like the callback resource, this resource was previously in subclasses of the TextSource object. It is now in the textSrcObject to control the changed/unchanged state when undo is enabled.</dd>
</dl> <h2>TEXT SINK OBJECT</h2>
<p>The textSinkObject subclasses asciiSinkObject and multiSinkObject have been changed slightly to use a new cursor shape (no longer a caret at the baseline) that indicates the input focus of the text widget, and allow specification of the cursor color. The new resource is:</p>
<dl> 
<dt><b>cursorColor (<b>Class</b><b> Color)</b></b></dt> 
<dd>Sets the cursor color of the text. This color is also used to draw selected text.</dd>
</dl> <h2>SIMPLE MENU WIDGET</h2>
<p>The simpleMenuWidget algorithm to lay out menu entries has been changed to enable multiple columns when a single column does not fit on the screen. It was also modified to enable submenus.</p> <h2>SME BSB OBJECT</h2>
<p>A new resource has been added to the smeBSBObject to allow binding submenus to it. The new resource is:</p>
<dl> 
<dt><b>menuName (<b>Class</b><b> MenuName)</b></b></dt> 
<dd>Specifies the name of the popup widget to be popped up when the pointer is over the menu entry, or NULL. Note that the named menu must be a child of the popup parent of the smeBSBObject.</dd>
</dl> <h2>AUTHORS</h2>
<p>The original X Consortium version of the Athena Widget Set and its documentation were the work of many people, including Chris D. Peterson, Ralph Swick, Mark Ackerman, Donna Converse, Jim Fulton, Loretta Guarino-Reid, Charles Haynes, Rich Hyde, Mary Larson, Joel McCormack, Ron Newman, Jeanne Rich, Terry Weissman, Mike Gancarz, Phil Karlton, Kathleen Langone, Ram Rao, Smokey Wallace, Al Mento, and Jean Diaz.</p>
<p>The additions and modifications to <i>Xaw</i> which were originally made for XFree86 were written by Paulo César Pereira de Andrade.</p> <h2>SEE ALSO</h2>
<p><i>Athena Widget Set - C Language Interface</i></p>
