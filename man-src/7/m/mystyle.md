---
title: "MyStyle(7)"
name: "mystyle"
section: "7"
letter: "m"
url: "/docs/linux/man/7-mystyle/"
description: "MyStyle – defines combination of color, font, style, background to be used together"
---

<p><b>MyStyle</b> - defines combination of color, font, style, background to be used together</p>

 <h2>CONFIGURATION OPTIONS</h2>
<dl> 
<dt>BackColor <i>color</i> </dt> 
<dd> <p>Specifies the background color associated with this style. <i>color</i> is a color definition in one of the color formats supported by AfterStep.</p> <p>BackColor is also used to calculate bevel colors used to draw a border around a widget.</p>   </dd> 
<dt>BackGradient <i>type</i> <i>from</i> <i>to</i> </dt> 
<dd> <p>Specifies that a gradient should be used as a background instead of a solid color. The gradient colors start at <i>from</i> and end at <i>to</i> . <i>from</i> and <i>to</i> are color definition in one of the supported color formats . If gradient includes at least one transparent color ( alpha value set to be below FF ), gradient will be alpha-blended over the root background image. <i>type</i> can be 1, 2, 3, 4, or 5:</p> <p> <br/> 1: Wharf-style diagonal gradient 2: Horizontal from top to bottom 3: Horizontal from top/bottom to center 4: Vertical from left to right 5: Vertical from left/right to center 6: Top-Left to Bottom Right diagonal ( same as 1 ) 7: Bottom-Left to Top-Right diagonal 8: Vertical Top to Bottom ( same as 2 ) 9: Horizontal Left to Right ( same as 4 )</p>   </dd> 
<dt>BackMultiGradient <i>type</i> <i>offset1</i> <i>color1</i> ... <i>offsetN</i> <i>colorN</i> </dt> 
<dd> <p>Specifies that a gradient should be used as a background instead of a solid color. The gradient colors start at <i>color1</i> and end at <i>colorN</i> . Each color has an <i>offset</i> associated with it. The <i>offset</i> is a number between 0.0 and 1.0, and specifies where in the gradient the colors are to be placed. The colors are in one of the color formats supported by AfterStep. At least two colors must be given. If gradient includes at least one transparent color ( alpha value set to be below FF ), gradient will be alpha-blended over the root background image. The offsets are non-decreasing numbers between 0.0 and 1.0. If the first offset is not 0.0, it will be set to 0.0. If the last offset is not 1.0, it will be set to 1.0. <i>type</i> may be any of the following:</p> <p> <br/> 6: Top-Left to Bottom Right diagonal 7: Bottom-Left to Top-Right diagonal 8: Vertical Top to Bottom 9: Horizontal Left to Right</p>   </dd> 
<dt>BackPixmap <i>type</i> <i>pixmap_name|color_name</i> </dt> 
<dd> <p>Specifies that a pixmap should be used as a background instead of a solid color. This option has two forms, depending on the value of <i>type</i> :</p> <p>If <i>type</i> is 125, 126, 127, 128, 130-144, 150-164 - the second parameter, <i>pixmap_name</i> must be the name of an image file which can be found in <i>PixmapPath</i> .</p> <p>If <i>type</i> is 129 or 149 the root pixmap (desktop background) will be used, and the optional second parameter must be a color with which the root pixmap will be shaded/tinted.</p> <p>Depending on the value of <i>type</i> AfterStep will render pixmap in many different ways :</p> </dd> 
<dt>125</dt> 
<dd>Image is SCALED to the size of the widget, and its opacity is used to set the shape of the widget/window decoration, achieving non-rectangular window effect.</dd> 
<dt>126</dt> 
<dd>Image is TILED to the size of the widget, and its opacity is used to set the shape of the widget/window decoration, achieving non-rectangular window effect.</dd> 
<dt>127</dt> 
<dd>Image is SCALED to the size of the widget.</dd> 
<dt>128</dt> 
<dd>Image is Tiled to the size of the image.</dd> 
<dt>129</dt> 
<dd>Underlying desktop background is tinted/shaded with the color specified with the second parameter.</dd> 
<dt>130</dt> 
<dd>Underlying desktop background is combined with tiled image, using &quot;allanon&quot; method - taking average of pixel values.</dd> 
<dt>131</dt> 
<dd>Underlying desktop background is alpha-blended with tiled image.</dd> 
<dt>132</dt> 
<dd>Underlying desktop background is tinted using pixel values of the tiled image, as a tint values on per-pixel basis.</dd> 
<dt>133</dt> 
<dd>Each pixel of underlying desktop background has value of tiled image's pixel added to it.</dd> 
<dt>134</dt> 
<dd>Each pixel of underlying desktop background has value of tiled image's pixel subtracted from it.</dd> 
<dt>135</dt> 
<dd>Result consists of pixels representing absolute value of difference between underlying desktop background and tiled image.</dd> 
<dt>136</dt> 
<dd>Underlying desktop background is darkened using luminocity of the tiled image's pixels.</dd> 
<dt>137</dt> 
<dd>Underlying desktop background is lightened using luminocity of the tiled image's pixels.</dd> 
<dt>138</dt> 
<dd>Underlying desktop background is &quot;screened&quot; by the tiled image.</dd> 
<dt>139</dt> 
<dd>Underlying desktop background is &quot;overlayed&quot; by the tiled image.</dd> 
<dt>140</dt> 
<dd>Underlying desktop background's hue is substituted with the hue of the tiled image.</dd> 
<dt>141</dt> 
<dd>Underlying desktop background's saturation is substituted with the saturation of the tiled image.</dd> 
<dt>142</dt> 
<dd>Underlying desktop background's value (in HSV colorspace) is substituted with the value of the tiled image.</dd> 
<dt>143</dt> 
<dd>Underlying desktop background is &quot;colorized&quot; by the tiled image.</dd> 
<dt>144</dt> 
<dd>Underlying desktop background is &quot;dissipated&quot; by the tiled image.</dd> 
<dt>149</dt> 
<dd>Underlying desktop background is tinted/shaded with the color specified with the second parameter. It differs from 129 so that desktop background could be both darkened and brightened. If tint color channel is greater the 7F (127 decimal) - then respective channel of background will be brightened.</dd> 
<dt>150 - 164</dt> 
<dd>Same as 130-144 but specified image is scaled to the size of the widget.    </dd> 
<dt>BlurSize</dt> 
<dd> <p>FIXME: add proper description here.</p>    </dd> 
<dt>DrawTextBackground [ <i>0|1</i> ]</dt> 
<dd> <p>Specifies that the area behind text drawn in this style should be cleared to <i>BackColor</i> . The argument is optional. If the argument is 0, this option is turned off; if it is omitted or is nonzero, the option is turned on.</p>   </dd> 
<dt>Font <i>font</i> </dt> 
<dd> <p>Specifies the font associated with this style. <i>font</i> copuld beeither a standard X11 font definition, or a filename of the TrueType font that could be found in FontPath. To specify the size of the TrueType font - use format like that : FontName.ttf-Size.</p> <p>Example : <br/> Font DefaultSans.ttf-14</p>   </dd> 
<dt>ForeColor <i>color</i> </dt> 
<dd> <p>Specifies the text color associated with this style. <i>color</i> is color definition in one of the color formats supported by AfterStep.</p>   </dd> 
<dt>Inherit &quot; <i>style_name</i> &quot;</dt> 
<dd> <p>Specifies a <i>MyStyle</i> to inherit options from. Options from <i>style_name</i> will override previously specified options for this style. <i>Inherit</i> is a good way to save memory and network bandwidth if the same <i>BackPixmap</i> is used for several styles, as the pixmap will only be loaded for the inherited style.</p>   </dd> 
<dt>MyStyle &quot; <i>style_name</i> &quot;</dt> 
 
