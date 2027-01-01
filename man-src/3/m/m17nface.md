---
title: "m17nFace(3)"
name: "m17nface"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nface/"
description: "m17nFace_-_ – – A face is an object to control appearance of M-text."
---

<p>m17nFace_-_ – - A face is an object to control appearance of M-text.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct MFaceHLineProp Type of horizontal line spec of face. struct MFaceBoxProp Type of box spec of face.</p><h3>Typedefs</h3><pre><code>typedef void(* MFaceHookFunc) (MFace *face, void *arg, void *info)
Type of hook function of face.</code></pre><h3>Functions</h3><p>MFace * mface () Create a new face. MFace * mface_copy (MFace *face) Make a copy of a face. int mface_equal (MFace *face1, MFace *face2) Compare faces. MFace * mface_merge (MFace *dst, MFace *src) Merge faces. MFace * mface_from_font (MFont *font) Make a face from a font. void * mface_get_prop (MFace *face, MSymbol key) Get the value of a face property. MFaceHookFunc mface_get_hook (MFace *face) Get the hook function of a face. int mface_put_prop (MFace *face, MSymbol key, void *val) Set a value of a face property. int mface_put_hook (MFace *face, MFaceHookFunc func) Set a hook function to a face. void mface_update (MFrame *frame, MFace *face) Update a face.</p><h3>Variables: Keys of face property</h3><p>MSymbol Mforeground Key of a face property specifying foreground color. MSymbol Mbackground Key of a face property specifying background color. MSymbol Mvideomode Key of a face property specifying video mode. MSymbol Mratio Key of a face property specifying font size ratio. MSymbol Mhline Key of a face property specifying horizontal line. MSymbol Mbox Key of a face property specifying box. MSymbol Mfontset Key of a face property specifying fontset. MSymbol Mhook_func Key of a face property specifying hook. MSymbol Mhook_arg Key of a face property specifying argument of hook.</p><h3>Variables: Possible values of #Mvideomode property of face</h3><p>See the documentation of the variable Mvideomode.</p><p>MSymbol Mnormal MSymbol Mreverse</p><h3>Variables: Predefined faces</h3><p>MFace * mface_normal_video Normal video face. MFace * mface_reverse_video Reverse video face. MFace * mface_underline MFace * mface_medium Medium face. MFace * mface_bold Bold face. MFace * mface_italic Italic face. MFace * mface_bold_italic Bold italic face. MFace * mface_xx_small Smallest face. MFace * mface_x_small Smaller face. MFace * mface_small Small face. MFace * mface_normalsize Normalsize face. MFace * mface_large Large face. MFace * mface_x_large Larger face. MFace * mface_xx_large Largest face. MFace * mface_black Black face. MFace * mface_white White face. MFace * mface_red Red face. MFace * mface_green Green face. MFace * mface_blue Blue face. MFace * mface_cyan Cyan face. MFace * mface_yellow yellow face. MFace * mface_magenta Magenta face.</p><h3>Variables: The other symbols for face handling.</h3><p>MSymbol Mface Key of a text property specifying a face.</p><h2>Detailed Description</h2>
<p>A face is an object to control appearance of M-text.</p>
<p>A <i>face</i> is an object of the type <b>MFace</b> and controls how to draw M-texts. A face has a fixed number of <i>face</i> <i>properties</i>. Like other types of properties, a face property consists of a key and a value. A key is one of the following symbols:</p>
<p><b>Mforeground</b>, <b>Mbackground</b>, <b>Mvideomode</b>, <b>Mhline</b>, <b>Mbox</b>, <b>Mfoundry</b>, <b>Mfamily</b>, <b>Mweight</b>, <b>Mstyle</b>, <b>Mstretch</b>, <b>Madstyle</b>, <b>Msize</b>, <b>Mfontset</b>, <b>Mratio</b>, <b>Mhook_func</b>, <b>Mhook_arg</b></p>
<p>The notation 'xxx property of F' means the face property that belongs to face F and whose key is Mxxx<b>.</b></p>
<p>The M-text drawing functions first search an M-text for the text property whose key is the symbol <b>Mface</b>, then draw the M-text using the value of that text property. This value must be a pointer to a face object.</p>
<p>If there are multiple text properties whose key is Mface<b>, and they are not conflicting one another, properties of those faces are merged and used.</b></p>
<p>If no faces specify a certain property, the value of the default face is used.</p>
 <h2>Data Structure Documentation</h2> <h3>MFaceHLineProp</h3>
