---
title: "geomview(1)"
name: "geomview"
section: "1"
letter: "g"
url: "/docs/linux/man/1-geomview/"
description: "Geomview – interactive geometry viewer"
---

<p>Geomview – interactive geometry viewer</p> <h2>SYNOPSIS</h2>
<pre><code>geomview [-b r g b] [-c commandfile] [-wins #windows] [-noinit] [-nopanels] [-noopengl] [-wpos xmin ymin xsize ysize] [-wpos xsize,ysize[@xmin,ymin]] [-e external-module-name] [-M[cg][sp] pipename] [-start external-module-name [arg ...] --] [-run external-module-path [arg ...] --] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>Geomview is an interactive geometry viewer written at the Geometry Center. It displays the objects in the files given on the command line and allows the user to view and manipulate them interactively.</p>
<p>The present version (1.7) of geomview runs on Silicon Graphics Irises, and X Window System workstations. We are very interested in hearing about any problems you may have using it; see below for information on how to contact us.</p>
<p>In addition to providing interactive control over a world of objects via the mouse and keyboard, geomview has an interpreted language of commands for controlling almost every aspect of its display. It can execute files containing statements in this language, and it can communicate with other programs using the language. See geomview(5), e.g. the file man/cat5/geomview.5 in the geomview distribution, for more details of the language.</p>
 <h2>TUTORIAL</h2>
<p>This manual page serves only as a (very) terse reference manual for geomview. For a gentler introduction to the program and the format of the data files it can read, see &quot;overview&quot; and &quot;oogltour&quot; in the &quot;doc&quot; directory of the geomview distribution, or better, see the full manual: &quot;geomview.tex&quot; or &quot;geomview.ps&quot;, also in the &quot;doc&quot; directory. The source distribution also includes a tutorial for how to write external modules in the &quot;src/bin/example&quot; directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-b</dt> 
<dd>Set the window background color to the given r g b values.</dd> 
<dt>-c</dt> 
<dd>Interpret the commands in commandfile, which may be ``-'' for standard input. The command language is described in geomview(5). Commands may be supplied literally, as in ``-c &quot;(ui-panel main off)&quot;''; since they include parentheses, they must be quoted.</dd> 
<dt>-wins</dt> 
<dd>Causes geomview to initially display #windows camera windows.</dd> 
<dt>-wpos</dt> 
<dd>Specifies the initial location and size of the first camera window. With ``-'', you are prompted for window placement.</dd> 
<dt>-M <i>objname</i></dt> 
<dd>Display (possibly dynamically changing) geometry (or commands) sent via ``<b>togeomview -g</b> <i>objname</i> [<i>geomview-shell-command</i>]'' or ``<b>geomstuff</b> <i>objname</i> <i>file</i> ...''. The data appears as a geomview object named <i>objname</i>. <p>Actually listens to the named pipe ``/tmp/geomview/<i>objname</i>''; you can achieve the same effect with the shell commands: <br/> mkdir /tmp/geomview;  <br/> mknod /tmp/geomview/<i>objname</i> p <br/> (assuming the directory and named pipe don't already exist), then executing the geomview command: <br/> (geometry <i>objname</i>  &lt; /tmp/geomview/<i>objname</i>)</p> </dd> 
<dt>-M[cg][ps[un|in|in6]] <i>PIPENAME|TCPPORT</i></dt> 
<dd> <p>The <b>-M</b> option accepts modifiers: a '<b>g</b>' suffix expects geometry data (the default), while a '<b>c</b>' suffix expects GCL commands. A '<b>p</b>' implies the connection should use a named pipe (the default on everything except on the NeXT), while '<b>s</b>' implies using a UNIX-domain socket (the default on the NeXT). Since version 1.9 of Geomview internet domain sockets are also supported; use '<b>sin</b>' to make Geomview listen on the IPv4 port given by <b>TCPPORT</b>, or use '<b>sin6</b>' to make Geomview listen on an IPv6 port (also as specified by <b>TCPPORT</b>). '<b>sun</b>' is a synonym for '<b>s</b>', i.e. use the Unix domain socket with the name <b>PIPENAME</b>. If <b>PIPENAME</b> starts with a slash ('/'), then it is assumed to be an absolute pathname, otherwise the named pipe or socket is created below <b>${TMPDIR}/geomview/</b>.</p> <p>So <b>-Mcs fred</b> selects reading commands from the UNIX-domain socket named <b>/tmp/geomview/fred</b>, <b>-Mcsin 40000</b> selects reading commands from the IPv4 port '40000'.</p> </dd> 
<dt>-noopengl</dt> 
<dd>Disable the use of OpenGL for (possibly) hardware accelerated rendering, even if the Geomview binary has support for OpenGL compiled in. This also disables the support for transparency and and textures</dd> 
<dt>-nopanels</dt> 
<dd>Start up displaying no panels, only graphics windows. Panels may be invoked later as usual with the &quot;Px&quot; keyboard shortcuts or &quot;(ui-panel ...)&quot; command.</dd> 
<dt>-noinit</dt> 
<dd>Read no initialization files. By default, geomview reads the system-wide &quot;.geomview&quot; file, followed by those in $HOME/.geomview and ./.geomview.</dd> 
<dt>-e <i>modulename</i></dt> 
<dd>Start an external module; <i>modulename</i> is the name associated with the module, appearing in the main panel's Applications browser, as defined by the emodule-define command (see geomview(5) for details).</dd> 
<dt>-start <i>modulename</i> <i>arguments</i> ... --</dt> 
<dd>Like -e but allows you to pass arguments to the external module. &quot;--&quot; signals the end of the argument list; the &quot;--&quot; may be omitted if it would be the last argument on the geomview command line.</dd> 
<dt>-run <i>shell-command arguments</i> ...</dt> 
<dd>Like -start but takes the pathname of executable of the external module instead of the module's name.  </dd>
</dl> <h2>GEOMETRY FILE FORMATS</h2>
<p>The format of the files read by geomview is described in oogl(5); type &quot;man 5 oogl&quot;, or see the file man/cat5/oogl.5 in the geomview distribution, for details.</p>
<p>Note to users of MinneView (the precursor to geomview): geomview can read MinneView files, but MinneView cannot read all geomview files.</p>
 <h2>STARTUP FILES</h2>
<p>Immediately upon starting up geomview reads and executes the commands in the system-wide .geomview file in the &quot;data&quot; subdirectory of the geomview directory. Then, if there is a file named .geomview in the current directory, it executes the commands in that file. If no in the user's home directory, and executes it if found. The startup file of an individual user overrides the systemwide defaults, since later commands take precedence over earlier ones.</p>
 <h2>EXTERNAL MODULES</h2>
<p>Geomview has the ability to interact via its command language with other programs, called &quot;external modules&quot;. Many such modules have been written and appear in the &quot;Application&quot; browser in the main geomview panel. To invoke a module you click the mouse on the module's entry in this browser. This starts the module and adds an additional entry to the browser, beginning with a number in square brackets as in ``[1] Crayola'', which represents the running instance of that module. You can terminate the module by clicking on the numbered entry. Modules are documented separately from geomview. See the manual page for each module for details.</p>
 <h2>INSTALLING AN EXTERNAL MODULE</h2>
<p>Geomview looks for external modules in a special directory for modules. In the geomview distribution tree this is the &quot;bin/$MACHTYPE&quot; subdirectory. A module consists of two files: the executable program, and a &quot;module init file&quot;, which is a whose name is &quot;.geomview-&quot; followed by the module name. The module init file tells geomview how to run that program. Be sure to always keep these two files together; geomview needs both of them in order to run the module. To install a new module, simply put the module's executable file and its init file in your geomview's module directory. The next time you run geomview, it will know about that module.</p>
<p>Geomview can actually looks for modules in a list of directories; by default only the &quot;bin/$MACHTYPE&quot; directory is on this list. See the set-emodule-path command in geomview(5) for details.</p>
<p>There is a tutorial for how to write external modules in the &quot;src/bin/example&quot; directory.</p>
 <h2>EXTERNAL MODULE INIT FILES</h2>
<p>An external module init file is the file that tells geomview how to run that module. Its name must be &quot;.geomview-&quot; followed by the name of the module, e.g. &quot;.geomview-foo&quot;. It should contain geomview commands; typically it will contain a single emodule-define command which enters the module into geomview's application browser:</p>
<pre>        (emodule-define &quot;Foo&quot; &quot;foo&quot;)
</pre>
<p>The first string is the name that appears in the browser. The second string is the command to invoke the module. It may contain arguments; in fact it can be an arbitrary shell command.</p>

 <h2>KEYBOARD SHORTCUTS</h2>
<p>Many geomview operations are available from the keyboard. Hitting the &quot;?&quot; button on the main panel, or typing &quot;?&quot; with the cursor in any window, causes geomview to print a message on standard output listing all the keyboard shortcuts.</p>

<pre>Keyboard commands apply while cursor is in any graphics window and most 
control panels. Most commands allow one of the following selection prefixes 
(if none is provided the command applies to the current object): 
   g  world geom	g#  #'th geom	g*  All geoms
   c  current camera	c#  #'th camera	c*  All cameras
Many allow a numeric prefix:  if none they toggle or reset current value.
Appearance:
 Draw:		     Shading:		Other:
  af  Faces		0as Constant	 av  eVert normals: always face viewer
  ae  Edges		1as Flat	#aw  Line Width (pixels)
  an  Normals		2as Smooth	#ac  edges Closer than faces(try 5-100)
  ab  Bounding Boxes	3as Smooth, non-lighted  al  Shade lines
  aV  Vectors		aT  allow transparency   at  Texture-mapping
 Color:			aC  allow concave polygons
  Cf Ce Cn Cb CB   face/edge/normal/bbox/backgnd
Motions:				      Viewing:
  r rotate	   [ Leftmouse=X-Y plane,	0vp Orthographic view
  t translate	     Middle=Z axis,		1vp Perspective view
  z zoom FOV	     Shift=slow motion,		 vd Draw other views' cameras
  f fly		     in r/t modes.      ]	#vv field of View
  o orbit           [Left=steer, Middle=speed ]	#vn near clip distance
  s scale					#vf far clip distance
  w/W recenter/all				 v+ add new camera
  h/H halt/halt all				 vx cursor on/off
  @  select center of motion (e.g. g3@)		 vb backfacing poly cull on/off
						#vl focal length
  L  Look At object				 v~ Software shading on/off
show Panel:	Pm Pa Pl Po	main/appearance/lighting/obscure
		Pt Pc PC Pf	tools/cameras/Commands/file-browser
		Ps P-		saving/read commands from tty
Lights:  ls le		Show lights / Edit Lights
Metric:  me mh ms  	Euclidean Hyperbolic Spherical
Model:   mv mp mc	Virtual Projective Conformal
Other:
  N normalization &lt; Pf  load geom/command file
   0N none	  &gt; Ps  save something to file	ui  motion has inertia
   1N each	  TV	NTSC mode toggle	uc  constrained (X/Y) motion
   2N all	  				uo  motion in Own coord system
  Rightmouse-doubleclick  pick as current target object
  Shift-Rightmouse        pick interest (center) point
Renderman:
  RR send RIB output to &lt;fileprefix&gt;NNN.rib (default fileprefix == &quot;geom&quot;)
  RC Emulate lines using cylinders (default)
  RP Emulate lines using polygons
  Ra choose ASCII RIB format (default)
  Rb choose BINARY RIB format
  Rt choose Display token to specify .tiff file (default)
  Rf choose Display token to specify framebuffer
  Rs Simulate background color with Polygon (default)
  Rx No background simulation - fully transparent (alpha) background</pre>
 <h2>NOTES</h2>
<p>The &quot;geomview&quot; command is actually a shell script that sets various environment variables which tell geomview about your local setup, and then invokes the geomview executable program &quot;gvx&quot; (or &quot;gvx.OGL&quot;). Do not run &quot;gvx&quot; by itself; always invoke geomview with the &quot;geomview&quot; shell script.</p>
 <h2>SEE ALSO</h2>
<p>oogl(5) - OOGL geometric file formats and conventions <br/> geomview(5) - geomview command language reference</p> <h2>FILES</h2><p>data/.geomview - default initialization file in geomview command language <br/> <br/> data/geom - sample data files</p> <h2>ENVIRONMENT</h2>
<p>The ``geomview'' shell script sets these internally by default; if you set them before invoking geomview, the values you set will be used instead of the built-in defaults. <br/> GEOMVIEW_GVX - geomview executable <br/> GEOMVIEW_DATA_DIR - default directory for data files <br/> GEOMVIEW_LOAD_PATH - colon-separated search path for data files <br/> GEOMVIEW_EMODULE_DIR - default directory for external emodules <br/> GEOMVIEW_EMODULE_PATH - colon-separated search path for external modules <br/> GEOMVIEW_SYSTEM_INITFILE - system-wide GCL initialization script <br/> GEOMDATA - top directory of the default data tree, used by some modules <br/> GEOMVIEW_DOC_DIR - path to the user manual <br/> WEBBROWSER - executable for viewing the HTML version of the manual when invoking the `Manual (HTML)' menu item <br/> PDFVIEWER - executable for viewing the PDF version of the manual when invoking the `Manual (PDF)' menu item <br/> <br/>
</p>
 <h2>AUTHORS</h2>
<pre>   Stuart Levy              Tamara Munzner         Mark Phillips
             Celeste Fowler              Nathaniel Thurston
              Daniel Krech                   Scott Wisdom 
              Daeron Meyer                  Timothy Rowley
       The National Science and Technology Research Center for
        Computation and Visualization of Geometric Structures
                        (The Geometry Center)
                       University of Minnesota
			   www.geomview.org</pre> <h2>BUGS</h2>
<p>Sometimes core dumps on bad input files.</p>
<p>Zoom and scale have no inertia.</p>
<p>Virtual spherical mode doesn't work on VGXes.</p>
