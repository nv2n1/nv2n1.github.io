---
title: "diagram(3)"
name: "diagram"
section: "3"
letter: "d"
url: "/docs/linux/man/3-diagram/"
description: "diagram – Diagram drawing"
---

<p>diagram – Diagram drawing</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require diagram 1</p><p>::diagram objectName canvas ?script?</p><p>diagramObject new direction name ?key value...?</p><p>diagramObject new element name attributes cmdprefix</p><p>diagramObject new alias name cmdprefix</p><p>diagramObject new command name arguments body</p><p>diagramObject new attribute name ?key value...?</p><p>diagramObject unknown attribute cmdprefix</p><p>diagramObject draw script</p><p>arc attr...</p><p>arrow attr...</p><p>--&gt; attr...</p><p>&lt;--&gt; attr...</p><p>&lt;--&gt; attr...</p><p>block script attr...</p><p>box attr...</p><p>circle attr...</p><p>O attr...</p><p>diamond attr...</p><p>&lt;&gt; attr...</p><p>drum attr...</p><p>ellipse attr...</p><p>line attr...</p><p>-- attr...</p><p>move attr</p><p>spline attr...</p><p>text attr...</p><p>west</p><p>w</p><p>left</p><p>l</p><p>south</p><p>s</p><p>down</p><p>bottom</p><p>bot</p><p>b</p><p>east</p><p>e</p><p>right</p><p>r</p><p>north</p><p>n</p><p>up</p><p>top</p><p>t</p><p>northwest</p><p>nw</p><p>up-left</p><p>upleft</p><p>leftup</p><p>northeast</p><p>ne</p><p>up-right</p><p>upright</p><p>rightup</p><p>southwest</p><p>sw</p><p>down-left</p><p>downleft</p><p>leftdown</p><p>southeast</p><p>se</p><p>down-right</p><p>downright</p><p>rightdown</p><p>number cm</p><p>number mm</p><p>number inch</p><p>number pt</p><p>number number</p><p>by distance direction</p><p>point1 + point2</p><p>point1 - point2</p><p>point by distance direction</p><p>point1 | point2</p><p>n between poin1 point2</p><p>intersect elem1 elem2</p><p>element names ?pattern?</p><p>element corner</p><p>element corner1 corner2...</p><p>element ?corner1... ?names ?pattern??]?</p><p>nth ?corner?</p><p>nth last ?corner?</p><p>nth shape ?corner?</p><p>nth last shape ?corner?</p><p>last ?corner?</p><p>last shape ?corner?</p><p>1st</p><p>2nd</p><p>3rd</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Welcome to <b>diagram</b>, a package for the easy construction of diagrams (sic), i.e. 2D vector graphics, sometimes also called <i>pictures</i>. Note that this package is not a replacement for <b>Tk</b>'s canvas, but rather a layer sitting on top of it, to make it easier to use. In other words, using the canvas as the core graphics engine <b>diagram</b> abstracts away from the minutiae of handling coordinates to position and size the drawn elements, allowing the user to concentrate on the content of the diagram instead.</p>
<p>This is similar to Brian Kernighan's PIC language for troff, which is the spiritual ancestor of this package.</p>
<p>This document contains the reference to the API and drawing (language) commands. Its intended audience are users of the package wishing to refresh their memory. Newcomers should read the <i>Diagram Language Tutorial</i> first. Developers wishing to work on the internals of the package and its supporting packages should look at section <b>Diagram Classes</b> first, and then the comments in the sources of the packages itself.</p>
<p>In the remainder of the document we first describe the APIs of the diagram class and its instances, followed by the language reference for the drawing language itself.</p> <h2>API</h2> <h3>CLASS API</h3>
<p>The package exports the API described here.</p>
<dl> 
<dt><b>::diagram</b> <i>objectName</i> <i>canvas</i> ?<i>script</i>?</dt> 
<dd>The command creates a new instance of a diagram controller and returns the fully qualified name of the object command as its result. The new instance is connected to the specified <i>canvas</i> object, which is used as the diagrams graphics engine. This is usually an instance of Tk's canvas, however any object which is API compatible to Tk's canvas can be used here. <p>The API of this object command is described in the following section, <b>Object API</b>. It may be used to invoke various operations on the object.</p> <p>If the <i>script</i> argument is specified then method <b>draw</b> will be invoked on it.</p> </dd>
</dl> <h3>OBJECT API</h3>
<p>Instances of the diagram class support the following methods:</p>
<dl> 
<dt><i>diagramObject</i> <b>new direction</b> <i>name</i> ?<i>key</i> <i>value</i>...?</dt> 
<dd>This method defines a new named direction and its attributes. The latter is given through the <i>key</i>/<i>value</i> pairs coming after the <i>name</i>. <p>Users are mostly free to specify arbitrary attributes with whatever meaning they desire. The exception are the names <i>angle</i> and <i>opposite</i>. They are special to the diagram package and have a fixed meaning.</p> </dd>
</dl> <dl> 
<dt>angle</dt> 
<dd>This attribute specifies the angle of the direction in degrees, where 0 points east (to the right) and 90 points north (up).</dd> 
<dt>opposite</dt> 
<dd>This attribute specifies the name of the direction which should be considered as complementary to the named one.</dd>
</dl> <dl> 
<dt><i>diagramObject</i> <b>new element</b> <i>name</i> <i>attributes</i> <i>cmdprefix</i></dt> 
<dd>This method defines a new graphics element for the drawing language. I.e. <i>name</i> will become a new command in the language, and the specified command prefix (<i>cmdprefix</i>) will be called to perform the actual drawing. <p><i>attributes</i> specifies the set of attributes for which data has to be available. I.e. the system will run the ...-callbacks for these attributes. See the method <b>new attribute</b> for more information on attribute definitions.</p> <p>The command prefix is expected to conform to the following signature:</p> </dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>canvas</i> <i>attributes</i></dt> 
<dd>Where <i>canvas</i> is the handle of the canvas widget to draw to, and <i>attributes</i> is a dictionary holding the attributes for the element, be they user-specified, or defaults. <p>The results of the command has to be a list containing at least two and at most four items. These are, in order:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>The list of canvas items the drawn element consists of.</dd> 
<dt>[2]</dt> 
<dd>The dictionary of named locations in the element, its <i>corners</i>.</dd> 
<dt>[3]</dt> 
<dd>An optional mode, either &quot;relative&quot; or &quot;absolute&quot;. When not returned &quot;relative&quot; is assumed. In the case of a relative element position the attributes &quot;with&quot; and &quot;at&quot; are used to determine the final position of the new element.</dd> 
<dt>[4]</dt> 
<dd>An optional name of a direction. If not the empty string this is handed to the automatic layouter as the new direction to follow.</dd>
</dl> <dl> 
<dt><i>diagramObject</i> <b>new alias</b> <i>name</i> <i>cmdprefix</i></dt> 
<dd>This method defines a new command for the drawing language. I.e. <i>name</i> will become a new command in the language, and the specified command prefix (<i>cmdprefix</i>) will be called on use of this new command. Any arguments given to the command are simply passed to the prefix. There is no fixed siganture. <p>Note that the prefix is run in the context of the drawing language, allowing the direct use of any existing commands.</p> </dd> 
<dt><i>diagramObject</i> <b>new command</b> <i>name</i> <i>arguments</i> <i>body</i></dt> 
<dd>This is like <b>new alias</b> except that the new command is defined as a procedure in the language's context, with regular argument list and body.</dd> 
<dt><i>diagramObject</i> <b>new attribute</b> <i>name</i> ?<i>key</i> <i>value</i>...?</dt> 
<dd>This method defines a new named attribute which can be used by graphical elements. The handling of the attribute by the processor is declared through the <i>key</i>/<i>value</i> pairs coming after the <i>name</i>. <p>The accepted keys and their meanings are:</p> </dd>
</dl> <dl> 
<dt><b>key</b></dt> 
<dd>The value of this key is the name of the key under which the attribute's value shall be stored in the attribute dictionary given to the drawing command after attribute processing is complete. <p>This key is optional. If it is not specified it defaults to the name of the attribute.</p> </dd> 
<dt><b>get</b></dt> 
<dd>The value of this key is a command prefix which will be invoked to retrieve the attribute's argument(s) from the command line. <p>This key is optional. If it is not specified a default is used which takes the single word after the attribute name as the attribute's value.</p> <p>The signature of the command prefix is</p> </dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>wordqueue</i></dt> 
<dd>Where <i>wordqueue</i> is the handle of a queue object conforming to the API of the queues provided by package <b>struct::queue</b>. This queue contains the not-yet-processed part of the attribute definitions, with one entry per word, with the first entry the word <i>after</i> name of the attribute. In other words, the attribute's name has already been removed from the queue. <p>The result of the command is the value of the attribute, which may have been taken from the queue, or not.</p> </dd>
</dl> <dl> 
<dt><b>transform</b></dt> 
<dd>The value of this key is a command prefix which will be invoked to transform the retrieved value (See <b>get</b>) into their final form. <p>This key is optional. If it is not specified no transformation is done. The signature of the command prefix is</p> </dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>value</i></dt> 
<dd>Where <i>value</i> is the value to transform. <p>The result of the command is the final value of the attribute.</p> </dd>
</dl> <dl> 
<dt><b>type</b></dt> 
<dd>The value of this key is a command prefix which will be invoked to validate the attribute's argument(s). <p>This key is optional. If it is not specified no validation is done.</p> <p>The signature of the command prefix is that of snit validation types. See the documentation of the <b>snit</b> package.</p> </dd> 
<dt><b>merge</b></dt> 
<dd>The value of this key is a command prefix which will be invoked to insert the transformed and validated attribute value into the dictionary of collected attributes. <p>This key is optional. If it is not specified a default merge is chosen, based on the data for key <b>aggregate</b>, see below. The signature of the command prefix is</p> </dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>value</i> <i>dict</i></dt> 
<dd>Where <i>value</i> is the value to insert, and <i>dict</i> the dictionary of attributes and values collected so far. <p>The result of the command is the new dictionary of attributes.</p> </dd>
</dl> <dl> 
<dt><b>aggregate</b></dt> 
<dd>The value of this key is a boolean flag. It has an effect if and only if the key <b>merge</b> was not specified. This key is optional. If it is not specified it defaults to <b>False</b>. <p>If the key is effective, the value of <b>False</b> means that the attribute's value is <i>set</i> into the dictionary using the value of key <i>key</i> (see above) as index, <i>overwriting</i> any previously specified value.</p> <p>If the key is effective, the value of <b>True</b> means that the attribute's value is <i>added</i> to the dictionary using the value of key <i>key</i> (see above) as index, <i>extending</i> any previously specified value. This means that the final value of the attribute as seen after processing will be a list of the collected values.</p> </dd> 
<dt><b>default</b></dt> 
<dd>The value of this key is a command prefix which will be invoked after collection of attributes has been completed and this attribute is in the list of required attributes for the drawing element (See argument <i>attributes</i> of method <b>new element</b>). <p>Note that the connection is made through the value of key <i>key</i>, not through the attribute name per se.</p> <p>Further note that this command prefix is invoked even if a user specified attribute value is present. This allows the command to go beyond simply setting defaults, it can calculate and store derived values as well.</p> <p>This key is optional. If an element requires this attribute, but <i>default</i> is not specified then nothing will be done.</p> <p>The signature of the command prefix is</p> </dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <b>init</b></dt> 
<dd>This method is run when the attribute is defined, its responsibility is to initialize anything in the language namespace for the attribute and default processing. <p>The result of this method is ignored.</p> </dd> 
<dt><b>cmdprefix</b> <b>fill</b> <i>varname</i></dt> 
<dd>This method is run to put defaults, or derived values into the attribute dictionary named by <i>varname</i>. This variable will be found in the calling context. <p>The result of this method is ignored.</p> </dd> 
<dt><b>cmdprefix</b> <b>set</b> <i>name</i> <i>value</i></dt> 
<dd>This method is run to push current a attribute value into the language namespace, to make it the new default. <p>The result of this method is ignored.</p> </dd>
</dl> <dl> 
<dt><b>linked</b></dt> 
<dd>This key is effective if and only if key <b>default</b> is not specified. In that case is supplies a default handling for <b>default</b>, linking the attribute to a variable in the language context. <p>The value for this key is a 2-element list containing the name of the variable to link to, and its initial value, in this order.</p> </dd>
</dl> <dl> 
<dt><i>diagramObject</i> <b>unknown attribute</b> <i>cmdprefix</i></dt> 
<dd>This method registers the command prefix with the subsystem processing the attributes for element commands, telling it to call it when it encounters an attribute it is unable to handle on its on. <p>It is allowed to register more than callback, these will be called in order of registration (i.e. first to last), until one of the callbacks accepts the current input. The command prefix is expected to conform to the following signature:</p> </dd>
</dl> <dl> 
<dt><b>cmdprefix</b> <i>wordqueue</i></dt> 
<dd>Where <i>wordqueue</i> is the handle of a queue object conforming to the API of the queues provided by package <b>struct::queue</b>. This queue contains the not-yet-processed part of the attribute definitions, with one entry per word, with the first entry the name of the attribute which could not be processed. <p>The results of the command has to be a boolean value where <b>True</b> signals that this callback has accepted the attribute, processed it, and the new state of the <i>wordqueue</i> is where the general processing shall continue.</p> <p>Given the signature the command has basically two ways of handling (rewriting) the attributes it recognizes:</p> </dd>
</dl> <dl> 
<dt>[1]</dt> 
<dd>Replace the attribute (and arguments) with a different attribute and arguments.</dd> 
<dt>[2]</dt> 
<dd>Push additional words in front to get the general processing unstuck.</dd>
</dl> <dl> 
<dt><i>diagramObject</i> <b>draw</b> <i>script</i></dt> 
<dd>This method runs the given <i>script</i> in the context of the drawing language definitions. See section <b>Language Reference</b> for details on the available commands. <p><i>Note</i> that <i>script</i> is <i>trusted</i>. It is executed in the current interpreter with access to its full abilities. For the execution of untrusted diagram scripts this interpreter should be a safe one.</p> </dd>
</dl> <h2>LANGUAGE REFERENCE</h2> <h3>ELEMENTS</h3>
<p>This section lists the commands for the predefined drawing elements, aka shapes. These commands are all defined in the language's context. All commands of this section return the handle of the newly created element as their result. This handle also exists as a command which can be used to query the element for its corners (names, values). See section <b>Miscellaneous Commands</b>. IMAGE: figure-02-basic-shapes</p>
<dl> 
<dt><b>arc</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-arc An open element with the corresponding corners, i.e. &quot;start&quot;, &quot;end&quot;, and &quot;center&quot;. Note however that it also has the compass rose of closed elements as its corners, with the center of the arc's circle as the center of the compass and the other points on the circle the arc is part of. It handles the attributes</dd>
</dl> <dl> 
<dt><b>anchor</b> <i>name</i></dt> 
 
