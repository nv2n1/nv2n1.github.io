---
title: "m17nCharacter(3)"
name: "m17ncharacter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ncharacter/"
description: "m17nCharacter_-_Chara – – Character objects and API for them."
---

<p>m17nCharacter_-_Chara – - Character objects and API for them.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define MCHAR_MAX
Maximum character code.</code></pre><h3>Functions</h3><p>MSymbol mchar_define_property (const char *name, MSymbol type) Define a character property. void * mchar_get_prop (int c, MSymbol key) Get the value of a character property. int mchar_put_prop (int c, MSymbol key, void *val) Set the value of a character property. MCharTable * mchar_get_prop_table (MSymbol key, MSymbol *type) Get the char-table for a character property.</p><h3>Variables: Keys of character properties</h3><p>These symbols are used as keys of character properties.</p><p>MSymbol Mscript Key for script. MSymbol Mname Key for character name. MSymbol Mcategory Key for general category. MSymbol Mcombining_class Key for canonical combining class. MSymbol Mbidi_category Key for bidi category. MSymbol Msimple_case_folding Key for corresponding single lowercase character. MSymbol Mcomplicated_case_folding Key for corresponding multiple lowercase characters. MSymbol Mcased Key for values used in case operation. MSymbol Msoft_dotted Key for values used in case operation. MSymbol Mcase_mapping Key for values used in case operation. MSymbol Mblock Key for script block name.</p><h2>Detailed Description</h2>
<p>Character objects and API for them.</p>
<p>The m17n library represents a <i>character</i> by a character code (an integer). The minimum character code is 0<i>. The maximum character code is defined by the macro </i><b>MCHAR_MAX</b><i>. It is assured that </i><b>MCHAR_MAX</b><i> is not smaller than 0x3FFFFF</i><b> (22 bits).</b></p>
<p>Characters 0<b> to 0x10FFFF</b> are equivalent to the Unicode characters of the same code values.</p>
<p>A character can have zero or more properties called <i>character</i> <i>properties</i>. A character property consists of a <i>key</i> and a <i>value</i>, where key is a symbol and value is anything that can be cast to (void *)<i>. 'The character property that belongs</i> <i>to character C and whose key is K' may be shortened to 'the K</i> <i>property of C'.</i> <br/>
</p>

 <h2>Macro Definition Documentation</h2> <h3>#define MCHAR_MAX</h3>
<p>Maximum character code. The macro <b>MCHAR_MAX</b> gives the maximum character code.</p>
 <h2>Variable Documentation</h2> <h3>MSymbol Mscript</h3>
<p>Key for script. The symbol <b>Mscript</b> has the name 'script'<b> and is used as the key of a character property. The value of such a property is a symbol representing the script to which the character belongs.</b></p>
<p>Each symbol that represents a script has one of the names listed in the <i>Unicode Technical Report #24</i>.</p>
 <h3>MSymbol Mname</h3>
<p>Key for character name. The symbol <b>Mname</b> has the name 'name'<b> and is used as the key of a character property. The value of such a property is a C-string representing the name of the character.</b></p>
 <h3>MSymbol Mcategory</h3>
<p>Key for general category. The symbol <b>Mcategory</b> has the name 'category'<b> and is used as the key of a character property. The value of such a property is a symbol representing the </b><i>general category</i><b> of the character.</b></p>
<p>Each symbol that represents a general category has one of the names listed as abbreviations for <i>General Category</i> in Unicode.</p>
 <h3>MSymbol Mcombining_class</h3>
<p>Key for canonical combining class. The symbol <b>Mcombining_class</b> has the name 'combining-class'<b> and is used as the key of a character property. The value of such a property is an integer that represents the </b><i>canonical combining class</i><b> of the character.</b></p>
<p>The meaning of each integer that represents a canonical combining class is identical to the one defined in Unicode.</p>
 <h3>MSymbol Mbidi_category</h3>
<p>Key for bidi category. The symbol <b>Mbidi_category</b> has the name 'bidi-category'<b> and is used as the key of a character property. The value of such a property is a symbol that represents the </b><i>bidirectional category</i><b> of the character.</b></p>
<p>Each symbol that represents a bidirectional category has one of the names listed as types of <i>Bidirectional Category</i> in Unicode.</p>
 <h3>MSymbol Msimple_case_folding</h3>
<p>Key for corresponding single lowercase character. The symbol <b>Msimple_case_folding</b> has the name 'simple-case-folding'<b> and is used as the key of a character property. The value of such a property is the corresponding single lowercase character that is used when comparing M-texts ignoring cases.</b></p>
<p>If a character requires a complicated comparison (i.e. cannot be compared by simply mapping to another single character), the value of such a property is 0xFFFF<b>. In this case, the character has another property whose key is </b><b>Mcomplicated_case_folding</b><b>.</b></p>
 <h3>MSymbol Mcomplicated_case_folding</h3>
<p>Key for corresponding multiple lowercase characters. The symbol <b>Mcomplicated_case_folding</b> has the name 'complicated-case-folding'<b> and is used as the key of a character property. The value of such a property is the corresponding M-text that contains a sequence of lowercase characters to be used for comparing M-texts ignoring case.</b></p>
 <h3>MSymbol Mcased</h3>
<p>Key for values used in case operation. The symbol <b>Mcased</b> has the name 'cased'<b> and is used as the key of charater property. The value of such a property is an integer value 1, 2, or 3 representing 'cased', 'case-ignorable', and both of them respective. See the Unicode Standard 5.0 (Section 3.13 Default Case Algorithm) for the detail.</b></p> <h3>MSymbol Msoft_dotted</h3>
<p>Key for values used in case operation. The symbol <b>Msoft_dotted</b> has the name 'soft-dotted'<b> and is used as the key of charater property. The value of such a property is </b><b>Mt</b><b> if a character has 'Soft_Dotted' property, and </b><b>Mnil</b><b> otherwise. See the Unicode Standard 5.0 (Section 3.13 Default Case Algorithm) for the detail.</b></p>
 <h3>MSymbol Mcase_mapping</h3>
<p>Key for values used in case operation. The symbol <b>Mcase_mapping</b> has the name 'case-mapping'<b> and is used as the key of charater property. The value of such a property is a plist of three M-Texts; lower, title, and upper of the corresponding character. See the Unicode Standard 5.0 (Section 5.18 Case Mappings) for the detail.</b></p>
 <h3>MSymbol Mblock</h3>
<p>Key for script block name. The symbol <b>Mblock</b> the name 'block'<b> and is used as the key of charater property. The value of such a property is a symbol representing a script block of the corresponding character.</b></p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