<p>Type of horizontal line spec of face.</p>
<p><b>Public Types:</b></p>
<p> <br/> enum <b>MFaceHLineType</b> { <b>MFACE_HLINE_BOTTOM</b>, <b>MFACE_HLINE_UNDER</b>, <b>MFACE_HLINE_STRIKE_THROUGH</b>, <b>MFACE_HLINE_OVER</b>, <b>MFACE_HLINE_TOP</b> } <br/> <br/>
</p>
<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>enum </b><b>MFaceHLineProp::MFaceHLineType</b><b> MFaceHLineProp::type</b><b></b></p>

<p><b>unsigned MFaceHLineProp::width</b> Width of the line in pixels.</p>
<p><b>MSymbol MFaceHLineProp::color</b> Color of the line. If the value is Mnil, foreground color of a merged face is used.</p>

 <h3>MFaceBoxProp</h3>
<p>Type of box spec of face.</p>

<p><b>FIELD DOCUMENTATION:</b></p>
<p><b>unsigned MFaceBoxProp::width</b> Width of the box line in pixels.</p>
<p><b>MSymbol MFaceBoxProp::color_top</b> Colors of borders.</p>
<p><b>MSymbol MFaceBoxProp::color_bottom</b></p>

<p><b>MSymbol MFaceBoxProp::color_left</b></p>

<p><b>MSymbol MFaceBoxProp::color_right</b></p>

<p><b>unsigned MFaceBoxProp::inner_hmargin</b> Margins</p>
<p><b>unsigned MFaceBoxProp::inner_vmargin</b></p>

<p><b>unsigned MFaceBoxProp::outer_hmargin</b></p>

<p><b>unsigned MFaceBoxProp::outer_vmargin</b></p>

 <h2>Typedef Documentation</h2> <h3>typedef void(* MFaceHookFunc) (<b>MFace</b> *face, void *arg, void *info)</h3>
<p>Type of hook function of face. <b>MFaceHookFunc</b> is a type of a hook function of a face.</p>
 <h2>Variable Documentation</h2> <h3>MSymbol Mforeground</h3>
<p>Key of a face property specifying foreground color. The variable <b>Mforeground</b> is used as a key of face property. The property value must be a symbol whose name is a color name, or <b>Mnil</b>.</p>
<p><b>Mnil</b> means that the face does not specify a foreground color. Otherwise, the foreground of an M-text is drawn by the specified color.</p>
 <h3>MSymbol Mbackground</h3>
<p>Key of a face property specifying background color. The variable <b>Mbackground</b> is used as a key of face property. The property value must be a symbol whose name is a color name, or <b>Mnil</b>.</p>
<p><b>Mnil</b> means that the face does not specify a background color. Otherwise, the background of an M-text is drawn by the specified color.</p>
 <h3>MSymbol Mvideomode</h3>
<p>Key of a face property specifying video mode. The variable <b>Mvideomode</b> is used as a key of face property. The property value must be <b>Mnormal</b>, <b>Mreverse</b>, or <b>Mnil</b>.</p>
<p><b>Mnormal</b> means that an M-text is drawn in normal video mode (i.e. the foreground is drawn by foreground color, the background is drawn by background color).</p>
<p><b>Mreverse</b> means that an M-text is drawn in reverse video mode (i.e. the foreground is drawn by background color, the background is drawn by foreground color).</p>
<p><b>Mnil</b> means that the face does not specify a video mode.</p>
 <h3>MSymbol Mratio</h3>
<p>Key of a face property specifying font size ratio. The variable <b>Mratio</b> is used as a key of face property. The value RATIO must be an integer.</p>
<p>The value 0 means that the face does not specify a font size ratio. Otherwise, an M-text is drawn by a font of size (FONTSIZE RATIO / 100) where FONTSIZE is a font size specified by the face property <b>Msize</b>.</p>
 <h3>MSymbol Mhline</h3>
<p>Key of a face property specifying horizontal line. The variable <b>Mhline</b> is used as a key of face property. The value must be a pointer to an object of type <b>MFaceHLineProp</b>, or NULL<b>.</b></p>
<p>The value NULL<b> means that the face does not specify this property. Otherwise, an M-text is drawn with a horizontal line by a way specified by the object that the value points to.</b></p>
 <h3>MSymbol Mbox</h3>