<dt><b>ljust</b></dt> 
 
<dt><b>rjust</b></dt> 
 
<dt><b>above</b></dt> 
 
<dt><b>below</b></dt> 
<dd>IMAGE: figure-22-text-anchoring-3 Specifies the anchor of the text which is to be placed at the element's center, by name. I.e. this attribute defines the text's position relative to the element's center. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>anchor</b>, which itself defaults to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm]. The commands without arguments are all shorthands with the anchor implied. Note that they do not combine, only the last is used. For comined directions the main attribute command, <b>anchor</b> has to be used.</dd>
</dl> <dl> 
<dt><b>ljust</b></dt> 
<dd>&quot;anchor west&quot;</dd> 
<dt><b>rjust</b></dt> 
<dd>&quot;anchor east&quot;</dd> 
<dt><b>above</b></dt> 
<dd>&quot;anchor south&quot;</dd> 
<dt><b>below</b></dt> 
<dd>&quot;anchor north&quot;</dd>
</dl> <dl> 
<dt><b>clockwise</b></dt> 
 
<dt><b>cw</b></dt> 
<dd>Specifies the direction of the <b>arc</b> element, here going clockwise. The complementary attribute is <b>counterclockwise</b>. If not specified the system falls back to the value taken from the language variable <b>clockwise</b>, which itself defaults to <b>false</b>, for counter-clockwise direction.</dd> 
<dt><b>color</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linecolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>counterclockwise</b></dt> 
 
<dt><b>ccw</b></dt> 
<dd>Specifies the direction of the <b>arc</b> element, here counter-clockwise. The complementary attribute is <b>clockwise</b>. If not specified the system falls back to the value taken from the language variable <b>clockwise</b>, which itself defaults to <b>false</b>, for counter-clockwise direction.</dd> 
<dt><b>fillcolor</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the inside of the element. If not specified the system falls back to the value taken from the language variable <b>fillcolor</b>, which itself defaults to the empty string, signaling &quot;no filling&quot;.</dd> 
<dt><b>from</b> <i>location</i></dt> 
<dd>Specifies the location where the <b>arc</b> element begins. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>justify</b> <b>left</b>|<b>center</b>|<b>right</b></dt> 
<dd>Specifies how multi-line text associated with the element is positioned within its box. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>justify</b>, which itself defaults to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>radius</b> <i>length</i></dt> 
<dd>Specifies the radius of the <b>arc</b> element, or rather, the radius of the circle the shown arc is a part of. If not specified the system falls back to the value taken from the language variable <b>arcradius</b>, which itself defaults to the pixel equivalent of <b>1 cm</b>.</dd> 
<dt><b>stroke</b> <i>width</i></dt> 
<dd>IMAGE: figure-20-style-stroke Specifies the width of the lines drawn for the the element, in pixels. If not specified the system falls back to the value taken from the language variable <b>linewidth</b>, which itself defaults to <b>1</b>.</dd> 
<dt><b>style</b> <i>spec</i></dt> 
<dd>IMAGE: figure-18-style-dash Specifies the style used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linestyle</b>, which itself defaults to <b>solid</b> lines. The legal values are all those accepted by <i>Tk_GetDash</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetDash.htm], and additionally all which are listed below:</dd>
</dl> <dl> 
<dt><b>solid</b>, empty string</dt> 
<dd>Draw solid line.</dd> 
<dt><b>dash</b>, <b>dashed</b>, <b>-</b></dt> 
<dd>Draw a dashed line.</dd> 
<dt><b>dot</b>, <b>dotted</b>, <b>.</b></dt> 
<dd>Draw a dotted line.</dd> 
<dt><b>dash-dot</b>, <b>-.</b></dt> 
<dd>Draw a dash-dotted line</dd> 
<dt><b>dash-dot-dot</b>, <b>-..</b></dt> 
<dd>Draw a dash-dot-dotted line.</dd>
<dd>Note that the values &quot;solid&quot;, &quot;dot(ted)&quot;, &quot;dash(ed)&quot;, &quot;dash-dot&quot;, and &quot;dash-dot-dot&quot; are all accepted as shorthands for the <b>style</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>text</b> <i>string</i></dt> 
<dd>Specifies the text to associate with the element. Defaults to nothing. When specified multiple times the actually shown text is the concatenation of the individual strings, vertically stacked, with the first string specified being the topmost element.</dd> 
<dt><b>textcolor</b> <i>spec</i></dt> 
<dd>Specifies the color used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textcolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>textfont</b> <i>spec</i></dt> 
<dd>Specifies the font used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textfont</b>, which itself defaults to <b>Helvetica 12pt</b>.</dd> 
<dt><b>to</b> <i>location</i></dt> 
<dd>Specifies the location where the <b>arc</b> element ends. Defaults to a location such that a 90-degree arc is drawn in the chosen direction, starting at <b>from</b>.</dd>
</dl> <dl> 
<dt><b>arrow</b> <i>attr</i>...</dt> 
 
<dt><b>--&gt;</b> <i>attr</i>...</dt> 
 
<dt><b>&lt;--&gt;</b> <i>attr</i>...</dt> 
 
<dt><b>&lt;--&gt;</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-arrow An alias for the <b>line</b> element (see below), with the attribute <b>arrowhead</b> preset to <b>-&gt;</b>, <b>&lt;-&gt;</b>, or <b>&lt;-</b>. The <b>arrow</b> is equivalent to <b>--&gt;</b>.</dd> 
<dt><b>block</b> <i>script</i> <i>attr</i>...</dt> 
<dd>A closed element with the corresponding corners, i.e. the eight directions of the compass rose, and &quot;center&quot;. The main effect is the aggregration of all elements created by the <i>script</i> into one element. This also means that while the elements created by the script are visible in the element history while the script is executing, afterward the history contains only the block itself, and not the elements it is composed of. <p>The script has access to the current state of all variables in the language context. Any changes to the variables will be reverted after execution of the block. However, also, any variables set in the script will be exported as corners of the element, allowing users to define their own named locations in the block.</p> <p>Regarding the layout mechanism any changes made by the script are reverted after the element is done. In other words, a block is an implicit <b>group</b>.</p> <p>Blocks handle all attributes, propgating their settings into the script as the default values active during script execution.</p> </dd> 
<dt><b>box</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-box A closed element with the corresponding corners, i.e. the eight directions of the compass rose, and &quot;center&quot;. It handles the attributes</dd>
</dl> <dl> 
<dt><b>anchor</b> <i>name</i></dt> 
 
<dt><b>ljust</b></dt> 
 
<dt><b>rjust</b></dt> 
 
<dt><b>above</b></dt> 
 
<dt><b>below</b></dt> 
<dd>IMAGE: figure-22-text-anchoring-3 Specifies the anchor of the text which is to be placed at the element's center, by name. I.e. this attribute defines the text's position relative to the element's center. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>anchor</b>, which itself defaults to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm]. The commands without arguments are all shorthands with the anchor implied. Note that they do not combine, only the last is used. For comined directions the main attribute command, <b>anchor</b> has to be used.</dd>
</dl> <dl> 
<dt><b>ljust</b></dt> 
<dd>&quot;anchor west&quot;</dd> 
<dt><b>rjust</b></dt> 
<dd>&quot;anchor east&quot;</dd> 
<dt><b>above</b></dt> 
<dd>&quot;anchor south&quot;</dd> 
<dt><b>below</b></dt> 
<dd>&quot;anchor north&quot;</dd>
</dl> <dl> 
<dt><b>at</b> <i>location</i></dt> 
<dd>Specifies the location of the element's corner named by the attribute <b>with</b>. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>color</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linecolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>fillcolor</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the inside of the element. If not specified the system falls back to the value taken from the language variable <b>fillcolor</b>, which itself defaults to the empty string, signaling &quot;no filling&quot;.</dd> 
<dt><b>height</b> <i>length</i></dt> 
 
