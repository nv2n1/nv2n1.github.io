---

title: "mathspic(1)"
name: "mathspic"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mathspic/"
description: "mathsPIC"
---

<p><b>mathsPIC</b></p> <h2>AUTHORS</h2>
<p>A. Syropoulos and R.W.D. Nickalls (April 26, 2010)</p>
<p> <br/> asyropoulos[at]&lt;yahoo&gt;&lt;com&gt; <br/> dick[at]&lt;nickalls&gt;&lt;org&gt;</p>
 <h2>DESCRIPTION</h2>
<p><b>mathsPIC</b> is a Perl filter program for PiCTeX. mathsPIC has its own macro and macro library capability, and allows use of mathsPIC, PiCTeX, TeX and LaTeX commands. A significant feature of mathsPIC is that it allows access to the command-line, and so allows the user to extend mathsPIC commands by calling Perl and other programs written to perform particular drawing actions. See the package manual for full details and examples. The latest version can be downloaded from</p>
<p>CTAN: tex-archive/graphics/pictex/mathspic/perl</p>
<p>Commands which can be used in the mathsPIC script file fall into four main groups (a) mathsPIC macro commands (prefixed with %def), (b) regular mathsPIC commands (do not have a backslash), (c) regular PiCTeX commands (all have a backslash), and (d) regular TeX and LaTeX commands (all have a backslash).</p>
<p>The following mathematics functions can used (note that decimal fractions having an absolute value less than 1 must have a leading zero). Note also that all the trignometric functions require their argument in radians.</p>
<p>Trigonometric: sin(), cos(), tan(), asin(), acos(), atan()</p>
<p>Remainder: rem(); eg var r=12 rem(5)</p>
<p>Integer: int(); eg var r= int(3.87) --&gt; 3</p>
<p>Sign (returns -1, 0, +1): sgn(); eg var s=sgn(-3.27) --&gt; -1</p>
<p>Square root: sqrt(); eg var s = sqrt(14)</p>
<p>Exponentiation: **; eg var j = r**2</p>
<p>Pi constant (3.14159...): _Pi_ and _pi_</p>
<p>e constant (2.71828...): _E_ and _e_</p>
<p>Linethickness: _linethickness_ ; eg var t = _linethickness_</p>
 <h2>COMMAND-LINE USE</h2>
<p>perl mathspic.pl [-b] [-c] [-h] [-o &lt;outfile&gt;] &lt;infile&gt;</p>
<p><b>-b</b> enables beep if mathsPIC detects an error</p>
<p><b>-c</b> disables the writing of comments to output file</p>
<p><b>-h</b> displays the help file</p>
<p><b>-o</b> defines the output file name</p> <h2>MACRO COMMANDS</h2>
<p>macro definition commands are prefixed with %def and can take either 0, 1, or more parameters. Macros will generally be used as part of a <b>var</b> command as shown below. Macros are deleted using the <b>%undef</b> command.</p>
<p> <br/> -----syntax: <br/> %def MACRONAME(parameters)&lt;macrodefinition&gt; <br/> %undef MACRONAME(parameters)</p>
<p> <br/> -----notes: <br/> Notes: (a) the () must be used in the definition even if no parameters are used, (b) the name can be any combination of upper and lower case characters and numbers, (c) when the macro is used in a command it is prefixed by a &amp; symbol, (d) it is a good idea to always place a % symbol at the end of the definition, (e) comments (prefixed by a % symbol) can be placed after the macro definition just as in TeX or LaTeX.</p>
<p> <br/> -----examples: <br/> %def d2r()_pi_/180% % degrees2radians <br/> %def AreaOfRectangle(x,y)x*y% % width x, length y <br/> %undef d2r() % delete the macro</p>
<p> <br/> -----use: <br/> var j2= 6*(&amp;d2r(45) + 23) <br/> var a3 = 3*&amp;AreaOfRectangle(5,7)</p> <h2>GENERAL COMMANDS</h2>
<p><b>NUMERICAL EXPRESSIONS</b> <br/> When dealing with commands we will refer frequently to the term `numerical expression' by which is meant either (a) a number (integer or decimal), (b) a numeric variable or constant (defined using the var or const command), (c) any mathsPIC function, macro, or mathematical expression which evaluates to a number, or (d) a pair of point names (e.g. AB) representing the Pythagorean distance between the two points. A leading zero must be used with decimal fractions less than one.</p>
<p> <br/> In general, if a command's argument accepts a number then it will also accept a `numerical expression' (&lt;expr&gt;) as defined above. Sometimes a following &lt;unit&gt; is associated with the number or numerical expression, in which case the number or numerical expression can be delimited by a round bracket (or separated from the unit by a &lt;space&gt;), as shown in the following examples.</p>
<p> <br/> -----examples: <br/> ArrowShape(3mm, 20,40) <br/> var h=4 <br/> ArrowShape(h mm, 20, 40) <br/> ArrowShape((2*h)mm,20,40)</p>