<p>Key of a face property specifying box. The variable <b>Mbox</b> is used as a key of face property. The value must be a pointer to an object of type <b>MFaceBoxProp</b>, or NULL<b>.</b></p>
<p>The value NULL<b> means that the face does not specify a box. Otherwise, an M-text is drawn with a surrounding box by a way specified by the object that the value points to.</b></p>
 <h3>MSymbol Mfontset</h3>
<p>Key of a face property specifying fontset. The variable <b>Mfontset</b> is used as a key of face property. The value must be a pointer to an object of type <b>Mfontset</b>, or NULL<b>.</b></p>
<p>The value NULL<b> means that the face does not specify a fontset. Otherwise, an M-text is drawn with a font selected from what specified in the fontset.</b></p>
 <h3>MSymbol Mhook_func</h3>
<p>Key of a face property specifying hook. The variable <b>Mhook_func</b> is used as a key of face property. The value must be a function of type <b>MFaceHookFunc</b>, or NULL<b>.</b></p>
<p>The value NULL<b> means that the face does not specify a hook. Otherwise, the specified function is called before the face is realized.</b></p>
 <h3>MSymbol Mhook_arg</h3>
<p>Key of a face property specifying argument of hook. The variable <b>Mhook_arg</b> is used as a key of face property. The value can be anything that is passed a hook function specified by the face property <b>Mhook_func</b>.</p>
 <h3>MSymbol Mnormal</h3> <h3>MSymbol Mreverse</h3> <h3><b>MFace</b>* mface_normal_video</h3>
<p>Normal video face. The variable <b>mface_normal_video</b> points to a face that has the <b>Mvideomode</b> property with value <b>Mnormal</b>. The other properties are not specified. An M-text drawn with this face appear normal colors (i.e. the foreground is drawn by foreground color, and background is drawn by background color).</p>
 <h3><b>MFace</b>* mface_reverse_video</h3>
<p>Reverse video face. The variable <b>mface_reverse_video</b> points to a face that has the <b>Mvideomode</b> property with value <b>Mreverse</b>. The other properties are not specified. An M-text drawn with this face appear in reversed colors (i.e. the foreground is drawn by background color, and background is drawn by foreground color).</p>
 <h3><b>MFace</b>* mface_underline</h3>
<pre>@brief Underline face.
The variable #mface_underline points to a face that has the
#Mhline property with value a pointer to an object of type
#MFaceHLineProp.  The members of the object are as follows:
</pre>

<pre>    member  value
    -----   -----
    type    MFACE_HLINE_UNDER
    width   1
    color   Mnil
</pre>

<pre>The other properties are not specified.  An M-text that has this
face is drawn with an underline.    
</pre> <h3><b>MFace</b>* mface_medium</h3>
<p>Medium face. The variable <b>mface_medium</b> points to a face that has the <b>Mweight</b> property with value a symbol of name 'medium'. The other properties are not specified. An M-text that has this face is drawn with a font of medium weight.</p>
 <h3><b>MFace</b>* mface_bold</h3>
<p>Bold face. The variable <b>mface_bold</b> points to a face that has the <b>Mweight</b> property with value a symbol of name 'bold'. The other properties are not specified. An M-text that has this face is drawn with a font of bold weight.</p>
 <h3><b>MFace</b>* mface_italic</h3>
<p>Italic face. The variable <b>mface_italic</b> points to a face that has the <b>Mstyle</b> property with value a symbol of name 'italic'. The other properties are not specified. An M-text that has this face is drawn with a font of italic style.</p>
 <h3><b>MFace</b>* mface_bold_italic</h3>
<p>Bold italic face. The variable <b>mface_bold_italic</b> points to a face that has the <b>Mweight</b> property with value a symbol of name 'bold', and <b>Mstyle</b> property with value a symbol of name 'italic'. The other properties are not specified. An M-text that has this face is drawn with a font of bold weight and italic style.</p>
 <h3><b>MFace</b>* mface_xx_small</h3>