<dt><b>ht</b> <i>length</i></dt> 
<dd>Specifies the height of the element. If not specified the system falls back to the value taken from the language variable <b>boxheight</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>justify</b> <b>left</b>|<b>center</b>|<b>right</b></dt> 
<dd>Specifies how multi-line text associated with the element is positioned within its box. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>justify</b>, which itself defaults to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>slant</b> <i>angle</i></dt> 
<dd>Specifies the angle by which the <b>box</b> element is slanted, in degrees. If not specified the system falls back to the value taken from the language variable <b>slant</b>, which itself defaults to <b>90</b>, i.e. vertical, no slant. 0 degrees is slanting straight east, pointing to the right. 90 degrees is slanting to the north, pointing straight up.</dd> 
<dt><b>stroke</b> <i>width</i></dt> 
<dd>IMAGE: figure-20-style-stroke Specifies the width of the lines drawn for the the element, in pixels. If not specified the system falls back to the value taken from the language variable <b>linewidth</b>, which itself defaults to <b>1</b>.</dd> 
<dt><b>style</b> <i>spec</i></dt> 
<dd>IMAGE: figure-18-style-dash Specifies the style used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linestyle</b>, which itself defaults to <b>solid</b> lines. The legal values are all those accepted by <i>Tk_GetDash</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetDash.htm], and additionally all which are listed below:</dd>
</dl> <dl> 
<dt><b>solid</b>, empty string</dt> 
<dd>Draw solid line.</dd> 
<dt><b>dash</b>, <b>dashed</b>, <b>-</b></dt> 
<dd>Draw a dashed line.</dd> 
<dt><b>dot</b>, <b>dotted</b>, <b>.</b></dt> 
<dd>Draw a dotted line.</dd> 
<dt><b>dash-dot</b>, <b>-.</b></dt> 
<dd>Draw a dash-dotted line</dd> 
<dt><b>dash-dot-dot</b>, <b>-..</b></dt> 
<dd>Draw a dash-dot-dotted line.</dd>
<dd>Note that the values &quot;solid&quot;, &quot;dot(ted)&quot;, &quot;dash(ed)&quot;, &quot;dash-dot&quot;, and &quot;dash-dot-dot&quot; are all accepted as shorthands for the <b>style</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>text</b> <i>string</i></dt> 
<dd>Specifies the text to associate with the element. Defaults to nothing. When specified multiple times the actually shown text is the concatenation of the individual strings, vertically stacked, with the first string specified being the topmost element.</dd> 
<dt><b>textcolor</b> <i>spec</i></dt> 
<dd>Specifies the color used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textcolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>textfont</b> <i>spec</i></dt> 
<dd>Specifies the font used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textfont</b>, which itself defaults to <b>Helvetica 12pt</b>.</dd> 
<dt><b>width</b> <i>length</i></dt> 
 
<dt><b>wid</b> <i>length</i></dt> 
<dd>Specifies the width of the element. If not specified the system falls back to the value taken from the language variable <b>boxwidth</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>with</b> <i>corner</i></dt> 
<dd>Specifies the corner of the element to place at the location given by the attribute <b>at</b>. Defaults to the current corner as maintained by the layouting system, except if the value for <b>at</b> was specified by the user. In that case it defaults to <b>center</b>.</dd>
</dl> <dl> 
<dt><b>circle</b> <i>attr</i>...</dt> 
 
<dt><b>O</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-circle A closed element with the corresponding corners, i.e. the eight directions of the compass rose, and &quot;center&quot;. It handles the attributes</dd>
</dl> <dl> 
<dt><b>anchor</b> <i>name</i></dt> 
 
<dt><b>ljust</b></dt> 
 
<dt><b>rjust</b></dt> 
 
<dt><b>above</b></dt> 
 
<dt><b>below</b></dt> 
<dd>IMAGE: figure-22-text-anchoring-3 Specifies the anchor of the text which is to be placed at the element's center, by name. I.e. this attribute defines the text's position relative to the element's center. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>anchor</b>, which itself defaults to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm]. The commands without arguments are all shorthands with the anchor implied. Note that they do not combine, only the last is used. For comined directions the main attribute command, <b>anchor</b> has to be used.</dd>
</dl> <dl> 
<dt><b>ljust</b></dt> 
<dd>&quot;anchor west&quot;</dd> 
<dt><b>rjust</b></dt> 
<dd>&quot;anchor east&quot;</dd> 
<dt><b>above</b></dt> 
<dd>&quot;anchor south&quot;</dd> 
<dt><b>below</b></dt> 
<dd>&quot;anchor north&quot;</dd>
</dl> <dl> 
<dt><b>at</b> <i>location</i></dt> 
<dd>Specifies the location of the element's corner named by the attribute <b>with</b>. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>color</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linecolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>diameter</b> <i>length</i></dt> 
 
<dt><b>diam</b> <i>length</i></dt> 
<dd>Specifies the diameter of the <b>circle</b> element, as an alternative way to specify its <b>radius</b>. Effective if and only if the radius was not specified. I.e. if both diameter and radius are specified then the radius infomration has precendence. This attribute has no default, because the defaults are taken from the radius.</dd> 
<dt><b>fillcolor</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the inside of the element. If not specified the system falls back to the value taken from the language variable <b>fillcolor</b>, which itself defaults to the empty string, signaling &quot;no filling&quot;.</dd> 
<dt><b>justify</b> <b>left</b>|<b>center</b>|<b>right</b></dt> 
<dd>Specifies how multi-line text associated with the element is positioned within its box. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>justify</b>, which itself defaults to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>radius</b> <i>length</i></dt> 
 
<dt><b>rad</b> <i>length</i></dt> 
<dd>Specifies the radius of the <b>circle</b> element. If not specified the system falls back to the value taken from the language variable <b>circleradius</b>, which itself defaults to the pixel equivalent of <b>1 cm</b>.</dd> 
<dt><b>stroke</b> <i>width</i></dt> 
<dd>IMAGE: figure-20-style-stroke Specifies the width of the lines drawn for the the element, in pixels. If not specified the system falls back to the value taken from the language variable <b>linewidth</b>, which itself defaults to <b>1</b>.</dd> 
<dt><b>style</b> <i>spec</i></dt> 
<dd>IMAGE: figure-18-style-dash Specifies the style used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linestyle</b>, which itself defaults to <b>solid</b> lines. The legal values are all those accepted by <i>Tk_GetDash</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetDash.htm], and additionally all which are listed below:</dd>
</dl> <dl> 
<dt><b>solid</b>, empty string</dt> 
<dd>Draw solid line.</dd> 
<dt><b>dash</b>, <b>dashed</b>, <b>-</b></dt> 
<dd>Draw a dashed line.</dd> 
<dt><b>dot</b>, <b>dotted</b>, <b>.</b></dt> 
<dd>Draw a dotted line.</dd> 
<dt><b>dash-dot</b>, <b>-.</b></dt> 
<dd>Draw a dash-dotted line</dd> 
<dt><b>dash-dot-dot</b>, <b>-..</b></dt> 
<dd>Draw a dash-dot-dotted line.</dd>
<dd>Note that the values &quot;solid&quot;, &quot;dot(ted)&quot;, &quot;dash(ed)&quot;, &quot;dash-dot&quot;, and &quot;dash-dot-dot&quot; are all accepted as shorthands for the <b>style</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>text</b> <i>string</i></dt> 
<dd>Specifies the text to associate with the element. Defaults to nothing. When specified multiple times the actually shown text is the concatenation of the individual strings, vertically stacked, with the first string specified being the topmost element.</dd> 
<dt><b>textcolor</b> <i>spec</i></dt> 
<dd>Specifies the color used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textcolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>textfont</b> <i>spec</i></dt> 
<dd>Specifies the font used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textfont</b>, which itself defaults to <b>Helvetica 12pt</b>.</dd> 
<dt><b>with</b> <i>corner</i></dt> 
<dd>Specifies the corner of the element to place at the location given by the attribute <b>at</b>. Defaults to the current corner as maintained by the layouting system, except if the value for <b>at</b> was specified by the user. In that case it defaults to <b>center</b>.</dd>
</dl> <dl> 
<dt><b>diamond</b> <i>attr</i>...</dt> 
 
<dt><b>&lt;&gt;</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-diamond A closed element with the corresponding corners, i.e. the eight directions of the compass rose, and &quot;center&quot;. It handles the attributes</dd>
</dl> <dl> 
<dt><b>anchor</b> <i>name</i></dt> 
 
<dt><b>ljust</b></dt> 
 
<dt><b>rjust</b></dt> 
 
<dt><b>above</b></dt> 
 
<dt><b>below</b></dt> 
<dd>IMAGE: figure-22-text-anchoring-3 Specifies the anchor of the text which is to be placed at the element's center, by name. I.e. this attribute defines the text's position relative to the element's center. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>anchor</b>, which itself defaults to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm]. The commands without arguments are all shorthands with the anchor implied. Note that they do not combine, only the last is used. For comined directions the main attribute command, <b>anchor</b> has to be used.</dd>
</dl> <dl> 
<dt><b>ljust</b></dt> 
<dd>&quot;anchor west&quot;</dd> 
<dt><b>rjust</b></dt> 
<dd>&quot;anchor east&quot;</dd> 
<dt><b>above</b></dt> 
<dd>&quot;anchor south&quot;</dd> 
<dt><b>below</b></dt> 
<dd>&quot;anchor north&quot;</dd>
</dl> <dl> 
<dt><b>aspect</b> <i>number</i></dt> 
<dd>Specifies the aspect ratio, i.e ratio of width to height, of the <b>diamond</b> element. The manner in which a default is calculated when not specified also depends on the specifications of the attributes <b>width</b> and <b>height</b>, if any. <p>If both <b>width</b>, and <b>height</b> are specified then any specification of <b>aspect</b> is ignored, as it is implicitly defined in the width and height as well, and this takes precedence. A missing specification is ignored in that case well, i.e. no defaults are required.</p> <p>If the <b>aspect</b> is specified, and one of the attributes <b>width</b> or <b>height</b>, then the missing attribute is calculated from the two which are specified. No defaults are required for these cases either.</p> <p>If only one of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>aspect</b>, the value taken from the language variable <b>diamondaspect</b>, which itselfs defaults to <b>2</b>.</p> <p>If none of of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>width</b>, the value taken from the language variable <b>boxwidth</b>, which itselfs defaults to the pixel equivalent of <b>2 cm</b>. For the aspect it uses either the user-specified value or the default taken as described in the previous paragraph.</p> </dd> 
<dt><b>at</b> <i>location</i></dt> 
<dd>Specifies the location of the element's corner named by the attribute <b>with</b>. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>color</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linecolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>fillcolor</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the inside of the element. If not specified the system falls back to the value taken from the language variable <b>fillcolor</b>, which itself defaults to the empty string, signaling &quot;no filling&quot;.</dd> 
<dt><b>height</b> <i>length</i></dt> 
<dd>Specifies the height of the <b>diamond</b> element. The manner in which a default is calculated when not specified also depends on the specifications of the attributes <b>aspect</b> and <b>width</b>, if any. <p>If both <b>width</b>, and <b>height</b> are specified then any specification of <b>aspect</b> is ignored, as it is implicitly defined in the width and height as well, and this takes precedence. A missing specification is ignored in that case well, i.e. no defaults are required.</p> <p>If the <b>aspect</b> is specified, and one of the attributes <b>width</b> or <b>height</b>, then the missing attribute is calculated from the two which are specified. No defaults are required for these cases either.</p> <p>If only one of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>aspect</b>, the value taken from the language variable <b>diamondaspect</b>, which itselfs defaults to <b>2</b>.</p> <p>If none of of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>width</b>, the value taken from the language variable <b>boxwidth</b>, which itselfs defaults to the pixel equivalent of <b>2 cm</b>. For the aspect it uses either the user-specified value or the default taken as described in the previous paragraph.</p> </dd> 
<dt><b>justify</b> <b>left</b>|<b>center</b>|<b>right</b></dt> 
<dd>Specifies how multi-line text associated with the element is positioned within its box. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>justify</b>, which itself defaults to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>stroke</b> <i>width</i></dt> 
<dd>IMAGE: figure-20-style-stroke Specifies the width of the lines drawn for the the element, in pixels. If not specified the system falls back to the value taken from the language variable <b>linewidth</b>, which itself defaults to <b>1</b>.</dd> 
<dt><b>style</b> <i>spec</i></dt> 
<dd>IMAGE: figure-18-style-dash Specifies the style used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linestyle</b>, which itself defaults to <b>solid</b> lines. The legal values are all those accepted by <i>Tk_GetDash</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetDash.htm], and additionally all which are listed below:</dd>
</dl> <dl> 
<dt><b>solid</b>, empty string</dt> 
<dd>Draw solid line.</dd> 
<dt><b>dash</b>, <b>dashed</b>, <b>-</b></dt> 
<dd>Draw a dashed line.</dd> 
<dt><b>dot</b>, <b>dotted</b>, <b>.</b></dt> 
<dd>Draw a dotted line.</dd> 
<dt><b>dash-dot</b>, <b>-.</b></dt> 
<dd>Draw a dash-dotted line</dd> 
<dt><b>dash-dot-dot</b>, <b>-..</b></dt> 
<dd>Draw a dash-dot-dotted line.</dd>
<dd>Note that the values &quot;solid&quot;, &quot;dot(ted)&quot;, &quot;dash(ed)&quot;, &quot;dash-dot&quot;, and &quot;dash-dot-dot&quot; are all accepted as shorthands for the <b>style</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>text</b> <i>string</i></dt> 
<dd>Specifies the text to associate with the element. Defaults to nothing. When specified multiple times the actually shown text is the concatenation of the individual strings, vertically stacked, with the first string specified being the topmost element.</dd> 
<dt><b>textcolor</b> <i>spec</i></dt> 
<dd>Specifies the color used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textcolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>textfont</b> <i>spec</i></dt> 
<dd>Specifies the font used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textfont</b>, which itself defaults to <b>Helvetica 12pt</b>.</dd> 
<dt><b>width</b> <i>length</i></dt> 
<dd>Specifies the width of the <b>diamond</b> element. The manner in which a default is calculated when not specified also depends on the specifications of the attributes <b>aspect</b> and <b>height</b>, if any. <p>If both <b>width</b>, and <b>height</b> are specified then any specification of <b>aspect</b> is ignored, as it is implicitly defined in the width and height as well, and this takes precedence. A missing specification is ignored in that case well, i.e. no defaults are required.</p> <p>If the <b>aspect</b> is specified, and one of the attributes <b>width</b> or <b>height</b>, then the missing attribute is calculated from the two which are specified. No defaults are required for these cases either.</p> <p>If only one of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>aspect</b>, the value taken from the language variable <b>diamondaspect</b>, which itselfs defaults to <b>2</b>.</p> <p>If none of of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>width</b>, the value taken from the language variable <b>boxwidth</b>, which itselfs defaults to the pixel equivalent of <b>2 cm</b>. For the aspect it uses either the user-specified value or the default taken as described in the previous paragraph.</p> </dd> 
<dt><b>with</b> <i>corner</i></dt> 
<dd>Specifies the corner of the element to place at the location given by the attribute <b>at</b>. Defaults to the current corner as maintained by the layouting system, except if the value for <b>at</b> was specified by the user. In that case it defaults to <b>center</b>.</dd>
</dl> <dl> 
<dt><b>drum</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-drum A closed element with the corresponding corners, i.e. the eight directions of the compass rose, and &quot;center&quot;. It handles the attributes</dd>
</dl> <dl> 
<dt><b>anchor</b> <i>name</i></dt> 
 