<dt> <i>style_option</i> </dt> 
 
<dt>~MyStyle</dt> 
<dd> <p>Specifies the beginning of a look style definition. The style can be referred to later by <i>style_name</i> . <i>~MyStyle</i> ends a look style definition.</p>    </dd> 
<dt>Overlay</dt> 
<dd> <p>FIXME: add proper description here.</p>   </dd> 
<dt>SliceXEnd <i>val</i> </dt> 
<dd> <p>When used with scalable BackPixmap it will make image sliced instead scaled. Which means that its borders will remain unchanged, but center part will get tiled to fill empty space. SliceXEnd is the left edge of the right border.</p>   </dd> 
<dt>SliceXStart <i>val</i> </dt> 
<dd> <p>When used with scalable BackPixmap it will make image sliced instead scaled. Which means that its borders will remain unchanged, but center part will get tiled to fill empty space. SliceXStart is the width of the left border.</p>   </dd> 
<dt>SliceYEnd <i>val</i> </dt> 
<dd> <p>When used with scalable BackPixmap it will make image sliced instead scaled. Which means that its borders will remain unchanged, but center part will get tiled to fill empty space. SliceYEnd is the top edge of the bottom border.</p>   </dd> 
<dt>SliceYStart <i>val</i> </dt> 
<dd> <p>When used with scalable BackPixmap it will make image sliced instead scaled. Which means that its borders will remain unchanged, but center part will get tiled to fill empty space. SliceYStart is the height of the top border.</p>   </dd> 
<dt>TextStyle <i>style</i> </dt> 
<dd> <p>Specifies the text <i>style</i> associated with this style. <i>style</i> can be 0, 1, or 2:</p> <p> <br/> 0: normal text 1: embossed 3D text 2: sunken 3D text 3: text has shade above the text 4: text has shade below the text 5: thick embossed 3D text 6: thick sunken 3D text 7: text is outlined with contrasting color on upper edge of a glyph. 8: text is outlined with contrasting color on bottom edge of a glyph. 9: text is outlined with contrasting color all around a glyph.</p>   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>MyStyle 's are the means to define how widgets (menu items, titlebars, wharf buttons, Pager desktops, etc. ) should be rendered. It defines widget's background (solid color, gradient, textured image and/or semitransparent texture), shape - making widget non-rectangular, text font, text 3D style, widget's border bevel colors.</p>
<p>All the GUI elements are rendered using consistent approach in every module and every part of the AfterStep. Interface is build from so called TBars. TBar is rectangular area that may be focused(hilited) or unfocused and pressed or unpressed. TBAR STRUCTURE Each TBar has the following structure :</p>
<p>- the background of the TBar, which is defined by MyStyle and state of the bar - there are two MyStyles assigned to each TBar - one for focused and one for unfocused state.</p>
<p>- tiles of the TBar. Tiles are smaller features that gets arranged inside the bar according to its size, alignment, position and order. Tiles could be static icons ( cannot be pressed ); blocks of buttons - each having two shapes - pressed and normal; Text labels; Empty space tiles. There could be up to 256 tiles, each residing on one of the cells in 8x8 grid. Several tiles could reside in single cell, in which case they get superimposed on top of each other.</p>
<p>- bevel of the TBar. When TBar is rendered all of its tiles are superimposed on top of its background, and resulting image will have a 3D bevel drawn on it, using colors from same MyStyle as used for background. Bevel could be switched off partially or entirely. Respective configuration options has been added where appropriate. When TBar is pressed - its bevel is inverted. TBAR RENDERING When TBar is rendered all of its elements gets superimposed on top of each other using one of 13 blending methods supported by libAfterImage, with default being simple alphablending. See MyFrame configuration for more details. This is refrred to as &quot;Composition Method&quot;.</p>
