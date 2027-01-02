---
title: "kitten-choose-fonts(1)"
name: "kitten-choose-fonts"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kitten-choose-fonts/"
description: "kitten-choose-fonts – kitten Documentation"
---

<p>kitten-choose-fonts - kitten Documentation</p> <h2>Overview</h2>
<p>Terminal aficionados spend all day staring at text, as such, getting text rendering just right is very important. kitty has extremely powerful facilities for fine-tuning text rendering. It supports OpenType features &lt;https://en.wikipedia.org/wiki/List_of_typographic_features&gt; to select alternate glyph shapes, and Variable fonts &lt;https://en.wikipedia.org/wiki/Variable_font&gt; to control the weight or spacing of a font precisely. You can also <b>select which font is used to</b> <b>render particular unicode codepoints</b> and you can <b>modify</b> <b>font metrics</b> and even <b>adjust the gamma curves</b> used for rendering text onto the background color.</p>
<p>The first step is to select the font faces kitty will use for rendering regular, bold and italic text. kitty comes with a convenient UI for choosing fonts, in the form of the <i>choose-fonts</i> kitten. Simply run:</p> 
<pre>kitten choose-fonts
</pre>
<p>and follow the on screen prompts.</p>
<p>First, choose the family you want, the list of families can be easily filtered by typing a few letters from the family name you are looking for. The family selection screen shows you a preview of how the family looks.</p>
<p>Once you select a family by pressing the <b>Enter</b> key, you are shown previews of what the regular, bold and italic faces look like for that family. You can choose to fine tune any of the faces. Start with fine-tuning the regular face by pressing the <b>R</b> key. The other styles will be automatically adjusted based on what you select for the regular face.</p>
<p>You can choose a specific style or font feature by clicking on it. A precise value for any variable axes can be selected using the slider, in the screenshot above, the font supports precise weight adjustment. If you are lucky the font designer has included descriptive names for font features, which will be displayed, if not, consult the documentation of the font to see what each feature does.</p> <h2>The font specification syntax</h2>
<p>If you don't like the choose fonts kitten or simply want to understand and write font selection options into <b>kitty.conf</b> yourself, read on.</p>
<p>There are four font face selection keys: <i>font_family</i>, <i>bold_font</i>, <i>italic_font</i> and <i>bold_italic_font</i>. Each of these supports the syntax described below. Their values can be of three types, either a font family name, the keyword <b>auto</b> or an extended <b>key=value</b> syntax for specifying font selection precisely.</p>
<p>If a font family name is specified kitty will use Operating System APIs to search for a matching font. The keyword <b>auto</b> means kitty will choose a font completely automatically, typically this is used for automatically selecting bold/italic variants once the <b>font_family</b> is set. The bold and italic variants will then automatically use the same set of features as the main face.</p>
<p>To specify font face selection more precisely, a <b>key=value</b> syntax is used. First, let's look at a few examples:</p> 
<pre># Select by family only, actual face selection is automatic
font_family family=&quot;Fira Code&quot;
# Select an exact face by Postscript name
font_family postscript_name=FiraCode
# Select an exact face by family with features and variable weight
font_family family=SourceCodeVF variable_name=SourceCodeUpright features=&quot;+zero cv01=2&quot; wght=380
</pre>
<p>The following are the known keys, any other keys are names of <i>variable axes</i>, that is, they are used to set the variable value for some font characteristic.</p> <dl> 
<dt><b><b>family</b></b></dt> 
<dd>A font family name. A family typically has multiple actual font faces, such as bold and italic variants. One or more of the faces can even be variable, allowing fine tuning of font characteristics.</dd> 
<dt><b><b>style</b></b></dt> 
<dd>A style name to choose a particular font from a given family. Useful only with the <b>family</b> key, when no more precise methods for face selection are specified. Can also be used to specify a named variable style for variable fonts.</dd> 
<dt><b><b>postscript_name</b></b></dt> 
<dd>The actual postscript name for a font face. This allows selecting a particular variant within a font family. But note that postscript names are usually insufficient for selecting variable fonts.</dd> 
<dt><b><b>full_name</b></b></dt> 
<dd>This can be used to select a particular font face in a family. However, it is less precise than <b>postscript_name</b> and should not generally be used.</dd> 
<dt><b><b>variable_name</b></b></dt> 
<dd>Some families with variable fonts actually contain multiple font files. For example, a family could have variable weights with one font file containing upright variable weight faces and another containing italic variable weight faces. Well designed fonts use a <i>variable name</i> to distinguish between such files. Should be used in conjunction with <b>family</b> to select a particular variable font file.</dd> 
<dt><b><b>features</b></b></dt> 
<dd>A space separated list of OpenType font features to enable/disable or select a value of, for this font. Consult the documentation for the font family to see what features it supports and their effects. The exact syntax for specifying features is documented by HarfBuzz &lt;https://harfbuzz.github.io/harfbuzz-hb-common.html#hb-feature-from-string&gt;</dd> 
<dt><b><b>system</b></b></dt> 
<dd>This can be used to pass an arbitrary string, usually a family or full name to the OS font selection APIs. Should not be used in conjunction with any other keys. Is the same as specifying just the font name without any keys.</dd>
</dl><p>In addition to these keys, any four letter key is treated as the name of a variable characteristic of the font. Its value is used to set the value for the name.</p> <h2>Author</h2>
<p>Kovid Goyal</p> <h2>Copyright</h2>
<p>2026, Kovid Goyal</p>