<dt><b>ljust</b></dt> 
 
<dt><b>rjust</b></dt> 
 
<dt><b>above</b></dt> 
 
<dt><b>below</b></dt> 
<dd>IMAGE: figure-22-text-anchoring-3 Specifies the anchor of the text which is to be placed at the element's center, by name. I.e. this attribute defines the text's position relative to the element's center. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>anchor</b>, which itself defaults to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm]. The commands without arguments are all shorthands with the anchor implied. Note that they do not combine, only the last is used. For comined directions the main attribute command, <b>anchor</b> has to be used.</dd>
</dl> <dl> 
<dt><b>ljust</b></dt> 
<dd>&quot;anchor west&quot;</dd> 
<dt><b>rjust</b></dt> 
<dd>&quot;anchor east&quot;</dd> 
<dt><b>above</b></dt> 
<dd>&quot;anchor south&quot;</dd> 
<dt><b>below</b></dt> 
<dd>&quot;anchor north&quot;</dd>
</dl> <dl> 
<dt><b>aspect</b> <i>number</i></dt> 
<dd>Specifies the aspect ratio, i.e ratio of width to height, of the ellipses which are used to draw the top and bottom of the <b>drum</b> element. If not specified the system falls back to the value taken from the language variable <b>drumaspect</b>, which itself defaults to <b>0.35</b>.</dd> 
<dt><b>at</b> <i>location</i></dt> 
<dd>Specifies the location of the element's corner named by the attribute <b>with</b>. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>color</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linecolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>fillcolor</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the inside of the element. If not specified the system falls back to the value taken from the language variable <b>fillcolor</b>, which itself defaults to the empty string, signaling &quot;no filling&quot;.</dd> 
<dt><b>height</b> <i>length</i></dt> 
 
<dt><b>ht</b> <i>length</i></dt> 
<dd>Specifies the height of the element. If not specified the system falls back to the value taken from the language variable <b>boxheight</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>justify</b> <b>left</b>|<b>center</b>|<b>right</b></dt> 
<dd>Specifies how multi-line text associated with the element is positioned within its box. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>justify</b>, which itself defaults to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>stroke</b> <i>width</i></dt> 
<dd>IMAGE: figure-20-style-stroke Specifies the width of the lines drawn for the the element, in pixels. If not specified the system falls back to the value taken from the language variable <b>linewidth</b>, which itself defaults to <b>1</b>.</dd> 
<dt><b>style</b> <i>spec</i></dt> 
<dd>IMAGE: figure-18-style-dash Specifies the style used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linestyle</b>, which itself defaults to <b>solid</b> lines. The legal values are all those accepted by <i>Tk_GetDash</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetDash.htm], and additionally all which are listed below:</dd>
</dl> <dl> 
<dt><b>solid</b>, empty string</dt> 
<dd>Draw solid line.</dd> 
<dt><b>dash</b>, <b>dashed</b>, <b>-</b></dt> 
<dd>Draw a dashed line.</dd> 
<dt><b>dot</b>, <b>dotted</b>, <b>.</b></dt> 
<dd>Draw a dotted line.</dd> 
<dt><b>dash-dot</b>, <b>-.</b></dt> 
<dd>Draw a dash-dotted line</dd> 
<dt><b>dash-dot-dot</b>, <b>-..</b></dt> 
<dd>Draw a dash-dot-dotted line.</dd>
<dd>Note that the values &quot;solid&quot;, &quot;dot(ted)&quot;, &quot;dash(ed)&quot;, &quot;dash-dot&quot;, and &quot;dash-dot-dot&quot; are all accepted as shorthands for the <b>style</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>text</b> <i>string</i></dt> 
<dd>Specifies the text to associate with the element. Defaults to nothing. When specified multiple times the actually shown text is the concatenation of the individual strings, vertically stacked, with the first string specified being the topmost element.</dd> 
<dt><b>textcolor</b> <i>spec</i></dt> 
<dd>Specifies the color used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textcolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>textfont</b> <i>spec</i></dt> 
<dd>Specifies the font used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textfont</b>, which itself defaults to <b>Helvetica 12pt</b>.</dd> 
<dt><b>width</b> <i>length</i></dt> 
 
<dt><b>wid</b> <i>length</i></dt> 
<dd>Specifies the width of the element. If not specified the system falls back to the value taken from the language variable <b>boxwidth</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>with</b> <i>corner</i></dt> 
<dd>Specifies the corner of the element to place at the location given by the attribute <b>at</b>. Defaults to the current corner as maintained by the layouting system, except if the value for <b>at</b> was specified by the user. In that case it defaults to <b>center</b>.</dd>
</dl> <dl> 
<dt><b>ellipse</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-ellipse A closed element with the corresponding corners, i.e. the eight directions of the compass rose, and &quot;center&quot;. It handles the attributes</dd>
</dl> <dl> 
<dt><b>anchor</b> <i>name</i></dt> 
 
<dt><b>ljust</b></dt> 
 
<dt><b>rjust</b></dt> 
 
<dt><b>above</b></dt> 
 
<dt><b>below</b></dt> 
<dd>IMAGE: figure-22-text-anchoring-3 Specifies the anchor of the text which is to be placed at the element's center, by name. I.e. this attribute defines the text's position relative to the element's center. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>anchor</b>, which itself defaults to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm]. The commands without arguments are all shorthands with the anchor implied. Note that they do not combine, only the last is used. For comined directions the main attribute command, <b>anchor</b> has to be used.</dd>
</dl> <dl> 
<dt><b>ljust</b></dt> 
<dd>&quot;anchor west&quot;</dd> 
<dt><b>rjust</b></dt> 
<dd>&quot;anchor east&quot;</dd> 
<dt><b>above</b></dt> 
<dd>&quot;anchor south&quot;</dd> 
<dt><b>below</b></dt> 
<dd>&quot;anchor north&quot;</dd>
</dl> <dl> 
<dt><b>at</b> <i>location</i></dt> 
<dd>Specifies the location of the element's corner named by the attribute <b>with</b>. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>color</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linecolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>fillcolor</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the inside of the element. If not specified the system falls back to the value taken from the language variable <b>fillcolor</b>, which itself defaults to the empty string, signaling &quot;no filling&quot;.</dd> 
<dt><b>height</b> <i>length</i></dt> 
 
<dt><b>ht</b> <i>length</i></dt> 
<dd>Specifies the height of the element. If not specified the system falls back to the value taken from the language variable <b>boxheight</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>justify</b> <b>left</b>|<b>center</b>|<b>right</b></dt> 
<dd>Specifies how multi-line text associated with the element is positioned within its box. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>justify</b>, which itself defaults to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>stroke</b> <i>width</i></dt> 
<dd>IMAGE: figure-20-style-stroke Specifies the width of the lines drawn for the the element, in pixels. If not specified the system falls back to the value taken from the language variable <b>linewidth</b>, which itself defaults to <b>1</b>.</dd> 
<dt><b>style</b> <i>spec</i></dt> 
<dd>IMAGE: figure-18-style-dash Specifies the style used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linestyle</b>, which itself defaults to <b>solid</b> lines. The legal values are all those accepted by <i>Tk_GetDash</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetDash.htm], and additionally all which are listed below:</dd>
</dl> <dl> 
<dt><b>solid</b>, empty string</dt> 
<dd>Draw solid line.</dd> 
<dt><b>dash</b>, <b>dashed</b>, <b>-</b></dt> 
<dd>Draw a dashed line.</dd> 
<dt><b>dot</b>, <b>dotted</b>, <b>.</b></dt> 
<dd>Draw a dotted line.</dd> 
<dt><b>dash-dot</b>, <b>-.</b></dt> 
<dd>Draw a dash-dotted line</dd> 
<dt><b>dash-dot-dot</b>, <b>-..</b></dt> 
<dd>Draw a dash-dot-dotted line.</dd>
<dd>Note that the values &quot;solid&quot;, &quot;dot(ted)&quot;, &quot;dash(ed)&quot;, &quot;dash-dot&quot;, and &quot;dash-dot-dot&quot; are all accepted as shorthands for the <b>style</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>text</b> <i>string</i></dt> 
<dd>Specifies the text to associate with the element. Defaults to nothing. When specified multiple times the actually shown text is the concatenation of the individual strings, vertically stacked, with the first string specified being the topmost element.</dd> 
<dt><b>textcolor</b> <i>spec</i></dt> 
<dd>Specifies the color used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textcolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>textfont</b> <i>spec</i></dt> 
<dd>Specifies the font used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textfont</b>, which itself defaults to <b>Helvetica 12pt</b>.</dd> 
<dt><b>width</b> <i>length</i></dt> 
 