<p><b>BACKSLASH</b> \ <br/> A leading backslash without a following space indicates that it is part of a PiCTeX, TeX or LaTeX command, in which case mathsPIC simply copies the whole line verbatim into the output file. A leading backslash followed by one or more spaces makes mathsPIC copy the whole line verbatim into the output file but without the backslash.</p>

<p><b>USING THE COLOR PACKAGE</b> <br/> The standard COLOR package can be used with mathsPIC, but note that it is important to load the COLOR package after the mathsPIC package.</p>
<p> <br/> It is best to place a comment symbol % at the end of LaTeX and TeX commands to limit white space at the end.</p>
<p> <br/> In the event of any colour-spill from a diagram into any following text (this used to be a problem in early TeX implementations) consider using the \normalcolor command as a delimiter within the \beginpicture...\endpicture environment.</p>
<p>==============================</p>
<p><b>ARROWSHAPE</b> <br/> This command defines the shape of an arrowhead, and allows different arrowheads to be customised.</p>
<p>The default arrow shape is equivalent to the Arrowshape(2mm,30,40) command. This default arrowhead shape can be reset using the Arrowshape(default) command, as shown in the following example.</p>
<p> <br/> -----syntax: <br/> arrowshape(&lt;length&gt;[units], &lt;angledeg&gt;, &lt;angledeg&gt;)</p>
<p> <br/> -----examples: <br/> Arrowshape(4mm,30,60) <br/> drawArrow(AB) <br/> Arrowshape(default)</p>
<p>==============================</p>
<p><b>beginLOOP...endLOOP</b> <br/> This is an environment which cycles a block of code a specified number of times.</p>
<p> <br/> -----syntax: <br/> beginLoop &lt;expr&gt; <br/> ... <br/> endLoop</p>
<p> <br/> -----notes: <br/> The block of code which lies within the environment is input &lt;expr&gt; times.</p>
<p> <br/> -----example: <br/> beginLoop 5 <br/> ... <br/> endLoop</p>