<p>Smallest face. The variable <b>mface_xx_small</b> points to a face that has the <b>Mratio</b> property with value 50. The other properties are not specified. An M-text that has this face is drawn with a font whose size is 50% of a normal font.</p>
 <h3><b>MFace</b>* mface_x_small</h3>
<p>Smaller face. The variable <b>mface_x_small</b> points to a face that has the <b>Mratio</b> property with value 66. The other properties are not specified. An M-text that has this face is drawn with a font whose size is 66% of a normal font.</p>
 <h3><b>MFace</b>* mface_small</h3>
<p>Small face. The variable <b>mface_x_small</b> points to a face that has the <b>Mratio</b> property with value 75. The other properties are not specified. An M-text that has this face is drawn with a font whose size is 75% of a normal font.</p>
 <h3><b>MFace</b>* mface_normalsize</h3>
<p>Normalsize face. The variable <b>mface_normalsize</b> points to a face that has the <b>Mratio</b> property with value 100. The other properties are not specified. An M-text that has this face is drawn with a font whose size is the same as a normal font.</p>
 <h3><b>MFace</b>* mface_large</h3>
<p>Large face. The variable <b>mface_large</b> points to a face that has the <b>Mratio</b> property with value 120. The other properties are not specified. An M-text that has this face is drawn with a font whose size is 120% of a normal font.</p>
 <h3><b>MFace</b>* mface_x_large</h3>
<p>Larger face. The variable <b>mface_x_large</b> points to a face that has the <b>Mratio</b> property with value 150. The other properties are not specified. An M-text that has this face is drawn with a font whose size is 150% of a normal font.</p>
 <h3><b>MFace</b>* mface_xx_large</h3>
<p>Largest face. The variable <b>mface_xx_large</b> points to a face that has the <b>Mratio</b> property with value 200. The other properties are not specified. An M-text that has this face is drawn with a font whose size is 200% of a normal font.</p>
 <h3><b>MFace</b>* mface_black</h3>
<p>Black face. The variable <b>mface_black</b> points to a face that has the <b>Mforeground</b> property with value a symbol of name 'black'. The other properties are not specified. An M-text that has this face is drawn with black foreground.</p>
 <h3><b>MFace</b>* mface_white</h3>
<p>White face. The variable <b>mface_white</b> points to a face that has the <b>Mforeground</b> property with value a symbol of name 'white'. The other properties are not specified. An M-text that has this face is drawn with white foreground.</p>
 <h3><b>MFace</b>* mface_red</h3>
<p>Red face. The variable <b>mface_red</b> points to a face that has the <b>Mforeground</b> property with value a symbol of name 'red'. The other properties are not specified. An M-text that has this face is drawn with red foreground.</p>
 <h3><b>MFace</b>* mface_green</h3>
<p>Green face. The variable <b>mface_green</b> points to a face that has the <b>Mforeground</b> property with value a symbol of name 'green'. The other properties are not specified. An M-text that has this face is drawn with green foreground.</p>
 <h3><b>MFace</b>* mface_blue</h3>
<p>Blue face. The variable <b>mface_blue</b> points to a face that has the <b>Mforeground</b> property with value a symbol of name 'blue'. The other properties are not specified. An M-text that has this face is drawn with blue foreground.</p>
 <h3><b>MFace</b>* mface_cyan</h3>
<p>Cyan face. The variable <b>mface_cyan</b> points to a face that has the <b>Mforeground</b> property with value a symbol of name 'cyan'. The other properties are not specified. An M-text that has this face is drawn with cyan foreground.</p>
 <h3><b>MFace</b>* mface_yellow</h3>
<p>yellow face. The variable <b>mface_yellow</b> points to a face that has the <b>Mforeground</b> property with value a symbol of name 'yellow'. The other properties are not specified. An M-text that has this face is drawn with yellow foreground.</p>
 <h3><b>MFace</b>* mface_magenta</h3>
<p>Magenta face. The variable <b>mface_magenta</b> points to a face that has the <b>Mforeground</b> property with value a symbol of name 'magenta'. The other properties are not specified. An M-text that has this face is drawn with magenta foreground.</p>
 <h3>MSymbol Mface</h3>
<p>Key of a text property specifying a face. The variable <b>Mface</b> is a symbol of name 'face'<b>. A text property whose key is this symbol must have a pointer to an object of type </b><b>MFace</b><b>. This is a managing key.</b></p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