<dt><b>wid</b> <i>length</i></dt> 
<dd>Specifies the width of the element. If not specified the system falls back to the value taken from the language variable <b>boxwidth</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>with</b> <i>corner</i></dt> 
<dd>Specifies the corner of the element to place at the location given by the attribute <b>at</b>. Defaults to the current corner as maintained by the layouting system, except if the value for <b>at</b> was specified by the user. In that case it defaults to <b>center</b>.</dd>
</dl> <dl> 
<dt><b>line</b> <i>attr</i>...</dt> 
 
<dt><b>--</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-line An open element with the corresponding corners, i.e. &quot;start&quot;, &quot;end&quot;, and &quot;center&quot;. It handles the attributes</dd>
</dl> <dl> 
<dt><b>anchor</b> <i>name</i></dt> 
 
<dt><b>ljust</b></dt> 
 
<dt><b>rjust</b></dt> 
 
<dt><b>above</b></dt> 
 
<dt><b>below</b></dt> 
<dd>IMAGE: figure-22-text-anchoring-3 Specifies the anchor of the text which is to be placed at the element's center, by name. I.e. this attribute defines the text's position relative to the element's center. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>anchor</b>, which itself defaults to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm]. The commands without arguments are all shorthands with the anchor implied. Note that they do not combine, only the last is used. For comined directions the main attribute command, <b>anchor</b> has to be used.</dd>
</dl> <dl> 
<dt><b>ljust</b></dt> 
<dd>&quot;anchor west&quot;</dd> 
<dt><b>rjust</b></dt> 
<dd>&quot;anchor east&quot;</dd> 
<dt><b>above</b></dt> 
<dd>&quot;anchor south&quot;</dd> 
<dt><b>below</b></dt> 
<dd>&quot;anchor north&quot;</dd>
</dl> <dl> 
<dt><b>arrowhead</b> <i>spec</i></dt> 
<dd>IMAGE: figure-19-style-arrowheads Specifies where to draw arrowheads on the <b>line</b> element, at the beginning or end, at both ends, or none. If not specified the system falls back to the value taken from the language variable <b>arrowhead</b>, which itself defaults to <b>none</b>. The legal values are</dd>
</dl> <dl> 
<dt><b>none</b>, <b>-</b></dt> 
<dd>Draw no arrowheads, at neither end of the line.</dd> 
<dt><b>start</b>, <b>first</b>, <b>&lt;-</b></dt> 
<dd>Draw an arrowhead at the beginning of the line, but not at its end.</dd> 
<dt><b>end</b>, <b>last</b>, <b>-&gt;</b></dt> 
<dd>Draw an arrowhead at the end of the line, but not at its beginning.</dd> 
<dt><b>both</b>, <b>&lt;-&gt;</b></dt> 
<dd>Draw arrowheads at both ends of the line.</dd>
<dd>Note that the values &quot;start&quot;, &quot;end&quot;, &quot;-&quot;, &quot;-&gt;&quot;, &quot;&lt;-&quot;, and &quot;&lt;-&gt;&quot; are all accepted as shorthands for the <b>arrowhead</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>at</b> <i>location</i></dt> 
<dd><b>Line</b> elements are normally positioned absolutely, using the locations specified through the attributes <b>from</b>, <b>then</b>, and <b>to</b>. If <b>at</b> is specified however then these positions are translated a last time, moving the line's corner named by the attribute <b>with</b> to the location given by this attribute.</dd> 
<dt><b>chop</b> ?<i>length</i>?</dt> 
<dd>Specifies the length of the <b>line</b> element to remove from the beginning and/or end. Defaults to nothing. If specified once the chopping applies to both beginning and end of the line. If specified twice or more the last two specifications are used, and applied to beginning and end of the line, in this order. Whenever the attribute is specified without an explicit length, the system falls back to the value taken from the language variable <b>circleradius</b>, which itself defaults to the pixel equivalent of <b>1 cm</b></dd> 
<dt><b>color</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linecolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>fillcolor</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the inside of the element. If not specified the system falls back to the value taken from the language variable <b>fillcolor</b>, which itself defaults to the empty string, signaling &quot;no filling&quot;.</dd> 
<dt><b>from</b> <i>location</i></dt> 
<dd>Specifies the location where the <b>line</b> element begins. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>justify</b> <b>left</b>|<b>center</b>|<b>right</b></dt> 
<dd>Specifies how multi-line text associated with the element is positioned within its box. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>justify</b>, which itself defaults to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>noturn</b></dt> 
<dd>Specifies that the direction of <b>line</b> element at its end is not propagated to the layout management. If not specified the direction of the line becomes the new direction the layout.</dd> 
<dt><b>smooth</b></dt> 
<dd>Specifies the use of bezier splines for the <b>line</b> element. If not specified lines are drawn exactly through the specified waypoints, without any smooth curves.</dd> 
<dt><b>stroke</b> <i>width</i></dt> 
<dd>IMAGE: figure-20-style-stroke Specifies the width of the lines drawn for the the element, in pixels. If not specified the system falls back to the value taken from the language variable <b>linewidth</b>, which itself defaults to <b>1</b>.</dd> 
<dt><b>style</b> <i>spec</i></dt> 
<dd>IMAGE: figure-18-style-dash Specifies the style used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linestyle</b>, which itself defaults to <b>solid</b> lines. The legal values are all those accepted by <i>Tk_GetDash</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetDash.htm], and additionally all which are listed below:</dd>
</dl> <dl> 
<dt><b>solid</b>, empty string</dt> 
<dd>Draw solid line.</dd> 
<dt><b>dash</b>, <b>dashed</b>, <b>-</b></dt> 
<dd>Draw a dashed line.</dd> 
<dt><b>dot</b>, <b>dotted</b>, <b>.</b></dt> 
<dd>Draw a dotted line.</dd> 
<dt><b>dash-dot</b>, <b>-.</b></dt> 
<dd>Draw a dash-dotted line</dd> 
<dt><b>dash-dot-dot</b>, <b>-..</b></dt> 
<dd>Draw a dash-dot-dotted line.</dd>
<dd>Note that the values &quot;solid&quot;, &quot;dot(ted)&quot;, &quot;dash(ed)&quot;, &quot;dash-dot&quot;, and &quot;dash-dot-dot&quot; are all accepted as shorthands for the <b>style</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>text</b> <i>string</i></dt> 
<dd>Specifies the text to associate with the element. Defaults to nothing. When specified multiple times the actually shown text is the concatenation of the individual strings, vertically stacked, with the first string specified being the topmost element.</dd> 
<dt><b>textcolor</b> <i>spec</i></dt> 
<dd>Specifies the color used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textcolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>textfont</b> <i>spec</i></dt> 
<dd>Specifies the font used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textfont</b>, which itself defaults to <b>Helvetica 12pt</b>.</dd> 
<dt><b>then</b> <i>location</i></dt> 
 
<dt><b>then</b> (&lt;direction&gt; ?<i>length</i>?)...</dt> 
 
<dt>(&lt;direction&gt; ?<i>length</i>?)...</dt> 
<dd>This attribute specifies an intermediate location the <b>line</b> element has to go through. It can be specified multiple times, with each use adding one additional location to the series which the line will go through. These location will be traversed in the order they were specified. <p>The location can be given explicitly, or as a series of directions with distances. In the latter case the names of all known directions are accepted for the direction part. If no distance is specified for a direction the system falls back to the value taken from the language variable <b>movelength</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>. The whole set of direction,distance pairs is treated as a series of translations which are added up to provide the final translation specifying the intermediate point (relative to the preceding point).</p> <p>The last named direction is propagated to the layout system as the direction to follow. The use of <b>noturn</b> is not able to overide this behaviour.</p> <p>At last, the names of the registered directions also serve as attribute commands, with an implicit attribute <b>then</b> in front of them.</p> <p>If no intermediate or last location is specified for the line the system falls back to a point <b>movelength</b> pixels away from the starting location, in the current direction as maintained by the layouting system</p> </dd> 
<dt><b>to</b> <i>location</i></dt> 
<dd>Specifies the location where the <b>line</b> element ends. This attribute has no default. The default is handled by the attribute <b>then</b>, which makes it appear as if <b>to</b> has a default when not specified.</dd> 
<dt><b>with</b> <i>corner</i></dt> 
<dd><b>Line</b> elements are normally positioned absolutely, using the locations specified through the attributes <b>from</b>, <b>then</b>, and <b>to</b>. If <b>at</b> is specified however then these positions are translated a last time, moving the line's corner named by the attribute <b>with</b> to the location given by this attribute. This means that <i>with</i> is effective if and only if the attribute <b>at</b> was specified as well for the line.</dd>
</dl> <dl> 
<dt><b>move</b> <i>attr</i></dt> 
<dd>An open element with the corresponding corners, i.e. &quot;start&quot;, &quot;end&quot;, and &quot;center&quot;. A <b>move</b> element is in essence an invisible <b>line</b>. While the main effect we are interested in is the change it makes to the layout system, it is an actual element, i.e. it has the same corners as an ordinary line, and shows up in the history as well, allowing future references to all the places it touched. It handles the same attibutes as <b>line</b> elements.</dd> 
<dt><b>spline</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-spline An alias for the <b>line</b> element (see above), with the attribute <b>smooth</b> preset.</dd> 
<dt><b>text</b> <i>attr</i>...</dt> 
<dd>IMAGE: figure-02-text A closed element with the corresponding corners, i.e. the eight directions of the compass rose, and &quot;center&quot;. It handles the attributes</dd>
</dl> <dl> 
<dt><b>anchor</b> <i>name</i></dt> 
 
<dt><b>ljust</b></dt> 
 
<dt><b>rjust</b></dt> 
 
<dt><b>above</b></dt> 
 
<dt><b>below</b></dt> 
<dd>IMAGE: figure-22-text-anchoring-3 Specifies the anchor of the text which is to be placed at the element's center, by name. I.e. this attribute defines the text's position relative to the element's center. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>anchor</b>, which itself defaults to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm]. The commands without arguments are all shorthands with the anchor implied. Note that they do not combine, only the last is used. For comined directions the main attribute command, <b>anchor</b> has to be used.</dd>
</dl> <dl> 
<dt><b>ljust</b></dt> 
<dd>&quot;anchor west&quot;</dd> 
<dt><b>rjust</b></dt> 
<dd>&quot;anchor east&quot;</dd> 
<dt><b>above</b></dt> 
<dd>&quot;anchor south&quot;</dd> 
<dt><b>below</b></dt> 
<dd>&quot;anchor north&quot;</dd>
</dl> <dl> 
<dt><b>at</b> <i>location</i></dt> 
<dd>Specifies the location of the element's corner named by the attribute <b>with</b>. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>height</b> <i>length</i></dt> 
<dd>Specifies the height of the <b>text</b> element. Defaults to the natural height of its text.</dd> 
<dt><b>justify</b> <b>left</b>|<b>center</b>|<b>right</b></dt> 
<dd>Specifies how multi-line text associated with the element is positioned within its box. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>justify</b>, which itself defaults to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>text</b> <i>string</i></dt> 
<dd>Specifies the text to associate with the element. Defaults to nothing. When specified multiple times the actually shown text is the concatenation of the individual strings, vertically stacked, with the first string specified being the topmost element.</dd> 
<dt><b>textcolor</b> <i>spec</i></dt> 
<dd>Specifies the color used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textcolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>textfont</b> <i>spec</i></dt> 
<dd>Specifies the font used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textfont</b>, which itself defaults to <b>Helvetica 12pt</b>.</dd> 
<dt><b>width</b> <i>length</i></dt> 
<dd>Specifies the width of the <b>text</b> element. Defaults to the natural width of its text.</dd> 
<dt><b>with</b> <i>corner</i></dt> 
<dd>Specifies the corner of the element to place at the location given by the attribute <b>at</b>. Defaults to the current corner as maintained by the layouting system, except if the value for <b>at</b> was specified by the user. In that case it defaults to <b>center</b>.</dd>
</dl> <h3>ATTRIBUTES</h3>
<p>The set of all attributes supported by all the element commands is shown below. While we speak of them as commands, and provide a syntax, they are not truly available as actual commands, but only as part of the arguments for an element command.</p>
<p>Note that some of the attribute names are overloaded, i.e. have multiple, different, definitions. During processing of attributes for an element the actual definition used is chosen based on the type of the element the processing is for.</p>
<p>Further, as a catch-all clause, any attribute which could not be processed according to the definitions below will be treated as the argument of an implicit <b>text</b> attribute.</p>
<dl> 
<dt><b>anchor</b> <i>name</i></dt> 
 