<p>==============================</p>
<p><b>beginSKIP...endSKIP</b> <br/> This is an `environment' within which commands are not actioned. It is useful in development for testing isolated commands and excluding other commands.</p>
<p>==============================</p>
<p><b>CONST</b> <br/> The const command is used to define scalar constants. Note that a constant-name must begin with a single letter (either upper or lower case), and may have up to a maximum of three following digits. Note that constants, variables and points have the same name structure, and a constant could have the same name as a point (and so we suggest points have uppercase letters and variables and constants have lowercase letters). The scalar argument can be any numeric expression. New values cannot be re-allocated to existing constant-names. If this occurs mathsPIC will issue an error message.</p>
<p> <br/> -----syntax: <br/> const name = &lt;expr&gt;</p>
<p> <br/> -----examples: <br/> const r = 20, r4 = r3*tan(0.3)</p>
<p>==============================</p>
<p><b>DashArray</b> <br/> The dasharray command takes an arbitrary number of paired arguments that are used to specify a dash pattern.</p>
<p> <br/> -----syntax <br/> dasharray(d1 , g1 , d2 , g2 , ... )</p>
<p> <br/> -----notes <br/> The ds denotes the length of a dash and the gs denotes the length of the gap between two consecutive dashes. There must be an even number of arguments. If a variable or expression is used then it should be separated from the unit either by a &lt;space&gt; or with round brackets ( ) as shown below.</p>
<p> <br/> -----example <br/> dasharray(6pt, 2pt, 1pt, 2pt) <br/> var d=2 <br/> dasharray(6pt, 2pt, 1pt, d pt) <br/> dasharray(6pt, 2pt, 1pt, (d)pt) <br/> dasharray(6pt, 2pt, 1pt, (3*d)pt)</p>
<p>==============================</p>
<p><b>DrawAngleArc</b> <br/> This command draws an arc in the specified angle, a distance &lt;radius&gt; from the angle. The angle is either &lt;internal&gt; (less than 180 deg) or &lt;external&gt; (greater than 180 deg). The direction of the arc is either &lt;clockwise&gt; or &lt;anticlockwise&gt;, and this direction must correspond with the letter sequence specified for the angle. Strange and unexpected results will be produced if the four parameters are not internally consistent. The option order angle/radius/internal or external/clockwise or anticlockwise is important. The &lt;radius&gt; parameter can be any numerical expression.</p>
<p> <br/> -----syntax: <br/> DrawAngleArc{angle(), radius(), external, clockwise}</p>
<p> <br/> -----example: <br/> DrawAngleArc{angle(ABC), radius(3), external, clockwise} <br/> var r=3 <br/> DrawAngleArc{angle(ABC), radius(r), external, clockwise}</p>
<p>==============================</p>
<p><b>DrawAngleArrow</b> <br/> This command draws a curved arrow in the specified angle, a distance &lt;radius&gt; from the angle. The angle is either &lt;internal&gt; (less than 180 deg) or &lt;external&gt; (greater than 180 deg). The direction of the arrow is either &lt;clockwise&gt; or &lt;anticlockwise&gt;, and this direction must correspond with the letter sequence specified for the angle. Strange and unexpected results will be produced if the four parameters are not internally consistent. The option order angle/radius/internal/clockwise is important. The &lt;radius&gt; parameter can be any numerical expression.</p>
<p> <br/> -----syntax: <br/> DrawAngleArrow{angle(), radius(), external, clockwise}</p>
<p> <br/> -----example: <br/> DrawAngleArrow{angle(ABC), radius(3), external, clockwise} <br/> var r=3 <br/> DrawAngleArrow{angle(ABC), radius(r), external, clockwise}</p>
<p>==============================</p>
<p><b>DrawArrow</b> <br/> This command draws an arrow(s) joining two points. The direction of the arrow is in the point order specified.</p>
<p> <br/> -----syntax: <br/> drawArrow(&lt;line&gt; [,&lt;line&gt;] ... )</p>
<p> <br/> -----notes: <br/> The length option can only refer to one arrow</p>
<p> <br/> -----example: <br/> drawArrow(AB) <br/> drawArrow(FG, HJ)</p>
<p>==============================</p>
<p><b>DrawCircle</b> <br/> This command draws a circle defined by its radius and the point-name of its centre. The &lt;radius&gt; can be any numerical expression. If the units of the X and Y axes are different, circles may be drawn strangely, and mathsPIC therefore generates a warning message to this effect.</p>
<p> <br/> -----syntax: <br/> DrawCircle(&lt;center&gt;, &lt;radius&gt;)</p>
<p> <br/> -----examples: <br/> drawCircle(C2,5) <br/> drawCircle(C2,r2) <br/> drawCircle(C2,r2/tan(1.3)) <br/> drawCircle(C2,AB)</p>
<p>==============================</p>
<p><b>DrawCircumcircle</b> <br/> This command draws the circumcircle of a triangle.</p>
<p> <br/> -----syntax: <br/> DrawCircumcircle(&lt;triangle&gt;)</p>
<p> <br/> -----example: <br/> drawCircumcircle(ABC)</p>
<p>==============================</p>
<p><b>DrawCurve</b> <br/> This command draws a smooth quadratic curve through three points in the point order specified. Note that curves drawn using this command do not break to avoid line-free zones associated with the points.</p>
<p> <br/> -----syntax: <br/> DrawCurve(&lt;point&gt;&lt;point&gt;&lt;point&gt;)</p>
<p> <br/> -----example: <br/> drawCurve(ABC)</p>
<p>==============================</p>
<p><b>DrawExcircle</b> <br/> This command draws the excircle touching one side of a triangle.</p>
<p> <br/> -----syntax: <br/> DrawExcircle(&lt;triangle&gt;, &lt;side&gt;)</p>
<p> <br/> -----example: <br/> drawExcircle(ABC, BC)</p>
<p>==============================</p>
<p><b>DrawIncircle</b> <br/> This command draws the incircle of a triangle.</p>
<p> <br/> -----syntax: <br/> DrawIncircle(&lt;triangle&gt;)</p>
<p> <br/> -----example: <br/> drawIncircle(ABC)</p>
<p>==============================</p>
<p><b>DrawLine</b> <br/> This command draws a line joining two or more points. Use the Linethickness command to vary thickness. This command uses the PiCTeX \putrule command for horizontal and vertical lines, and the \plot command for all other orientations.</p>
<p> <br/> -----syntax: <br/> DrawLine( &lt;points&gt; [, &lt;points&gt;] )</p>
<p> <br/> -----notes: <br/> &lt;points&gt; is any sequence of two or more point names. <br/> &lt;expr&gt; is any numerical expression. <br/> Lines are drawn in the order specified. <br/> Lines are separated by a comma.</p>
<p> <br/> -----examples: <br/> drawline(AB) <br/> drawline(BCDE) <br/> drawline(FG, HJK, PQRST)</p>
<p>==============================</p>
<p><b>DrawPerpendicular</b> <br/> This command draws the perpendicular from a point to a line.</p>
<p> <br/> -----syntax: <br/> DrawPerpendicular(&lt;point&gt;, &lt;line)</p>
<p> <br/> -----example: <br/> drawPerpendicular(P,AB)</p>
<p>==============================</p>
<p><b>DrawPoint</b> <br/> This command draws the point-symbol at the point-location. Commas must not be used to separate point names. The default point-symbol is nless an optional point-symbol (or string of characters) is specified in the associated point command.</p>
<p> <br/> -----syntax: <br/> DrawPoint(&lt;point&gt; [&lt;point&gt; ..])</p>
<p> <br/> -----examples: <br/> drawpoint(T4) <br/> drawpoint(ABCDEF) <br/> drawpoint(P1 P2 P3 P4)</p>
<p>==============================</p>
<p><b>DrawRightangle</b> <br/> This command draws the standard right-angle symbol in the internal angle specified at the size specified by &lt;expr&gt;.</p>
<p> <br/> -----syntax: <br/> DrawRightangle(&lt;angle&gt;, &lt;expr&gt;)</p>
<p> <br/> -----notes: <br/> The &lt;expr&gt; can be any numerical expression.</p>
<p> <br/> -----example: <br/> drawRightangle(ABC,3) <br/> drawRightangle(ABC,PQ) <br/> var d=5 <br/> drawRightangle(ABC,d)</p>
<p>==============================</p>
<p><b>DrawSquare</b> <br/> This command draws a square defined by its side and the point-name of its centre. The &lt;sidelength&gt; can be any numerical expression.</p>
<p> <br/> -----syntax: <br/> DrawSquare(&lt;centerpoint&gt;, &lt;sidelength&gt;)</p>
<p> <br/> -----examples: <br/> drawSquare(P,5) <br/> var s2=3, j=2 <br/> drawSquare(P,s2) <br/> drawSquare(P, s2*4/(3*j)) <br/> drawSquare(P,AB)</p>
<p>==============================</p>
<p><b>DrawThickArrow</b> <br/> This command draws a thick arrow(s) joining two points. The direction of the arrow is in the point order specified. The shape of the arrowhead is controlled by the ArrowShape command.</p>
<p> <br/> -----syntax: <br/> drawThickArrow(&lt;line&gt; [,&lt;line&gt;,...])</p>
<p> <br/> -----examples: <br/> drawThickarrow(BC) <br/> drawThickarrow(PQ, RS)</p>
<p>==============================</p>
<p><b>DrawThickLine</b> <br/> This command draws a thick line(s) joining two points. The direction of the line is in the point order specified. Use the Linethickness command to vary thickness of a line.</p>
<p> <br/> -----syntax: <br/> drawThickLine(&lt;line&gt; [,&lt;line&gt;,...])</p>
<p> <br/> -----examples: <br/> drawThickline(BC) <br/> drawThickline(PQ, RS)</p>
<p>==============================</p>
<p><b>InputFile</b> <br/> This command inputs a plain text file containing mathsPIC commands. Optionally, the file can be input several times, in which case this command functions like a DO--LOOP. The &lt;loopnumber&gt; can be any numerical expression. If the &lt;loopnumber&gt; is not an integer then mathsPIC will round the value down to the nearest integer. See also the beginLOOP ... endLOOP commands.</p>
<p> <br/> -----syntax: <br/> inputFile[*](&lt;filename&gt;)[&lt;loopnumber&gt;]</p>
<p> <br/> -----notes: <br/> The inputfile* command is used to input a file in verbatim, i.e. a file with no mathsPIC commands, for example, a file containing only PiCTeX commands or data-points for plotting etc. Note that the inputfile* command has no &lt;loopnumber&gt; option. Note also that PiCTeX requires a ODD number of points.</p>
<p> <br/> -----examples: <br/> inputFile(myfile.dat)[4] <br/> inputFile*(mycurvedata.dat)</p>
<p>==============================</p>
<p><b>LineThickness</b> <br/> This command sets a particular linethickness. The command linethickness(default) restores the working linethickness to the default value of 0.4pt. The current value of the linethickness (in current units) can be accessed using the var command (this can be useful when drawing figures using thick lines) .</p>
<p> <br/> -----syntax: <br/> LineThickness(&lt;expr&gt;&lt;units&gt;) <br/> LineThickness(default) <br/> var t = _linethickness_</p>
<p> <br/> -----notes: <br/> This command also sets the font to cmr and plotsymbol to \CM . and also sets the rule thickness for drawing horizontal and vertical lines. It is important to include a leading zero with decimal fractions less than one.</p>
<p> <br/> -----examples: <br/> linethickness(2pt) <br/> var t=3 <br/> linethickness((t)pt) <br/> lineThickness((2*t)pt) <br/> linethickness(default) <br/> var t = _linethickness_</p>
<p> <br/> -----caution: <br/> Note that there is a similar PiCTeX command with the same name (but with a different syntax).</p>
<p>==============================</p>
<p><b>PAPER</b> <br/> Defines the plotting area in terms of the options units(), xrange(), yrange(), axes(), and ticks(). The units() argument must contain a numeric value and a valid TeX length unit mm, cm, pt, pc(pica), in(inch), bp(big point), dd(didot), cc(cicero), sp(scaled point). The X and Y axes can have different units (see second example below). The axes() arguments XYTBLR refer to the X and Y axes, and the Top, Bottom, Left and Right axes. A * following one of the axes disables ticks on that axis. The X and Y axes pass through the zeros.</p>
<p> <br/> -----examples: <br/> paper{<a href="/docs/linux/man/1-units/">units</a>(1cm),xrange(0,10),yrange(0,10)} <br/> paper{units(2cm,1cm),xrange(0,10),yrange(0,10),axes(LB)} <br/> paper{<a href="/docs/linux/man/1-units/">units</a>(1mm),xrange(0,100),yrange(0,100),axes(XY)} <br/> paper{<a href="/docs/linux/man/1-units/">units</a>(1cm),xrange(-5,5),yrange(-5,5),axes(LRTBXY),ticks(1,1)} <br/> paper{<a href="/docs/linux/man/1-units/">units</a>(1cm),xrange(-5,5),yrange(-5,5),axes(LRT*B*)}</p>
<p>==============================</p>
<p><b>POINT</b> <br/> Defines a new point by allocating coordinates to a new point name. The * option re-allocates coordinates to an existing point name.</p>
<p> <br/> -----syntax: <br/> POINT[*](&lt;name&gt;){&lt;point&gt;}[symbol=&lt;chars&gt;, radius=&lt;expr&gt;] <br/> POINT[*](&lt;name&gt;){&lt;location&gt;}[symbol=&lt;chars&gt;, radius=&lt;expr&gt;]</p>
<p> <br/> -----notes: <br/> &lt;name&gt; one leading letter plus maximum of three trailing digits <br/> &lt;chars&gt; any TeX string allowed in an \hbox{} <br/> &lt;expr&gt; any numerical expression <br/> The polar(r,theta) option defaults to radians for the angle theta. To work in degrees then must append &lt;deg&gt; eg: polar(r,theta deg). Can use &lt;direction()&gt; and &lt;directiondeg()&gt; to replace theta. Note that the term vector(AB) means use same (r, theta) as AB.</p>
<p> <br/> -----examples: <br/> point(A){5,5} <br/> point(B2){22,46}[symbol=$\odot$] <br/> point(B2){22,46}[symbol=circle(2),radius=5] <br/> var r=3 <br/> point(B2){22,46}[symbol=square(3),radius=r] <br/> point(B123){22,46}[radius=5] <br/> point(D2){B2, shift(5,5)} <br/> var s = 3 <br/> point(D2){B2, shift(2*s,4*s)} <br/> point(D3){D2, polar(6,32 deg)} <br/> point(D4){D2, polar(6,1.2 rad)} <br/> point(D4){D2, polar(6, direction(AB))} %% radians by default <br/> point(D4){D2, polar(6, directiondeg(AB) deg)} <br/> point(G2){Q, rotate(P, 23 deg)} <br/> point(G2){Q, vector(AB)} <br/> point(D2){intersection(AB,CD)} <br/> point(F){PointOnLine(AB,5.3)} <br/> point(G){perpendicular(P,AB)} <br/> point(H){circumcircleCenter(ABC)} <br/> point(J){incircleCenter(ABC)} <br/> point(K){excircleCenter(ABC,BC)} <br/> point*(A){6,3} <br/> point*(P){Q} <br/> point*(B){B, shift(5,0)} <br/> point*(P){xcoord(J),ycoord(K)}</p>
<p>==============================</p>
<p><b>PointSymbol</b> <br/> This command allows the default point-symbol \bullet (with zero line-free radius) to be changed. The PointSymbol command is particularly useful where a set of points uses the same point-symbol, for example, when drawing graphs. The point-symbol can be reset to the default \bullet using the command PointSymbol(default).</p>
<p> <br/> -----syntax: <br/> PointSymbol(&lt;symbol&gt;, &lt;line-free-radius&gt;) <br/> PointSymbol(default)</p>
<p> <br/> -----notes: <br/> The PointSymbol command only influences subsequent point commands. <br/> The optional square bracket of the point command overrides the PointSymbol command.</p>
<p> <br/> -----examples: <br/> PointSymbol($\odot$, 0.7) <br/> PointSymbol(default)</p>
<p>==============================</p>
<p><b>SYSTEM</b> <br/> This command allows the user to access the command line and execute standard Linux commands. A important use for this command is to run a Perl program.</p>
<p> <br/> -----syntax: <br/> System(&quot;&lt;command&gt;&quot;)</p>
<p> <br/> -----notes: <br/> The &lt;command&gt; string must be in inverted commas.</p>
<p> <br/> -----example: <br/> system(&quot;dir &gt; mydir-listing.txt&quot;) <br/> system(&quot;perl myperlprogram.pl&quot;)</p>
<p>==============================</p>
<p><b>SHOW....</b> <br/> This command makes mathsPIC return the value of a calculation or specified parameter; for example, the value of a particular angle, or the length of a line. The result is shown in the output-file as a commented line. This allows mathsPIC commands to be adjusted in the light of calculations. There are currently five such commands as follows.</p>
<p> <br/> -----syntax: <br/> showLength(AB) <br/> showAngle(ABC) % returns angle in radians <br/> showAngledeg(ABC) % returns angle in degrees <br/> showArea(ABC) <br/> showPoints <br/> showVariables</p>
<p>==============================</p>
<p><b>TEXT</b> <br/> This command places a text-string at a specific location. By default the text is centered vertically and horizontally at the specified point. Optionally, text can be placed relative to a point using appropriate combinations of the PiCTeX `position' options l t r B b to align the (l)eft edge, (r)ight edge, (t)op edge, (B)aseline, (b)ottom edge respectively of the text box with the point-location.</p>
<p> <br/> Remember that the default units for the angle argument of the polar() expression is radians; hence you MUST append `deg' if you want to work in degrees</p>
<p> <br/> -----syntax: <br/> text(&lt;string&gt;){&lt;location&gt;}[&lt;position options&gt;] <br/> text(&lt;string&gt;){&lt;pointname&gt;, shift(&lt;x&gt;,&lt;y&gt;)}[] <br/> text(&lt;string&gt;){&lt;pointname&gt;, polar(&lt;r&gt;,&lt;angle&gt;[rad])}[]</p>
<p> <br/> -----examples: <br/> text(A){5,6} <br/> text($A_1$){A1, shift(2, 2)} <br/> text(Z2){Z2, shift(5, -5)}[tr] <br/> text(Z3){Z2, polar(5, 20 deg)}[Br] <br/> text(Z4){Z2, polar(5, 1.34 rad)} <br/> text(\framebox{Z5}){Z5}</p>
<p>==============================</p>
<p><b>VAR</b> <br/> The var command is used to define scalar variables. It can be any numerical expression. A variable-name must begin with a single letter (either upper or lower case), and may have up to a maximum of four following digits. If a more detailed variable name is required, then a simple alternative is to use a mathsPIC macro---as any string can be allocated via macros (see the beginning of this chapter for details on macros).</p>
<p> <br/> Note that variables, constants and points have the same name structure, and a variable can have the same name as a point (and so we suggest points have uppercase letters and variables and constants have lowercase letters). New values can be re-allocated to existing variable-names; however, when this occurs then mathsPIC does not issue a warning message to hightlight this fact.</p>
<p> <br/> If it is important to be warned if a potential variable is accidentally reallocated then one should consider using the const command instead (since mathsPIC does generate an error message if a constant is reallocated).</p>
<p> <br/> -----syntax: <br/> var &lt;name&gt; = &lt;expr&gt;</p>
<p> <br/> -----notes: <br/> In addition to the mathematical functions mathsPIC functions which can be used with the var command are:</p>
<p> <br/> angle(&lt;three-points&gt;) % returns angle in radians <br/> angledeg(&lt;three-points&gt;) % returns angle in degrees <br/> area(&lt;three-points&gt;) <br/> xcoord(&lt;point&gt;) <br/> ycoord(&lt;point&gt;) <br/> direction(&lt;two-points&gt;) % returns angular direction in radians <br/> directiondeg(&lt;two-points&gt;) % returns angular direction in degrees</p>
<p> <br/> -----examples: <br/> var r = 20, r4 = r3*tan(0.3), j = (r*2e3)**2, r5 = AB <br/> var e = _e_, p1 = _Pi_ <br/> var t = _linethickness_ % returns linethickness in current units <br/> var g137 = angle(ABC) %(default: returns in radians) <br/> var g = angledeg(ABC) % angle in degrees <br/> var h = area(ABC) <br/> var x2 = xcoord(A), y2 = ycoord(A) <br/> var m5 = 12 rem 3 % remainder after dividing by 3 <br/> var r1 = direction(PQ) % in radians <br/> var d1 = directiondeg(PQ)</p>
<p>==============================</p> <h2>SEE ALSO</h2>
<p>The mathsPIC package manual and examples</p> <h2>BUGS</h2>
<p>Please report bugs to Dick Nickalls (dick [AT] nickalls [dot] org) or to Apostolos Syropoulos</p>
