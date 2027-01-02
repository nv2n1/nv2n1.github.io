---
title: "comdraw(1)"
name: "comdraw"
section: "1"
letter: "c"
url: "/docs/linux/man/1-comdraw/"
description: "comdraw – drawtool with distributed command interpreter"
---

<p>comdraw – drawtool with distributed command interpreter</p> <h2>SYNOPSIS</h2>
<pre><code>comdraw [-port n] [-import n] ['X-params'] [file]</code></pre><h2>DESCRIPTION</h2>
<p>comdraw is a drawing editor with integrated command interpreter the user can interact with via stdin and stdout (or via telnet if ACE is built in). The command syntax is a semi-colon separated list of commands with arbitrary number of parameters enclosed in parenthesis, with support for optional parameters and keyword arguments, i.e:</p>
<p> <br/> command1(arg1 arg2 arg3 :key1 val1 :key2 val2); <br/> command2(arg1 arg2 arg3 :key1 val1 :key2 val2)</p>
<p>The literals and operators of C are all supported except for the syntax of the conditional operator &quot;?:&quot;. See the comterp documentation for more details.</p>
<p>All arguments to commands documented below are integers unless indicated by a suffix of str (which are strings embedded in quotes) or flt (which are conventional floating point numbers). &quot;compview&quot; is a graphical object assigned to an interpreter variable.</p>
 <h2>DRAWING COMMANDS</h2><p> compview=rect(x0,y0,x1,y1) -- create a rectangle <br/> compview=rectangle(x0,y0,x1,y1) -- same as rect <br/> compview=line(x0,y0,x1,y1) -- create a line <br/> compview=arrowline(x0,y0,x1,y1) -- create line with arrows <br/> compview=ellipse(x0,y0,r1,r2) -- create an ellipse <br/> compview=text(x0,y0 textstr) -- create a text string <br/> compview=multiline(x0,y0[,x1,y1,...]) -- create a multiline <br/> compview=arrowmultiline(x0,y0[,x1,y1,...]) -- create multiline with arrows <br/> compview=openspline(x0,y0[,x1,y1,...]) -- create an open spline <br/> compview=arrowspline(x0,y0[,x1,y1,...]) -- create open spline with arrows <br/> compview=polygon(x0,y0[,x1,y1,...]) -- create a polygon <br/> compview=closedspline(x0,y0[,x1,y1,...]) -- create a closed spline <br/> compview=raster(x0,y0,x1,y1) -- create an empty raster</p>
 <h2>GRAPHIC STATS COMMANDS</h2><p> xylist=center(compview :xy :yx :x :y :scrn) <br/> -- center of compview (dflt :xy) <br/> rectlist=mbr(compview :lbrt :lrbt :scrn) <br/> -- minimum bounding rectangle of compview (dflt :lbrt) <br/> ptlist=points(compview :raw) <br/> -- return point list from compview graphic</p>
 <h2>GRAPHIC STATE COMMANDS</h2><p> font(fontnum) -- set current font from menu <br/> brush(brushnum) -- set current brush from menu <br/> pattern(patternnum) -- set current pattern from menu <br/> patternmask(int|list) -- set current pattern from a 16 bit int (4x4) or a list of 16 ints (16x16) <br/> colors(fgcolornum bgcolornum) -- set current colors from menu <br/> colorsrgb(fgcolornum bgcolornum) <br/> -- set current colors by RGB name. <br/> The colorname format is &quot;#RGB&quot; for 4 bits, &quot;#RRGGBB&quot; for 8 bits, <br/> #RRRGGGBBB for 12 bits, #RRRRGGGGBBBB for 16 bits <br/> nfonts() -- return size of font menu <br/> nbrushes() -- return size of brush menu <br/> npatterns() -- return size of pattern menu <br/> ncolors() -- return size of color menus</p>
 <h2>DIRECT MANIPULATION COMMANDS</h2><p> select([compview ...] :all :clear) <br/> -- make these graphics the current selection <br/> delete(compview [compview ...]) -- delete graphic(s) <br/> move(dx dy) -- move current selection <br/> scale(xflt yflt) -- scale current selection <br/> rotate(degflt) -- rotate current selection <br/> fliph() -- horizontally flip current selection <br/> flipv() -- vertically flip current selection</p>
 <h2>GROUP/UNGROUP COMMANDS</h2><p> newgroup=growgroup(groupview compview) <br/> -- add graphic to existing group graphic <br/> newgroup=trimgroup(groupview compview) <br/> -- remove graphic from existing group graphic</p>
 <h2>COMPONENT AND ATTRIBUTE COMMANDS</h2><p> compview=setattr(compview [:keyword value [:keyword value [...]]]) <br/> -- set attributes of a graphic component <br/> attrlist(compview) <br/> -- return attribute list of component <br/> compview=frame([index]) <br/> -- return composite component for a frame, defaults to current <br/> val=at(list|attrlist|compview n :set val :ins val) <br/> -- return (or set or insert after) the nth item in a list. <br/> num=size(list|attrlist|compview) -- return size of a list. <br/> compview=parent(compview) -- get parent of graphic <br/> comp=depth(comps) -- depth-first walk of comp tree</p>

 <h2>VIEWER COMMANDS</h2><p> update([usec]) -- update viewer with optional delay</p>