<dt><b>ljust</b></dt> 
 
<dt><b>rjust</b></dt> 
 
<dt><b>above</b></dt> 
 
<dt><b>below</b></dt> 
<dd>IMAGE: figure-22-text-anchoring-3 Specifies the anchor of the text which is to be placed at the element's center, by name. I.e. this attribute defines the text's position relative to the element's center. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>anchor</b>, which itself defaults to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm]. The commands without arguments are all shorthands with the anchor implied. Note that they do not combine, only the last is used. For comined directions the main attribute command, <b>anchor</b> has to be used.</dd>
</dl> <dl> 
<dt><b>ljust</b></dt> 
<dd>&quot;anchor west&quot;</dd> 
<dt><b>rjust</b></dt> 
<dd>&quot;anchor east&quot;</dd> 
<dt><b>above</b></dt> 
<dd>&quot;anchor south&quot;</dd> 
<dt><b>below</b></dt> 
<dd>&quot;anchor north&quot;</dd>
</dl> <dl> 
<dt><b>arrowhead</b> <i>spec</i></dt> 
<dd>IMAGE: figure-19-style-arrowheads Specifies where to draw arrowheads on the <b>line</b> element, at the beginning or end, at both ends, or none. If not specified the system falls back to the value taken from the language variable <b>arrowhead</b>, which itself defaults to <b>none</b>. The legal values are</dd>
</dl> <dl> 
<dt><b>none</b>, <b>-</b></dt> 
<dd>Draw no arrowheads, at neither end of the line.</dd> 
<dt><b>start</b>, <b>first</b>, <b>&lt;-</b></dt> 
<dd>Draw an arrowhead at the beginning of the line, but not at its end.</dd> 
<dt><b>end</b>, <b>last</b>, <b>-&gt;</b></dt> 
<dd>Draw an arrowhead at the end of the line, but not at its beginning.</dd> 
<dt><b>both</b>, <b>&lt;-&gt;</b></dt> 
<dd>Draw arrowheads at both ends of the line.</dd>
<dd>Note that the values &quot;start&quot;, &quot;end&quot;, &quot;-&quot;, &quot;-&gt;&quot;, &quot;&lt;-&quot;, and &quot;&lt;-&gt;&quot; are all accepted as shorthands for the <b>arrowhead</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>aspect</b> <i>number</i></dt> 
<dd>Specifies the aspect ratio, i.e ratio of width to height, of the <b>diamond</b> element. The manner in which a default is calculated when not specified also depends on the specifications of the attributes <b>width</b> and <b>height</b>, if any. <p>If both <b>width</b>, and <b>height</b> are specified then any specification of <b>aspect</b> is ignored, as it is implicitly defined in the width and height as well, and this takes precedence. A missing specification is ignored in that case well, i.e. no defaults are required.</p> <p>If the <b>aspect</b> is specified, and one of the attributes <b>width</b> or <b>height</b>, then the missing attribute is calculated from the two which are specified. No defaults are required for these cases either.</p> <p>If only one of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>aspect</b>, the value taken from the language variable <b>diamondaspect</b>, which itselfs defaults to <b>2</b>.</p> <p>If none of of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>width</b>, the value taken from the language variable <b>boxwidth</b>, which itselfs defaults to the pixel equivalent of <b>2 cm</b>. For the aspect it uses either the user-specified value or the default taken as described in the previous paragraph.</p> </dd> 
<dt><b>aspect</b> <i>number</i></dt> 
<dd>Specifies the aspect ratio, i.e ratio of width to height, of the ellipses which are used to draw the top and bottom of the <b>drum</b> element. If not specified the system falls back to the value taken from the language variable <b>drumaspect</b>, which itself defaults to <b>0.35</b>.</dd> 
<dt><b>at</b> <i>location</i></dt> 
<dd>Specifies the location of the element's corner named by the attribute <b>with</b>. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>at</b> <i>location</i></dt> 
<dd><b>Line</b> elements are normally positioned absolutely, using the locations specified through the attributes <b>from</b>, <b>then</b>, and <b>to</b>. If <b>at</b> is specified however then these positions are translated a last time, moving the line's corner named by the attribute <b>with</b> to the location given by this attribute.</dd> 
<dt><b>chop</b> ?<i>length</i>?</dt> 
<dd>Specifies the length of the <b>line</b> element to remove from the beginning and/or end. Defaults to nothing. If specified once the chopping applies to both beginning and end of the line. If specified twice or more the last two specifications are used, and applied to beginning and end of the line, in this order. Whenever the attribute is specified without an explicit length, the system falls back to the value taken from the language variable <b>circleradius</b>, which itself defaults to the pixel equivalent of <b>1 cm</b></dd> 
<dt><b>clockwise</b></dt> 
 
<dt><b>cw</b></dt> 
<dd>Specifies the direction of the <b>arc</b> element, here going clockwise. The complementary attribute is <b>counterclockwise</b>. If not specified the system falls back to the value taken from the language variable <b>clockwise</b>, which itself defaults to <b>false</b>, for counter-clockwise direction.</dd> 
<dt><b>color</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linecolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>counterclockwise</b></dt> 
 
<dt><b>ccw</b></dt> 
<dd>Specifies the direction of the <b>arc</b> element, here counter-clockwise. The complementary attribute is <b>clockwise</b>. If not specified the system falls back to the value taken from the language variable <b>clockwise</b>, which itself defaults to <b>false</b>, for counter-clockwise direction.</dd> 
<dt><b>diameter</b> <i>length</i></dt> 
 
<dt><b>diam</b> <i>length</i></dt> 
<dd>Specifies the diameter of the <b>circle</b> element, as an alternative way to specify its <b>radius</b>. Effective if and only if the radius was not specified. I.e. if both diameter and radius are specified then the radius infomration has precendence. This attribute has no default, because the defaults are taken from the radius.</dd> 
<dt><b>fillcolor</b> <i>spec</i></dt> 
<dd>IMAGE: figure-21-style-colors Specifies the color used to draw the inside of the element. If not specified the system falls back to the value taken from the language variable <b>fillcolor</b>, which itself defaults to the empty string, signaling &quot;no filling&quot;.</dd> 
<dt><b>from</b> <i>location</i></dt> 
<dd>Specifies the location where the <b>line</b> element begins. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>from</b> <i>location</i></dt> 
<dd>Specifies the location where the <b>arc</b> element begins. Defaults to the current location as maintained by the layouting system.</dd> 
<dt><b>height</b> <i>length</i></dt> 
 
<dt><b>ht</b> <i>length</i></dt> 
<dd>Specifies the height of the element. If not specified the system falls back to the value taken from the language variable <b>boxheight</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>height</b> <i>length</i></dt> 
<dd>Specifies the height of the <b>diamond</b> element. The manner in which a default is calculated when not specified also depends on the specifications of the attributes <b>aspect</b> and <b>width</b>, if any. <p>If both <b>width</b>, and <b>height</b> are specified then any specification of <b>aspect</b> is ignored, as it is implicitly defined in the width and height as well, and this takes precedence. A missing specification is ignored in that case well, i.e. no defaults are required.</p> <p>If the <b>aspect</b> is specified, and one of the attributes <b>width</b> or <b>height</b>, then the missing attribute is calculated from the two which are specified. No defaults are required for these cases either.</p> <p>If only one of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>aspect</b>, the value taken from the language variable <b>diamondaspect</b>, which itselfs defaults to <b>2</b>.</p> <p>If none of of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>width</b>, the value taken from the language variable <b>boxwidth</b>, which itselfs defaults to the pixel equivalent of <b>2 cm</b>. For the aspect it uses either the user-specified value or the default taken as described in the previous paragraph.</p> </dd> 
<dt><b>height</b> <i>length</i></dt> 
<dd>Specifies the height of the <b>text</b> element. Defaults to the natural height of its text.</dd> 
<dt><b>justify</b> <b>left</b>|<b>center</b>|<b>right</b></dt> 
<dd>Specifies how multi-line text associated with the element is positioned within its box. The value is ignored if no text was specified for the element. If not specified the system falls back to the value taken from the language variable <b>justify</b>, which itself defaults to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>noturn</b></dt> 
<dd>Specifies that the direction of <b>line</b> element at its end is not propagated to the layout management. If not specified the direction of the line becomes the new direction the layout.</dd> 
<dt><b>radius</b> <i>length</i></dt> 
 
<dt><b>rad</b> <i>length</i></dt> 
<dd>Specifies the radius of the <b>circle</b> element. If not specified the system falls back to the value taken from the language variable <b>circleradius</b>, which itself defaults to the pixel equivalent of <b>1 cm</b>.</dd> 
<dt><b>radius</b> <i>length</i></dt> 
<dd>Specifies the radius of the <b>arc</b> element, or rather, the radius of the circle the shown arc is a part of. If not specified the system falls back to the value taken from the language variable <b>arcradius</b>, which itself defaults to the pixel equivalent of <b>1 cm</b>.</dd> 
<dt><b>slant</b> <i>angle</i></dt> 
<dd>Specifies the angle by which the <b>box</b> element is slanted, in degrees. If not specified the system falls back to the value taken from the language variable <b>slant</b>, which itself defaults to <b>90</b>, i.e. vertical, no slant. 0 degrees is slanting straight east, pointing to the right. 90 degrees is slanting to the north, pointing straight up.</dd> 
<dt><b>smooth</b></dt> 
<dd>Specifies the use of bezier splines for the <b>line</b> element. If not specified lines are drawn exactly through the specified waypoints, without any smooth curves.</dd> 
<dt><b>stroke</b> <i>width</i></dt> 
<dd>IMAGE: figure-20-style-stroke Specifies the width of the lines drawn for the the element, in pixels. If not specified the system falls back to the value taken from the language variable <b>linewidth</b>, which itself defaults to <b>1</b>.</dd> 
<dt><b>style</b> <i>spec</i></dt> 
<dd>IMAGE: figure-18-style-dash Specifies the style used to draw the lines of the element. If not specified the system falls back to the value taken from the language variable <b>linestyle</b>, which itself defaults to <b>solid</b> lines. The legal values are all those accepted by <i>Tk_GetDash</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetDash.htm], and additionally all which are listed below:</dd>
</dl> <dl> 
<dt><b>solid</b>, empty string</dt> 
<dd>Draw solid line.</dd> 
<dt><b>dash</b>, <b>dashed</b>, <b>-</b></dt> 
<dd>Draw a dashed line.</dd> 
<dt><b>dot</b>, <b>dotted</b>, <b>.</b></dt> 
<dd>Draw a dotted line.</dd> 
<dt><b>dash-dot</b>, <b>-.</b></dt> 
<dd>Draw a dash-dotted line</dd> 
<dt><b>dash-dot-dot</b>, <b>-..</b></dt> 
<dd>Draw a dash-dot-dotted line.</dd>
<dd>Note that the values &quot;solid&quot;, &quot;dot(ted)&quot;, &quot;dash(ed)&quot;, &quot;dash-dot&quot;, and &quot;dash-dot-dot&quot; are all accepted as shorthands for the <b>style</b> command using them as argument.</dd></dl>
<dl> 
<dt><b>text</b> <i>string</i></dt> 
<dd>Specifies the text to associate with the element. Defaults to nothing. When specified multiple times the actually shown text is the concatenation of the individual strings, vertically stacked, with the first string specified being the topmost element.</dd> 
<dt><b>textcolor</b> <i>spec</i></dt> 
<dd>Specifies the color used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textcolor</b>, which itself defaults to <b>black</b>.</dd> 
<dt><b>textfont</b> <i>spec</i></dt> 
<dd>Specifies the font used to draw the text of an element with. Ignored if there is no text. If not specified the system falls back to the value taken from the language variable <b>textfont</b>, which itself defaults to <b>Helvetica 12pt</b>.</dd> 
<dt><b>then</b> <i>location</i></dt> 
 
