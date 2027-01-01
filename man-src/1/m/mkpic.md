---
title: "mkpic(1)"
name: "mkpic"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkpic/"
description: "mkpic – interface for making pictures with mfpic"
---

<p>mkpic – interface for making pictures with mfpic</p>
 <h2>Synopsis</h2>
<pre><code>mkpic [options] [picfile]</code></pre><h2>Options</h2>
<p><b>-c,--clean</b></p>
<p>remove all but the input file and die</p><p><b>-p,--pdfsample</b></p><p>create pdf file with sample images</p><p><b>-f,--font=&lt;font command&gt;</b></p><p>set default font for labels</p><p><b>--[no]box</b></p><p>produce framed boxes</p><p><b>-V,--version</b></p><p>report version number and die</p><p><b>-h,--help</b></p><p>display help info and die</p><p><b>--[no]debug</b></p><p>display debugging information</p><p><b>-l,--log=&lt;logfile&gt;</b></p><p>file for warning messages</p>
<p>Without an input file, the DATA section is used.</p>
 <h2>Command overview</h2>
<p><b>begin</b></p> <p><b>name xl yl xmin ymin xmax ymax xlabel ylabel</b></p>
<p><b>end</b> <b>stop</b> <b>var=value</b> <b>#</b></p><p><b>comment</b></p>
<p><b><b>arccst</b></b></p><p><b>xcenter ycenter xstart ystart theta</b></p>
<p><b>arcset</b></p><p><b>xstart ystart xend yend theta</b></p>
<p><b>arccrtt</b></p><p><b>xcenter ycenter radius theta1 theta2</b></p>
<p><b>arc3</b></p><p><b>x1 y1 x2 y2 x3 y3</b></p>
<p><b><b>xmark</b></b></p><p><b>[label1] x1 [label2] x2 ...</b></p>
<p><b>Xmark</b></p><p><b>[label1] x1 [label2] x2 ...</b></p>
<p><b>ymark</b></p><p><b>[label1] y1 [label2] y2 ...</b></p>
<p><b>Ymark</b></p><p><b>[label1] y1 [label2] y2 ...</b></p>
<p><b><b>xdrop</b></b></p><p><b>x y</b></p>
<p><b>ydrop</b></p><p><b>x y</b></p>
<p><b>xydrop</b></p><p><b>x y</b></p>
<p><b><b>arrow</b></b></p><p><b>x1 y1 x2 y2 label</b></p>
<p><b>label</b></p><p><b>YX x y label</b></p>
<p><b>xlabels</b></p><p><b>YX x y dx label ...</b></p>
<p><b>ylabels</b></p><p><b>YX x y dy label ...</b></p>
<p><b><b>point</b></b></p><p><b>x1 y1 x2 y2 ...</b></p>
<p><b>dpoint</b></p><p><b>x1 y1 dx1 dy1 ...</b></p>
<p><b>lines</b></p><p><b>x1 y1 x2 y2 ...</b></p>
<p><b>dlines</b></p><p><b>x1 y1 dx1 dy1 ...</b></p>
<p><b>curve</b></p><p><b>x1 y1 x2 y2 ...</b></p>
<p><b>dcurve</b></p><p><b>x1 y1 dx1 dy1 ...</b></p>
<p><b><b>rect</b></b></p><p><b>x1 y1 x2 y2</b></p>
<p><b>drect</b></p><p><b>x y dx dy</b></p>
<p><b>dcrect</b></p><p><b>x y dx dy</b></p>
<p><b>crect</b></p><p><b>x1 y1 x2 y2</b></p>
<p><b>arect</b></p><p><b>xc yc width height theta</b></p>
<p><b>bar</b></p><p><b>x xdev height</b></p>
<p><b><b>func</b></b></p><p><b>xmin xmax step expression-in-x</b></p>
<p><b><b>grid</b></b></p><p><b>dx dy xgap ygap</b></p>
<p><b>hatch</b></p><p><b>bhat</b></p><p><b>ehat</b></p>  <h2>Description</h2>
<p>mkpic provides an easy interface for making small pictures with mfpic. To this end an input file has to be created consisting of commands, one per line, with space separated parameters (or you modify the DATA section of the mkpic script, which is used if you run it without an input file). For an extensive description see the files mkpicdoc.tex and mkpicdoc.pdf, which are part of the distribution.</p>
<p>mkpic produces two files. Assuming an input file named picfile defaulting to mkpic these are:</p>
<p><b>picfile.mac</b></p>
<p>a macro file which will contain TeX commands for every picture</p><p><b>picfile.sty</b></p><p>a style file for latex, defining the same TeX commands for every picture.</p>
<p>With the --pdfsample option, two other files are produced:</p>
<p><b>picfile.pdf</b></p>
<p>a PDF file containing all pictures. This lets you easily check the results of your designs.</p>
<p><b>picfile.tex</b></p>
<p>the TeX source used for creating this PDF file.</p>
<p>In LaTeX, you have to include \usepackage{picfile} and to include commands like \Fig<i>name</i> in your source, where <i>name</i> is the name you gave one of your pictures in an mkpic begin command.</p>
<p>In TeX and ConTeXt, you have to \input␣picfile.mac and to include commands like \Fig<i>name</i> in your source, where <i>name</i> is the name you gave one of your pictures in an mkpic begin command.</p>
<p>In TeX, you must use the \bye command (<i>not</i> \end to finish your TeX source</p>
<p>See the RUNNING section for how to run mkpic and TeX, LaTeX, or ConTeXt.</p>
 <h2>Commands</h2>
<p>The source is set up so that it is easy to add your own commands, Currently the following commands have been implemented (the arguments are not listed here; for those, refer to the SYNOPSIS section):</p>
<p><b>begin, end</b></p>
<p>Every picture begins with the begin command and ends with the end command. The begin command defines a name for the picture and defines a tex command with that name, prefixed with 'Fig'. The resulting command is written to a .mac file. Thus the command</p> <p><b>begin aa ...</b></p>
 <p>starts writing \def\Figaa{...} to the .mac file, and the picture can be reproduced in a TeX document by importing the .mac file and using the \Figaa command.</p>
<p>xl and yl are the lengths of the x- and y-axes. xlabel and ylabel are the label that are placed at the ends of those axes. Use a space to suppress labeling, or &quot;-&quot; to suppress drawing the axes at all.</p><p><b><b>stop</b></b></p><p>stops further reading of the input. Useful if you have many pictures, but want to see only the first few for testing purposes.</p><p><b><b>var=value</b></b></p><p>sets the variable var to value. This variable, or an expression containing it, can be used instead of any numerical parameter. Variable names may contain lower and uppercase letters, digits or underscores, with the restriction that they must start with a letter and may not end in an underscore.</p><p><b><b>#</b></b></p> <p>denotes a comment</p><p><b><b>xmark, ymark, Xmark, Ymark</b></b></p><p>These commands place one or more labels along the x- or y-axes, either below (xmark and ymark) or above (Xmark and Ymark) the axis.</p>
<p>For the [xXyY]mark commands a parameter containing any character other than [-.0-9] is interpreted as the label (this implies that you cannot use expressions here!) to be placed and its position is expected in the next parameter. If a parameter is just a number, it is placed at that x-position. If you want a number to be interpreted as a label, put it in braces: {1950}.</p><p><b><b>arccst</b></b></p><p>(Mnemonic: center start theta.) Draws an arc with its center in xcenter,ycenter, starting in xstart,ystart and with an arc length of theta degrees.</p><p><b><b>arcset</b></b></p><p>(Mnemonic: start end theta.) Draws an arc starting in xstart,ystartend ending in xend,yend and with an arc length of theta degrees.</p><p><b><b>arccrtt</b></b></p><p>(Mnemonic: center radius theta1 theta2.) Draws an arc with its center in xcenter,ycenter, a radius radius starting at theta1 degrees and ending at theta2 degrees.</p><p><b><b>arc3</b></b></p><p>(Mnemonic: 3 points.) Draws an arc starting at (x1,y1), through (x2,y2) and ending in (x3,y3).</p><p><b><b>xdrop, ydrop, xydrop</b></b></p><p>These commands draw dotted arrows perpendicularly to the x-axis, the y-axis and both axes, respectively, ending on the axes with the arrow head.</p><p><b><b>arrow</b></b></p><p>draws an arrow from (x1,y1) to (x2,y2) labeled on its tail with label</p><p><b><b>label</b></b></p><p>draws a label at (x,y). YX tells how it will be adjusted: for Y=t,b,c (x,y) will be, in the y-direction, on top, bottom or center of the label respectively, for X=l,r,c it will be, in the x-direction, left, right or center adjusted on (x,y). Thus</p> <p><b>label tl 0 0 Hello World!</b></p>
 <p>will draw the string &quot;Hello World&quot; with its lower left corner at (0,0)</p><p><b><b>xlabels</b></b></p><p>draws many labels, starting at (x,y), and incrementing x with dx after every label. YX: see label. Labels may not contain spaces; if you need spaces, use - instead.</p><p><b><b>ylabels</b></b></p><p>Same as xlabels, but incrementing y with dy instead.</p><p><b><b>point</b></b></p><p>draws points (dots) at (x1,y1), (x2,y2) et cetera.</p><p><b><b>dpoint</b></b></p><p>draws points (dots) starting at (x1,y1) and then moving by (dx1,dy1), (dx2,dy2) et cetera.</p><p><b><b>lines</b></b></p> <p>draws line segments from (x1,y1) to (x2,y2), (x3,y3) et cetera.</p><p><b><b>dlines</b></b></p><p>draws line segments starting at (x1,y1) and then moving by (dx1,dy1), (dx2,dy2) et cetera.</p><p><b><b>curve</b></b></p><p>draws a bezier curve from (x1,y1) to (x2,y2), (x3,y3) et cetera.</p><p><b><b>dcurve</b></b></p><p>draws a bezier curve starting at (x1,y1) and then moving by (dx1,dy1), (dx2,dy2) et cetera.</p><p><b><b>rect</b></b></p><p>draws a rectangle with diagonal points at (x1,y1) and (x2,y2).</p><p><b><b>drect</b></b></p><p>draws a rectangle with diagonal points at (x,y) and (x+dx,y+dy).</p><p><b><b>crect</b></b></p><p>clears a rectangle with diagonal points at (x1,y1) and (x2,y2).</p><p><b><b>dcrect</b></b></p><p>clears a rectangle with diagonal points at (x,y) and (x+dx,y+dy).</p><p><b><b>arect</b></b></p><p>draws a rectangle with a widdh width and a height height; the middle of the bottom is at (xc,yc) and the centerline through (xc,yc) makes an angle theta with the x-axis.</p><p><b><b>bar</b></b></p><p>draws a equivalent with rect␣x-xdev␣0␣x+xdev␣height</p><p><b><b>func</b></b></p><p>draws the function given by expression-in-x between xmin and xmax, stepping with step units in the x-direction. Note that the expression-in-x will be evaluated by Metafont, so you will have to use metafont syntax.</p><p><b><b>grid</b></b></p><p>draw dotted grid lines at distances dx and dy in the x- and y directions; the gaps between the dots are set to xgap an ygap respectively. For an esthetic appearance, be sure to use integer dx/xgap and dy/ygap ratios.</p><p><b><b>hatch</b></b></p><p>hatch the closed curve that follows.</p><p><b><b>bhat</b></b></p><p>starts a path that will eventually be closed, and then hatched.</p><p><b><b>ehat</b></b></p><p>ends a path started with bhat, closes it and then hatches it.</p><p><b><b>anything else</b></b></p><p>will be inserted as is in the macro file, and therefore should be a valid mfpic statement. You use this when you need such a statement only once, or a few times and therefore see no need to define a proper command for it.</p>
 <h2>Running mkpic/TeX</h2>
<p>The effect of running mkpic picfile</p>
<p>is the creation of picfile.mac, which you can \input into a TeX or ConTeXt source, and picfile.sty which can be input into a LaTeX source using the \usepackage command.</p>
<p>After running TeX (or LaTeX or ConTeXt), you will find a file picfile.mf and you will have to run Metafont on it, which (assuming you configured TeX for 600 dpi) produces picfile.600gf. This file will have to be converted to a pk file with gftopk. Finally, you need to run TeX, normally at least twice, again. So for pdfLaTeX the sequence is:</p>
<p>mkpic picfile pdflatex file.tex mf picfile gftopk picfile.600gf pdflatex file pdflatex file</p>
 <h2>Bug</h2>
<p>Currently only up to 256 pictures can be generated. In the future this problem will probably be solved by introducing more than one font and generating tex-command names that have the font name in front.</p>
 <h2>Author</h2>
<p>Wybo Dekker (wybodekker@me.com)</p>
 <h2>Copyright</h2>
<p>Released under the GNU General Public License (www.gnu.org<i>copyleft</i>gpl.html)</p>