<p> <br/> error=save([pathstr]) -- command to save document (to pathname)	 <br/> compview=import(pathstr :popen :next) <br/> -- import graphic file from pathname or URL, or from a command if :popen <br/> (:next imports next in numeric series) <br/> export(compview[,compview[,...compview]] [path] <br/> :host str :port int :socket :string|:str :eps :idraw) <br/> -- remote in drawtool (or other) format <br/> compview=paste(compview [xscl yscl xoff yoff | a00,a01,a10,a11,a20,a21]) <br/> -- paste graphic into the viewer <br/> val=pastemode([val] :get) <br/> -- toggle or set paste mode, default is 0, always paste new graphics <br/> compview=readonly(compview :clear) <br/> -- set or clear the read-only attribute of a graphic component</p>
<p> <br/> ncols() -- onscreen horizontal extent in pixels <br/> nrows() -- onscreen vertical extent in pixels</p>
<p> <br/> dx,dy=stod(sx,sy) -- convert from screen to drawing coordinates <br/> sx,sy=dtos(dx,dy) -- convert from drawing to screen coordinates <br/> dx,dy=gtod(compview gx,gy) -- convert from graphic to drawing coordinates <br/> gx,gy=dtog(compview dx,dy) -- convert from drawing to graphic coordinates <br/> sx,sy=ssize() -- size of screen <br/> dx,dy=dsize() -- size of drawing</p>
<p> <br/> handles([flag]) -- <br/> -- disable/enable current selection tic marks <br/> and/or highlighting <br/> highlight(compview compviewgs) <br/> -- set the highlight graphic state for a graphic</p>
<p> <br/> zoom(zoomflt) -- zoom by factor <br/> zoomin() -- zoom-in by 2 <br/> zoomout() -- zoom-out by 2</p>
<p> <br/> pan(px py) -- pan viewer <br/> smallpanup() -- small pan up <br/> smallpandown() -- small pan down <br/> smallpanleft() -- small pan left <br/> smallpanright() - small pan right <br/> largepanup() -- large pan up <br/> largepandown() -- large pan down <br/> largepanleft() -- large pan left <br/> largepanright() -- large pan right</p>
<p> <br/> gravity([flag]) -- set/get drawing editor gravity <br/> gridspacing([xsize ysize]) -- set/get drawing editor grid spacing</p>
<p> <br/> hide(compview) -- hide graphic component <br/> show(compview) -- show graphic component <br/> desensitize(compview) -- desensitize graphic component <br/> sensitize(compview) -- desensitize graphic component</p>
 <h2>IMAGING COMMANDS</h2><p> tilefile(inpath outpath [xsize] [ysiz]) -- tile pgm or ppm image file <br/> val=peek(compview x y) -- peek pixel value into raster <br/> poke(compview x y val) -- poke pixel value into raster <br/> pokeline(compview x y vallist) -- poke list of values into a raster line. <br/> pcols(compview) -- number of columns in a raster <br/> pcols(compview) -- number of rows in a raster <br/> pflush(compview) -- flush pixels poked into a raster <br/> pclip(compview x1,y1,x2,y2,x3,y3[,...,xn,yn]|compview) -- clip raster with polygon <br/> alpha(compview [alphaval]) -- set/get alpha transparency</p>
 <h2>PLOTTING COMMANDS</h2><p> ** requires plotmtv and pstoedit ** <br/> barplot([var_str value_float] [...] :title str :xtitle str 	:ytitle str :valtitle str :newview) <br/> -- display a barplot</p>
 <h2>OTHER COMMANDS</h2><p> acknowledgebox(msgstr) -- popup an acknowledge dialog box <br/> confirmbox(msgstr) <br/> -- popup a confirmation dialog box, and return 1, 0, or -1 if cancelled <br/> run(filename) -- run commands from file <br/> quit() -- quit this interpreter <br/> exit() -- exit entire application <br/> pause([msgstr] :usec num) -- pause script execution until C/R</p>
 <h2>OPTIONS</h2>
<p><b>-port n,</b> specifies the port number to accept command interpreter connections on.</p>
<p><b>-import n,</b> specifies the port number run the import service on. The import service accepts connections over the net and reads drawtool format data.</p>
<p><b>-stripped n,</b> brings up a comdraw without any menubar, toolbar, panner, slider, or zoomer. It can be controlled via stdin or telnet if built with ACE.</p>
<p><b>-rampsize n,</b> <br/> selects the rampsize used for gray-level image processing.</p>
<p><b>-theight n,</b> (or &quot;-th n&quot;) selects the automatic raster tiling height.</p>
<p><b>-twidth n,</b> (or &quot;-tw n&quot;) selects the automatic raster tiling width.</p>
<p><b>-tile,</b> <br/> enables the automatic raster tiling.</p>

<p>Also see the -help message and the drawtool and idraw man pages for further options.</p>
 <h2>SEE ALSO</h2><p> comterp, drawtool, idraw</p>
 <h2>WEB PAGES</h2><p> http://www.ivtools.org/ivtools/comdraw.html</p>