<dt><b>then</b> (&lt;direction&gt; ?<i>length</i>?)...</dt> 
 
<dt>(&lt;direction&gt; ?<i>length</i>?)...</dt> 
<dd>This attribute specifies an intermediate location the <b>line</b> element has to go through. It can be specified multiple times, with each use adding one additional location to the series which the line will go through. These location will be traversed in the order they were specified. <p>The location can be given explicitly, or as a series of directions with distances. In the latter case the names of all known directions are accepted for the direction part. If no distance is specified for a direction the system falls back to the value taken from the language variable <b>movelength</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>. The whole set of direction,distance pairs is treated as a series of translations which are added up to provide the final translation specifying the intermediate point (relative to the preceding point).</p> <p>The last named direction is propagated to the layout system as the direction to follow. The use of <b>noturn</b> is not able to overide this behaviour.</p> <p>At last, the names of the registered directions also serve as attribute commands, with an implicit attribute <b>then</b> in front of them.</p> <p>If no intermediate or last location is specified for the line the system falls back to a point <b>movelength</b> pixels away from the starting location, in the current direction as maintained by the layouting system</p> </dd> 
<dt><b>to</b> <i>location</i></dt> 
<dd>Specifies the location where the <b>line</b> element ends. This attribute has no default. The default is handled by the attribute <b>then</b>, which makes it appear as if <b>to</b> has a default when not specified.</dd> 
<dt><b>to</b> <i>location</i></dt> 
<dd>Specifies the location where the <b>arc</b> element ends. Defaults to a location such that a 90-degree arc is drawn in the chosen direction, starting at <b>from</b>.</dd> 
<dt><b>width</b> <i>length</i></dt> 
 
<dt><b>wid</b> <i>length</i></dt> 
<dd>Specifies the width of the element. If not specified the system falls back to the value taken from the language variable <b>boxwidth</b>, which itself defaults to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>width</b> <i>length</i></dt> 
<dd>Specifies the width of the <b>diamond</b> element. The manner in which a default is calculated when not specified also depends on the specifications of the attributes <b>aspect</b> and <b>height</b>, if any. <p>If both <b>width</b>, and <b>height</b> are specified then any specification of <b>aspect</b> is ignored, as it is implicitly defined in the width and height as well, and this takes precedence. A missing specification is ignored in that case well, i.e. no defaults are required.</p> <p>If the <b>aspect</b> is specified, and one of the attributes <b>width</b> or <b>height</b>, then the missing attribute is calculated from the two which are specified. No defaults are required for these cases either.</p> <p>If only one of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>aspect</b>, the value taken from the language variable <b>diamondaspect</b>, which itselfs defaults to <b>2</b>.</p> <p>If none of of the attributes <b>width</b> or <b>height</b> is specified then the system uses a fallback for the <b>width</b>, the value taken from the language variable <b>boxwidth</b>, which itselfs defaults to the pixel equivalent of <b>2 cm</b>. For the aspect it uses either the user-specified value or the default taken as described in the previous paragraph.</p> </dd> 
<dt><b>width</b> <i>length</i></dt> 
<dd>Specifies the width of the <b>text</b> element. Defaults to the natural width of its text.</dd> 
<dt><b>with</b> <i>corner</i></dt> 
<dd>Specifies the corner of the element to place at the location given by the attribute <b>at</b>. Defaults to the current corner as maintained by the layouting system, except if the value for <b>at</b> was specified by the user. In that case it defaults to <b>center</b>.</dd> 
<dt><b>with</b> <i>corner</i></dt> 
<dd><b>Line</b> elements are normally positioned absolutely, using the locations specified through the attributes <b>from</b>, <b>then</b>, and <b>to</b>. If <b>at</b> is specified however then these positions are translated a last time, moving the line's corner named by the attribute <b>with</b> to the location given by this attribute. This means that <i>with</i> is effective if and only if the attribute <b>at</b> was specified as well for the line.</dd>
</dl> <h3>CORNERS</h3>
<p>Corners are named values for in elements, usually locations.</p>
<ul> <li>The <i>closed</i> elements define corners for the compass rose, including the &quot;center&quot;, and their &quot;width&quot; and &quot;height&quot;. <p>IMAGE: figure-27-corners-closed</p>  </li> <li><b>block</b> elements additionally export all variables which were set during their definition as corners.</li> <li>The <i>open</i> elements on the other hand define &quot;start&quot;, &quot;end&quot;, and &quot;center&quot;. The first two map to the locations originally provided through the attributes <b>from</b> and <b>to</b> of the element. <p>IMAGE: figure-28-corners-open</p>  </li> <li>The center of <b>line</b> and <b>move</b> elements is the location halfway between &quot;start&quot; and &quot;end&quot; corners, this is regardless of any intermediate locations the element may have.</li> <li>The <b>line</b> and <b>move</b> elements additionally name all their locations as corners using numbers as names, starting from <b>1</b> (equivalent to &quot;start&quot;), in order of traversal. <p>IMAGE: figure-15-spline-1</p>  </li> <li>The center of <b>arc</b> elements is the center of the circle the arc is part off.</li> <li>The <b>arc</b> elements additionally define the compass rose of closed elements as well.</li>
</ul> <h3>NAMED DIRECTIONS</h3>
<p>The named directions are commands which tell the layout system in which direction to go when placing the next element without an explicit position specification. They can also be used as arguments to the attribute <b>then</b>, and the command <b>by</b> for relative points, see there for the relevant syntax.</p>
<p>The diagram core defines the directions of the compass rose, plus a number of aliases. See below for the full list.</p>
<p>IMAGE: figure-27-corners-closed</p>
<p>This overlaps with the pre-defined corners for closed elements. This is used by the layout system, when are going in direction X the name of the opposite direction is the name of the corner at which the new element will be attached to the current position, and if this corner does not exist the nearest actual corner by angle is used.</p>
<dl> 
<dt><b>west</b></dt> 
 
<dt><b>w</b></dt> 
 
<dt><b>left</b></dt> 
 
<dt><b>l</b></dt> 
 
<dt><b>south</b></dt> 
 
<dt><b>s</b></dt> 
 
<dt><b>down</b></dt> 
 
<dt><b>bottom</b></dt> 
 
<dt><b>bot</b></dt> 
 
<dt><b>b</b></dt> 
 
<dt><b>east</b></dt> 
 
<dt><b>e</b></dt> 
 
<dt><b>right</b></dt> 
 
<dt><b>r</b></dt> 
 
<dt><b>north</b></dt> 
 
<dt><b>n</b></dt> 
 
<dt><b>up</b></dt> 
 
<dt><b>top</b></dt> 
 
<dt><b>t</b></dt> 
 
<dt><b>northwest</b></dt> 
 
<dt><b>nw</b></dt> 
 
<dt><b>up-left</b></dt> 
 
<dt><b>upleft</b></dt> 
 
<dt><b>leftup</b></dt> 
 
<dt><b>northeast</b></dt> 
 
<dt><b>ne</b></dt> 
 
<dt><b>up-right</b></dt> 
 
<dt><b>upright</b></dt> 
 
<dt><b>rightup</b></dt> 
 
<dt><b>southwest</b></dt> 
 
<dt><b>sw</b></dt> 
 
<dt><b>down-left</b></dt> 
 
<dt><b>downleft</b></dt> 
 
<dt><b>leftdown</b></dt> 
 
<dt><b>southeast</b></dt> 
 
<dt><b>se</b></dt> 
 
<dt><b>down-right</b></dt> 
 
<dt><b>downright</b></dt> 
 
<dt><b>rightdown</b></dt> 

</dl> <h3>MISCELLANEOUS COMMANDS</h3>
<dl> 
<dt><i>number</i> <b>cm</b></dt> 
 
<dt><i>number</i> <b>mm</b></dt> 
 
<dt><i>number</i> <b>inch</b></dt> 
 
<dt><i>number</i> <b>pt</b></dt> 
<dd>These commands allow the specification of distances and coordinates in metric and imperial units, returning the equivalent distance or coordinate in pixels, which is the unit used internally for all calculations. <p>The conversion factors are based on the result of <b>tk scaling</b> and are computed once, at the time the package is sourced, future changes of the <b>tk scaling</b> factor have no effect.</p> </dd> 
<dt><i>number</i> <i>number</i></dt> 
<dd> <p>IMAGE: figure-50-point-cons-absolute</p> <p>This command takes the x and y coordinates of a location and returns the <i>absolute</i> point for it.</p> </dd> 
<dt><b>by</b> <i>distance</i> <i>direction</i></dt> 
<dd> <p>IMAGE: figure-51-point-cons-relative</p> <p>This command takes a <i>distance</i> and <i>direction</i> (angle in degress, or registered direction name) and returns the <i>relative</i> point for it, i.e. the <i>delta</i> or <i>translation</i> it represents.</p> <p>Note also the (dis)similarities to the directional specifications for the attribute <b>then</b> of <b>line</b> and <b>move</b> elements. Where we say here</p> </dd>
</dl> <pre>by 50 east</pre> <dl> 
 
<dd>for the attribute we say</dd>
</dl> <pre>... then east 50 ...</pre> <dl> 
 
<dd>or just</dd>
</dl> <pre>... then east ...</pre> <dl> 
<dt><i>point1</i> <b>+</b> <i>point2</i></dt> 
<dd> <p>IMAGE: figure-48-point-vectoradd</p> <p>This command interprets two points as vectors and adds them together. If at least one of the points is <i>absolute</i> the result is absolute as well. The result is a <i>relative</i> point if and only if both points are <i>relative</i>.</p> </dd> 
<dt><i>point1</i> <b>-</b> <i>point2</i></dt> 
<dd> <p>IMAGE: figure-49-point-vectorsub</p> <p>This command interprets two points as vectors and subtracts the second from the first. If at least one of the points is <i>absolute</i> the result is absolute as well. The result is a <i>relative</i> point if and only if both points are <i>relative</i>.</p> </dd> 
<dt><i>point</i> <b>by</b> <i>distance</i> <i>direction</i></dt> 
<dd>This command is a more convenient, or at least shorter, form of</dd>
</dl> <pre>    [$point + [by $distance $direction]]
</pre> <dl> 
<dt><i>point1</i> <b>|</b> <i>point2</i></dt> 
<dd> <p>IMAGE: figure-31-point-projection</p> <p>This command calculates the <i>projection</i> of two points, i.e. the result is the point having the x-coordinate of <i>point1</i> and the y-coordinate of <i>point2</i>.</p> </dd> 
<dt><i>n</i> <b>between</b> <i>poin1</i> <i>point2</i></dt> 
<dd> <p>IMAGE: figure-29-point-interpolation-1</p> <p>This command computes the point which is <i>n</i>*100 percent of the way between <i>point1</i> and <i>point2</i>, and returns it as its result. This means that for</p> </dd>
</dl> <dl> 
<dt><i>n</i> == 0</dt> 
<dd>The result is <i>point1</i>.</dd> 
<dt><i>n</i> == 1</dt> 
<dd>The result is <i>point2</i>.</dd> 
<dt><i>n</i> == 0.5</dt> 
<dd>The result is half way between the two points.</dd>
<dd>etc. <i>Note</i> that it is allowed to use values &lt; 0 and &gt; 1 for <i>n</i></dd></dl>
<dl> 
<dt><b>intersect</b> <i>elem1</i> <i>elem2</i></dt> 
<dd> <p>IMAGE: figure-32-point-intersection</p> <p>This command takes two <i>open</i> elements, computes the lines going through their &quot;start&quot;- and &quot;end&quot;-corners, and returns the point where these two lines intersect. The command throws an error if the lines do not intersect, or are coincident.</p> </dd> 
<dt><i>element</i> <b>names</b> ?<i>pattern</i>?</dt> 
<dd>This command returns a list containing the names of all corners for the <i>element</i>. If a pattern is specified then only the names matching it (via <b>string match</b> are returned. Otherwise all names are returned (equivalent to a default pattern of <b>*</b>).</dd> 
<dt><i>element</i> <i>corner</i></dt> 
<dd>This command returns the value for the <i>corner</i> of the <i>element</i>. This can be anything, including points and elements.</dd> 
<dt><i>element</i> <i>corner1</i> <i>corner2</i>...</dt> 
<dd>This is a convenience shorthand for</dd>
</dl> <pre>[[[$elem $corner1] $corner2] ...]
</pre> <dl> 
 
<dd>assuming that the value for</dd>
</dl> <pre> [$elem $corner1]</pre> <p>again an element.</p>
<dl> 
<dt><i>element</i> ?<i>corner1</i>... ?<b>names</b> ?<i>pattern</i>??]?</dt> 
<dd>This is a convenience shorthand for</dd>
</dl> <pre>[[[$elem $corner1] ...] names ?pattern?]
</pre> <dl> 
 
<dd>assuming that the value for</dd>
</dl> <pre> [$elem $corner1]</pre><p>again an element.</p><dl> 
<dt><b></b><b>n</b>th ?<i>corner</i>?</dt> 
<dd>This command asks the diagram history for the <b>n</b>th element created, searching from the beginning of the history (counting from 1) and returns it as its result. If the <i>corner</i> is specified then the value for this corner is returned instead.</dd> 
<dt><b></b><b>n</b>th <b>last</b> ?<i>corner</i>?</dt> 
<dd>This command asks the diagram history for the <b>n</b>th element created, searching from the end of the history and returns it as its result. If the <i>corner</i> is specified then the value for this corner is returned instead.</dd> 
<dt><b></b><b>n</b>th <i>shape</i> ?<i>corner</i>?</dt> 
<dd>This command asks the diagram history for the <b>n</b>th element created, of the given <i>shape</i>, searching from the beginning of the history (counting from 1) and returns it as its result. If the <i>corner</i> is specified then the value for this corner is returned instead.</dd> 
<dt><b></b><b>n</b>th <b>last</b> <i>shape</i> ?<i>corner</i>?</dt> 
<dd>This command asks the diagram history for the <b>n</b>th element created, of the given <i>shape</i>, searching from the end of the history and returns it as its result. If the <i>corner</i> is specified then the value for this corner is returned instead.</dd> 
<dt><b>last</b> ?<i>corner</i>?</dt> 
 
<dt><b>last</b> <i>shape</i> ?<i>corner</i>?</dt> 
<dd>Convenience commands mapping to &quot;<b>1st last</b>&quot; and &quot;<b>1st last</b> <i>shape</i>&quot;.</dd> 
<dt><b>1st</b></dt> 
 
<dt><b>2nd</b></dt> 
 
<dt><b>3rd</b></dt> 
<dd>Aliases for <b>1th</b>, <b>2th</b>, and <b>3th</b>, for readability, usable whereever <b></b><b>n</b>th can ocur.</dd>
</dl> <h3>VARIABLES</h3>
<p>The language context contains a number of predefined variables which hold the default values for various attributes. These variables, their uses, and values are:</p>
<dl> 
<dt><b>anchor</b></dt> 
<dd>The default value for the attribute <b>anchor</b>. Initialized to <b>center</b>. The legal values are all those accepted by <i>Tk_GetAnchor</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetAnchor.htm].</dd> 
<dt><b>arcradius</b></dt> 
<dd>The default value for the attribute <b>radius</b> of <b>arc</b> elements. Initialized to the pixel equivalent of <b>1 cm</b>.</dd> 
<dt><b>arrowhead</b></dt> 
<dd>The default value for the attribute <b>arrowhead</b>. Initialized to <b>none</b>. The legal values are</dd>
</dl> <dl> 
<dt><b>none</b>, <b>-</b></dt> 
<dd>Draw no arrowheads, at neither end of the line.</dd> 
<dt><b>start</b>, <b>first</b>, <b>&lt;-</b></dt> 
<dd>Draw an arrowhead at the beginning of the line, but not at its end.</dd> 
<dt><b>end</b>, <b>last</b>, <b>-&gt;</b></dt> 
<dd>Draw an arrowhead at the end of the line, but not at its beginning.</dd> 
<dt><b>both</b>, <b>&lt;-&gt;</b></dt> 
<dd>Draw arrowheads at both ends of the line.</dd>
</dl> <dl> 
<dt><b>boxheight</b></dt> 
<dd>The default value for the attribute <b>height</b> of <b>box</b>, <b>diamond</b> and <b>ellipse</b> elements. Initialized to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>boxwidth</b></dt> 
<dd>The default value for the attribute <b>width</b> of <b>box</b>, <b>diamond</b> and <b>ellipse</b> elements. Initialized to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>clockwise</b></dt> 
<dd>The default value for the attributes <b>clockwise</b> and <b>counterclockwise</b> of <b>arc</b> elements. Initialized to <b>False</b>, for counter-clockwise direction.</dd> 
<dt><b>circleradius</b></dt> 
<dd>The default value for the attribute <b>radius</b> of <b>circle</b> elements, and also the default for the attribute <b>chop</b>, when specified without an explicit length. Initialized to the pixel equivalent of <b>1 cm</b>.</dd> 
<dt><b>drumaspect</b></dt> 
<dd>The default value for the attribute <b>aspect</b> of <b>drum</b> elements. Initialized to <b>0.35</b>.</dd> 
<dt><b>fillcolor</b></dt> 
<dd>The default value for the attribute <b>fillcolor</b> of all elements which can be filled. Initialized to the empty string, signaling that the element is not filled.</dd> 
<dt><b>justify</b></dt> 
<dd>The default value for the attribute <b>justify</b>. Initialized to <b>left</b>. The legal values are <b>left</b>, <b>right</b>, and <b>center</b>.</dd> 
<dt><b>linecolor</b></dt> 
<dd>The default value for the attribute <b>color</b> of all elements having to draw lines (all but <b>text</b>). Initialized to <b>black</b>.</dd> 
<dt><b>linestyle</b></dt> 
<dd>The default value for the attribute <b>style</b> of all elements having to draw some line. Initialized to <b>solid</b>. The legal values are all those accepted by <i>Tk_GetDash</i> [http://www.tcl.tk/man/tcl8.5/TkLib/GetDash.htm], and additionally all which are listed below:</dd>
</dl> <dl> 
<dt><b>solid</b>, empty string</dt> 
<dd>Draw solid line.</dd> 
<dt><b>dash</b>, <b>dashed</b>, <b>-</b></dt> 
<dd>Draw a dashed line.</dd> 
<dt><b>dot</b>, <b>dotted</b>, <b>.</b></dt> 
<dd>Draw a dotted line.</dd> 
<dt><b>dash-dot</b>, <b>-.</b></dt> 
<dd>Draw a dash-dotted line</dd> 
<dt><b>dash-dot-dot</b>, <b>-..</b></dt> 
<dd>Draw a dash-dot-dotted line.</dd>
</dl> <dl> 
<dt><b>linewidth</b></dt> 
<dd>The default value for the attribute <b>stroke</b> of all elements having to draw some line. Initialized to <b>1</b> (pixels).</dd> 
<dt><b>movelength</b></dt> 
<dd>The default value for the directional specification of intermediate locations by the attribute <b>then</b> of <b>line</b> and <b>move</b> elements. Initialized to the pixel equivalent of <b>2 cm</b>.</dd> 
<dt><b>slant</b></dt> 
<dd>The default value for the attribute <b>slant</b> of <b>box</b> elements. Initialized to 90 degrees, i.e. slant straight up.</dd> 
<dt><b>textcolor</b></dt> 
<dd>The default value for the attribute <b>textcolor</b> of all elements having to draw some text. Initialized to <b>black</b>.</dd> 
<dt><b>textfont</b></dt> 
<dd>The default value for the attribute <b>textfont</b> of all elements having to draw some text. Initialized to <b>Helvetica 12pt</b>.</dd>
</dl> <h2>DIAGRAM CLASSES The intended audience of this section are developers wishing to work</h2>
<p>on the internals of the diagram package. Regular users of <b>diagram</b> can skip this section without missing anything.</p>
<p>The main information seen here is the figure below, showing the hierarchy of the classes implementing diagram.</p>
<p>IMAGE: figure-00-dependencies</p>
<p>At the bottom, all at the same level are the supporting packages like <b>snit</b>, etc. These can all be found in Tcllib.</p>
<p>Above them is the set of diagram classes implementing the various aspects of the system, i.e.:</p>
<dl> 
<dt><b>diagram</b></dt> 
<dd>The main class, that which is seen by the user.</dd> 
<dt><b>diagram::core</b></dt> 
<dd>The core engine, itself distributed over four helper classes.</dd> 
<dt><b>diagram::basic</b></dt> 
<dd>The implementation of the standard shapes, like box, circle, etc., based on the extension features of the core.</dd> 
<dt><b>diagram::element</b></dt> 
<dd>Core support class, the database of created elements. It also keeps the history, i.e. the order in which elements were created.</dd> 
<dt><b>diagram::attribute</b></dt> 
<dd>Core support class, the generic handling of definition and processing of attributes.</dd> 
<dt><b>diagram::direction</b></dt> 
<dd>Core support class, the database of named directions.</dd> 
<dt><b>diagram::navigation</b></dt> 
<dd>Core support class, the state of layout engine, i.e. current position and directin, and operations on it.</dd> 
<dt><b>diagram::point</b></dt> 
<dd>General support class handling various vector operations.</dd>
</dl>  <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>diagram</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>2D geometry, arc, arrow, box, canvas, circle, diagram, diamond, drawing, drum, ellipse, image, interpolation, intersection, line, move, picture, plane geometry, plotting, point, raster image, spline, text, vector</p> <h2>CATEGORY</h2>
<p>Documentation tools</p>
