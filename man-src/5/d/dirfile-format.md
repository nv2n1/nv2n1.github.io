---

title: "dirfile-format(5)"
name: "dirfile-format"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dirfile-format/"
description: "dirfile-format – the dirfile database format specification file"
---

<p>dirfile-format – the dirfile database format specification file</p> <h2>DESCRIPTION</h2>
<p>The <i>dirfile format specification</i> fully specifies the raw and derived time streams and auxiliary information for a <b><a href="/docs/linux/man/5-dirfile/">dirfile</a></b>(5) database.</p>
<p>The format specification is contained in one or more case-sensitive text files located in the dirfile tree. Each file is known as a <i>fragment</i>. The primary fragment is the file called <b>format</b> located in the base dirfile directory. This file may contain only part of the format specification, and may reference other fragments (using the <b>/INCLUDE</b> directive) containing further format specification. This inclusion mechanism may be nested arbitrarily deep.</p>
<p>The explicit text encoding of these files is not specified by these Standards, but it must be 7-bit ASCII compatible. Examples of acceptable character encodings include all the ISO 8859 character sets (<i>i.e.</i> Latin-1 through Latin-10, among others), as well as the UTF-8 encoding of Unicode and UCS.</p>
<p>This document primarily describes the latest version of the Standards (Version 10); differences with previous versions are noted where relevant. A complete list of changes between versions is given in the <b>HISTORY</b> section below.</p>
 <h2>SYNTAX</h2>
<p>The format specification is composed of field specification lines and directive lines, optionally separated by blank lines or lines containing only whitespace. Lines are separated by the line-feed character (0x0A). Unless escaped (see below), the hash mark (<b>#</b>) is the comment delimiter; the comment delimiter, and any text following it to the end of the line, is ignored.</p>
 <h3>Tokens</h3>
<p>Both field specification lines and directive lines consist of several tokens separated by whitespace. Whitespace consists of one or more whitespace characters. These are: space (0x20), horizontal tab (0x09), vertical tab (0x0B), form-feed (0x0C), and carriage return (0x0D). The first token of a directive line is always a <i>reserved word</i>. The first token of a field specification line is never a reserved word. Any amount of whitespace may precede the first token on a line.</p>
<p>Since tokens are separated by whitespace, to include a whitespace character in a token, it must either escaped by preceding it by a backslash character (<b>\</b>), or be replaced by a <i>character escape sequence</i> (see below), or else the token must be enclosed in quotation marks (<b>&quot;</b>). The quotation marks themselves are stripped from the token. The <i>null-token</i> (that is, the token consisting of zero characters) may be specified by a pair of quotation marks with nothing between them (<b>&quot;&quot;</b>). To include a literal quotation mark in a token, it must be escaped (<b>\&quot;</b>). Similarly, a hash mark may be included in a token by including it in a quoted token or else by escaping it (<b>\#</b>), otherwise the hash mark is understood as the comment delimiter.</p>
<p>It is a syntax error to have a line which contains unmatched quotation marks, or in which the last character is the backslash character.</p>
<p>Several characters when escaped by a preceding backslash character are interpreted as special characters in tokens. The character escape sequences are:</p> <dl> 
<dt><b>\a</b></dt> 
<dd>an alert (bell) character (ASCII 0x07 / U+0007)</dd> 
<dt><b>\b</b></dt> 
<dd>a backspace character (ASCII 0x08 / U+0008)</dd> 
<dt><b>\e</b></dt> 
<dd>an escape character (ASCII 0x1B / U+001B)</dd> 
<dt><b>\f</b></dt> 
<dd>a form-feed character (ASCII 0x0C / U+000C)</dd> 
<dt><b>\n</b></dt> 
<dd>a line-feed character (ASCII 0x0A / U+000A)</dd> 
<dt><b>\r</b></dt> 
<dd>a carriage return character (ASCII 0x0D / U+000D)</dd> 
<dt><b>\t</b></dt> 
<dd>a horizontal tab character (ASCII 0x09 / U+0009)</dd> 
<dt><b>\v</b></dt> 
<dd>a vertical tab character (ASCII 0x0B / U+000B)</dd> 
<dt><b>\\</b></dt> 
<dd>a backslash character (ASCII 0x5C / U+005C)</dd> 
<dt><b>\</b><i>ooo</i></dt> 
<dd>the single byte given by the octal number <i>ooo</i> (1 to 3 octal digits).</dd> 
<dt><b>\x</b><i>hh</i></dt> 
<dd>the single byte given by the hexadecimal number <i>hh</i> (1 or 2 hexadecimal digits).</dd> 
<dt><b>\u</b><i>hhhhhhh</i></dt> 
<dd>the UTF-8 byte sequence encoding the Unicode code point given by the hexadecimal number <i>hhhhhhh</i> (1 to 7 hexadecimal digits).</dd>
</dl> <p>Any other character which is escaped is interpreted as the character itself. (<i>i.e.</i> <b>\c</b> is interpreted as <b>c</b>; also, as pointed out above, <b>\&quot;</b> and <b>\#</b> are interpreted as simply <b>&quot;</b> and <b>#</b>, without their special meanings).</p>
<p>No token may contain the NULL character (ASCII 0x00 / U+0000). Furthermore, although support is present to create UTF-8 byte sequences, tokens are not required to be valid UTF-8 sequences. Any byte sequence not containing the NULL character forms a valid token. However, there may be further restrictions on allowed characters for a token in a particular situation, (for example, when used as a field name).</p>
<p>Standards Version 5 and earlier do not recognise the character escape sequences, nor allow quoting of tokens. As a result, they prohibit both whitespace and the comment delimiter from being used in tokens.</p>
 <h2>DIRECTIVES</h2>
<p>There are ten <i>directives</i>, each specified by a different <i>reserved word</i>, which cannot be used as field names in the dirfile. As of Standards Version 8, all reserved words start with an initial forward slash (<b>/</b>), to distinguish them from field names. Standards Versions 5, 6, and 7 permitted the omission of the initial forward slash, while in Standards Version 4 and earlier, reserved words may not have an initial forward slash. Like the rest of the format specification, directives are case sensitive.</p>
<p>A number of the directives have <i>fragment scope</i>. A directive with fragment scope only applies to the fragment in which it is present, plus any sub-fragments indicated by the <b>/INCLUDE</b> directive, but only if those sub-fragments don't have their own corresponding directive. Directives which have fragment scope are: <b>/ENCODING</b>, <b>/ENDIAN</b>, <b>/FRAMEOFFSET</b>, and <b>/PROTECT</b>. Because of these scoping rules, different portions of the dirfile may have different encodings, endiannesses, frame offsets, or protection levels.</p>
<p>If a directive with fragment scope appears more than once in a fragment, only the last such directive is honoured, with the exception that the effect of a directive is not propagated to sub-fragments if the directive line appears after the sub-fragment is included. The scoping rules of the remaining directives are discussed below.</p>

<dl> 
<dt><b>/ALIAS</b></dt> 
<dd>The /ALIAS directive defines an alternate name for a field defined elsewhere in the format specification (called the &quot;target&quot;). Aliases may not be used as the parent field in a <b>/META</b> directive, but are in most other ways indistinguishable from the target's original, canonical name. Aliases may be chained (that is, the target name appearing in an /ALIAS directive may itself be an alias). In this case, the new alias is another name for the target's own target. Just as there is no requirement that the input fields of a derived field exist, it is not an error for the target of an alias to not exist. Syntax is:</dd>
<dd><b>/ALIAS</b> <i>&lt;name&gt; &lt;target&gt;</i></dd><dd>A metafield alias may defined using the <i>&lt;parent-field&gt;</i>/<i>&lt;alias-name&gt;</i> syntax for <i>name</i> in the /ALIAS directive. No restriction is placed on <i>target</i>; specifically, a metafield alias may target a top-level field, or a metafield of with a different parent; conversely, a top-level alias may target a metafield.</dd> 
 
<dd>A metafield alias may never appear as the parent part of a metafield field code, even if it refers to a top-level field. That is, given the valid format:</dd>
<dd>aaaa <b>RAW UINT8</b> 1 <br/> aaaa/bbbb <b>CONST FLOAT64</b> 0.0 <br/> cccc <b>RAW UINT8</b> 1 <br/> <b>/ALIAS</b> cccc/dddd aaaa</dd><dd>the metafield <i>aaaa/bbbb</i> may not be referred to as <i>cccc/dddd/bbbb</i>, even though <i>cccc/dddd</i> is a valid field code referring to <i>aaaa</i>.</dd> 
 
<dd>This is not true of top-level aliases: if <i>eeee</i> is an alias of <i>ffff</i>, then <i>ffff/gggg</i>, a metafield of <i>ffff</i>, may be referred to as <i>eeee/gggg</i> as well.</dd> 
 
<dd>The /ALIAS directive has no scope: it is processed immediately. It appeared in Standards Version 9.</dd></dl>
<dl> 
<dt><b>/ENCODING</b></dt> 
<dd>The /ENCODING directive specifies the encoding scheme used to encode binary files in the dirfile. The encoding scheme may be one of the predefined names listed below, which are described in more detail in <b><a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a></b>(5), or any other site-specific encoding scheme. The predefined scheme names are:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>The dirfile is unencoded.</dd> 
<dt><b>bzip2</b></dt> 
<dd>The dirfile is compressed using the bzip2 compression scheme.</dd> 
<dt><b>flac</b></dt> 
<dd>The dirfile is compressed using the flac compression scheme.</dd> 
<dt><b>gzip</b></dt> 
<dd>The dirfile is compressed using the gzip compression scheme.</dd> 
<dt><b>lzma</b></dt> 
<dd>The dirfile is compressed using the LZMA compression scheme.</dd> 
<dt><b>slim</b></dt> 
<dd>The dirfile is compressed using the slim compression scheme.</dd> 
<dt><b>sie</b></dt> 
<dd>The dirfile is sample-index encoded (a variant of run-length encoding).</dd> 
<dt><b>text</b></dt> 
<dd>The dirfile is text encoded.</dd> 
<dt><b>zzip</b></dt> 
<dd>The dirfile is compressed and encapsulated using the zzip compression scheme.</dd> 
<dt><b>zzslim</b></dt> 
<dd>The dirfile is compressed and encapsulated using a combination of the zzip and slim compression schemes.</dd>
</dl>
<p>Implementations should fail gracefully when encountering an unknown encoding scheme. If no encoding scheme is specified, behaviour is implementation dependent. Syntax is:</p>
<dl> 
 
<dd><b>/ENCODING <i>&lt;scheme&gt; </i>[<i>&lt;enc-datum&gt;</i>]</b></dd>
</dl>
<p>The <i>enc-datum</i> token provides additional data for certain encoding schemes; see <b><a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a></b>(5) for details. The form of enc-datum is not specified.</p>
<p>The /ENCODING directive has <i>fragment scope</i>. It appeared in Standards Version 6. The predefined schemes <b>sie</b>, <b>zzip</b>, and <b>zzslim</b>, and the optional <i>enc-datum</i> token, appeared in Standards Version 9; the predefined scheme <b>lzma</b> appeared in Standards Version 7; all other predefined schemes appeared in Standards Version 6.</p> <dl> 
<dt><b>/ENDIAN</b></dt> 
<dd>The /ENDIAN directive specifies the endianness of the raw data in the database. The assumed endianness of raw data in dirfiles which omit this directive is implementation dependent. Syntax is:</dd>
<dd><b>/ENDIAN</b> ( <b>big</b> | <b>little</b> ) [ <b>arm</b> ]</dd></dl>
<p>where the &quot;arm&quot; token should be included if double precision floating point data are stored in the ARM middle-endian format. The /ENDIAN directive has <i>fragment scope</i>. It appeared in Standards Version 5. The optional <b>arm</b> token appeared in Standards Version 8.</p> <dl> 
<dt><b>/FRAMEOFFSET</b></dt> 
<dd>The /FRAMEOFFSET directive specifies the frame number of the first frame for which data exists in binary files associated with <b>RAW</b> fields. Syntax is:</dd>
<dd><b>/FRAMEOFFSET </b><i>&lt;integer&gt;</i></dd></dl>
<p>The /FRAMEOFFSET directive has <i>fragment scope</i>. It appeared in Standards Version 1.</p> <dl> 
<dt><b>/HIDDEN</b></dt> 
<dd>The /HIDDEN directive indicates that the specified field name is <i>hidden</i>. The difference (if any) between a field name which is <i>hidden</i> and one that is not is implementation dependent. Hiddenness is not inherited by metafields of the specified field. Hiddenness applies to the name, not the field itself; it does not hide all aliases of the field-name, and if field-name an alias, the alias is hidden, not its target. Syntax is:</dd>
<dd><b>/HIDDEN </b>&lt;field-name&gt;</dd></dl>
<p>A /HIDDEN directive must appear after the specification of <i>field-name</i>, (which occurs either in a field specification line, or an <b>/ALIAS</b> directive, or a <b>/META</b> directive) in the same fragment.</p>
<p>The /HIDDEN directive has no scope: it is processed immediately. It appeared in Standards Version 9.</p> <dl> 
<dt><b>/INCLUDE</b></dt> 
<dd>The /INCLUDE directive specifies another file (called a <i>fragment</i>) to parse for additional format specification for the dirfile. The inclusion is processed immediately, before the fragment containing the /INCLUDE directive (the <i>parent fragment</i>) is parsed further. RAW fields specified in the included fragment are located in the directory containing the fragment file, and not in the directory containing the parent fragment, and the binary file encoding may be different for each fragment. The fragment may be specified either with an absolute path, or else a path relative to the directory containing the parent fragment.</dd>
<dd>The /INCLUDE directive may optionally specify a <i>prefix</i> and/or <i>suffix</i> to apply to field names defined in the included fragment. If present, affixes are applied to all field-names (including aliases) defined in the included fragment and any fragments it further includes. Affixes nest, with the affixes of the deepest inclusion innermost. Affixes are not applied to the names of binary files associated with <b>RAW</b> fields. Syntax is:</dd><dd><b>/INCLUDE </b><i>&lt;file&gt; </i>[<i>&lt;namespace&gt;</i><b>.</b>][<i>&lt;prefix&gt;</i>] [<i>&lt;suffix&gt;</i>]</dd></dl>
<p>To specify only <i>suffix</i>, the null-token (<b>&quot;&quot;</b>) may be used as <i>prefix</i>.</p>
<p>A <i>namespace</i> may also be specified in an /INCLUDE directive by prepending it to <i>prefix</i>. The namespace and prefix are separated by a dot (<b>.</b>). The dot is required whenever a namespace is specified: if the prefix is empty, the third token should be just the namespace followed by a trailing dot. If a namespace is specified, that namespace, relative to the including fragment's root namespace, becomes the root namespace of the included fragment. If no namespace is specified in the /INCLUDE directive, then the current namespace (specified by a previous /NAMESPACE directive) is used as the root namespace of the included fragment. That is, if the current namespace is <i>current_space</i>, then the statement:</p>
<dl> 
 
<dd><b>/INCLUDE <i>file newspace</i><b>.</b></b></dd>
</dl>
<p>is equivalent to</p>
<dl> 
 
<dd><b>/NAMESPACE <i>newspace</i></b> <br/> <b>/INCLUDE <i>file</i></b> <br/> <b>/NAMESPACE <i>current_space</i></b></dd>
</dl>
<p>As a result, if no namespace is provided, and there has been no previous /NAMESPACE directive, the included fragment will have the same root namespace as the including fragment.</p>
<p>The /INCLUDE directive has no scope: it is processed immediately. It appeared in Standards Version 3. The optional <i>prefix</i> and <i>suffix</i> appeared in Standards Version 9. The optional <i>namespace</i> appeared in Standards Version 10.</p> <dl> 
<dt><b>/META</b></dt> 
<dd>The /META directive specifies a metafield attached to a particular parent field. The field metadata may be of any allowed type except <b>RAW</b>. Metafields are retrieved in exactly the same way as regular field data, but the <i>field code</i> specified consists of the parent and metafield names joined with a forward slash:</dd>
<dd><i>&lt;parent-field&gt;</i><b>/</b><i>&lt;meta-field&gt;</i></dd></dl>
<p>META fields may not be specified before their parent field has been. Syntax is:</p>
<dl> 
 
<dd><b>/META</b> <i>&lt;parent-field&gt;</i> {field specification line}</dd>
</dl>
<p>The <i>&lt;parent-field&gt;</i> code may not be an alias. As an illustration of this concept,</p>
<dl> 
 
<dd><b>/META</b> pfield meta <b>CONST FLOAT64</b> 3.291882</dd>
</dl>
<p>provides a scalar metadatum called <i>meta</i> with value 3.291882 attached to the field <i>pfield</i>. This particular metafield may be referred to by the <i>field code</i> &quot;pfield/meta&quot;. Note that different parent fields may have metafields with the same name, since all references to metafields must include the parent field name. Metafields may not themselves have further sub-metafields.</p>
<p>As an alternative to the /META directive, starting with Standards Version 7, a metafield may be specified by a standard field specification line, using</p>
<dl> 
 
<dd><i>&lt;parent-field&gt;</i><b>/</b><i>&lt;meta-field&gt;</i></dd>
</dl>
<p>as the field name. That is, the above example metafield could have also been specified as:</p>
<dl> 
 
<dd>pfield/meta <b>CONST FLOAT64</b> 3.291882</dd>
</dl>
<p>The /META directive has no scope: it is processed immediately. It appeared in Standards Version 6.</p> <dl> 
<dt><b>/NAMESPACE</b></dt> 
<dd>The /NAMESPACE directive changes the <i>current namespace</i>for<i>subsequent</i>field<i>specification</i>lines. Syntax is:</dd>
<dd><b>/NAMESPACE </b><i>&lt;subspace&gt;</i></dd></dl>
<p>The <i>subspace</i> specified is relative to the current fragment's root namespace. If <i>subspace</i> is the null-token (<b>&quot;&quot;</b>) the current namespace will be set back to the root namespace. Otherwise, the current namespace will be changed to the concatenation of the root namespace with subspace, with the two parts separated by a dot:</p>
<dl> 
 
<dd><i>rootspace</i><b>.</b><i>subspace</i></dd>
</dl>
<p>If <i>rootspace</i> is empty, the intervening dot is omitted, and the current namespace is simply <i>subspace</i>.</p>
<p>By default, all field codes, both field names for newly specified fields, and field codes used as inputs to fields or targets for aliases, are placed in the current namespace, unless they start with an initial dot, in which case the current namespace is ignored, and they're placed instead in the fragment's root namespace. See the <b>Namespaces</b> section for further details.</p>
<p>The /NAMESPACE directive has no scope: it is processed immediately. For the effects of changing the current namespace on included fragments, see the /INCLUDE directive above. The effects of a /NAMESPACE directive never propagate upwards to parent fragments. It appeared in Standards Version 10.</p> <dl> 
<dt><b>/PROTECT</b></dt> 
<dd>The /PROTECT directive specifies the advisory protection level of the current fragment and of the <b>RAW</b> fields defined therein. The protection level indicates whether writing to the fragment, or the binary data on disk is permitted. Syntax is:</dd>
<dd><b>/PROTECT </b><i>&lt;level&gt;</i></dd></dl>
<p>Four advisory protection levels are defined:</p>
<dl> 
<dt><i>none</i></dt> 
<dd>No protection at all: data and metadata may be freely changed. This is the default, if no /PROTECT directive is present.</dd> 
<dt><i>format</i></dt> 
<dd>The dirfile metadata is protected from change, but <b>RAW</b> data on disk may be modified.</dd> 
<dt><i>data</i></dt> 
<dd>The <b>RAW</b> data on disk is protected from change, but metadata may be modified.</dd> 
<dt><i>all</i></dt> 
<dd>Both metadata and data on disk are protected from change.</dd>
</dl>
<p>The /PROTECT directive has <i>fragment scope</i>. It appeared in Standards Version 6.</p> <dl> 
<dt><b>/REFERENCE</b></dt> 
<dd>The /REFERENCE directive specifies the name of the field to use as the dirfile's reference field (see <b><a href="/docs/linux/man/5-dirfile/">dirfile</a></b>(5)). If no /REFERENCE directive is specified, the first <b>RAW</b> field encountered is used as the reference field. The /REFERENCE directive must specify a <b>RAW</b> field. Syntax is:</dd>
<dd><b>/REFERENCE </b><i>&lt;field-code&gt;</i></dd></dl>
<p>The /REFERENCE directive has <i>global scope</i>: if multiple /REFERENCE directives appear in the dirfile metadata, only the last such is honoured. It appeared in Standards Version 6.</p> <dl> 
<dt><b>/VERSION</b></dt> 
<dd>The /VERSION directive specifies the particular version of the Dirfile Standards to which the dirfile format specification conforms. This directive should occur before any version dependent syntax is encountered. As of Standards Version 6, no such syntax exists, and this directive is provided primarily to ease forward compatibility. Syntax is:</dd>
<dd><b>/VERSION </b><i>&lt;integer&gt;</i></dd></dl>
<p>The /VERSION directive has <i>immediate scope</i>: its effect is immediate, and it applies only to metadata below it, including and propagating downwards to sub-fragments after the directive.</p>
<p>In Standards Version 8 and earlier, its effect also propagates upwards back to the parent fragment, and affects subsequent metadata. Starting with Standards Version 9, this no longer happens. As a result, a /VERSION directive which indicates a version of 9 or later never propagates upwards; additionally, /VERSION directives found in subfragments included in a Version 9 or later fragment aren't propagated upwards into that fragment, regardless of the Version of the subfragments. The /VERSION directive appeared in Standards Version 5.</p>  <h2>FIELD SPECIFICATION LINES</h2>
<p>Any line which does not start with a <i>reserved word</i> is assumed to be a field specification line. A field specification line consists of at least two tokens. The first token is the <i>field name</i>. The second token is the <i>field type</i>. Subsequent tokens are field parameters. The meaning and number these parameters depends on the field type specified.</p>
 <h3>Field Names</h3>
<p>The first token in a field specification line is the <i>field name</i>. The field name consists of one or more characters, excluding both ASCII control characters (the bytes 0x01 through 0x1F), and the characters</p>
<dl> 
 
<dd><b>&amp;	/	;	&lt;	&gt;	|	.</b></dd>
</dl>
<p>which are reserved (but see below for the use of <b>/</b> to specify metafields). The dot (<b>.</b>) is allowed in Standards Version 5 and earlier. The ampersand, semicolon, less-than sign, greater-than sign, and vertical line (<b>&amp; ; &lt; &gt; |</b>) are allowed in Standards Version 4 and earlier. Furthermore, due to the lack of an escape or quoting mechanism (see <b>Tokens</b> above), Standards Version 5 and earlier also prohibit whitespace and the comment delimiter (<b>#</b>) in field names.</p>
<p>The field name may not be <i>INDEX</i>, which is a special, implicit field which contains the integer frame index. Standards Version 5 and earlier also prohibit <i>FILEFRAM</i>, which was an alias for <i>INDEX</i>. Field names are case sensitive. Standards Version 3 and 4 restrict field names to 50 characters. Standards Version 2 and earlier restrict field names to 16 characters. Additionally, the filesystem may put restrictions on the length and acceptable characters of a <b>RAW</b> field name, regardless of Standards Version.</p>
<p>Starting in Standards Version 7, if the field name beginning a field specification line contains exactly one forward slash character (<b>/</b>), the line is assumed to specify a metafield. See the <b>/META</b> directive above for further details. A field name may not contain more than one forward slash.</p>
<p>Starting in Standards Version 10, any field name may be preceded by a <i>namespace tag</i>. The namespace tag and the field name are separated by a dot (<b>.</b>). See the <b>Namespaces</b> section, following, for details.</p>
 <h3>Namespaces</h3>
<p>Beginning with Standards Version 10, every field in a Dirfile is contained in a namespace. Every namespace is identified by a <i>namespace tag</i> which consist of the same restricted set of characters used for field names. Namespaces nest arbitrarily deep. Subnamespaces are identified by concatenating all namespace tags, separating tags by dots (<b>.</b>), with the outermost namespace leftmost:</p> <dl> 
 
<dd><i>topspace</i><b>.</b><i>subspace</i><b>.</b><i>subsubspace</i></dd>
</dl> <p>Each fragment has an immutable <i>root namespace</i>. The root namespace of the primary format file is the null namespace, identified by the null-token (<b>&quot;&quot;</b>). The root namespace of other fragments is specified when they are introduced (see the /INCLUDE directive). Each fragment also has a <i>current namespace</i> which may be changed as often as needed using the /NAMESPACE directive, and defaults to the root namespace. The current namespace is always either the root namespace or else a subspace under the root namespace.</p>
<p>If a field name or field code starts with a leading dot, then that name or code is taken to be relative to the fragment's root space. If it does not start with a dot, it is taken to be relative to the current namespace.</p>
<p>For example, if the both the root namespace and current namespace of a fragment start off as <i>rootspace</i>, then:</p>
<dl> 
 
<dd><i>aaaa </i><b>RAW UINT8 1</b> <br/> <b>.</b><i>bbbb </i><b>RAW UINT8 1</b> <br/> <i>cccc</i><b>.</b><i>dddd </i><b>RAW UINT8 1</b> <br/> <b>.</b><i>eeee</i><b>.</b><i>ffff </i><b>RAW UINT8 1</b> <br/> <b>/NAMESPACE </b><i>newspace</i> <br/> <i>gggg </i><b>RAW UINT8 1</b> <br/> <b>.</b><i>hhhh </i><b>RAW UINT8 1</b> <br/> <i>iiii</i><b>.</b><i>jjjj </i><b>RAW UINT8 1</b> <br/> <b>.</b><i>kkkk</i><b>.</b><i>llll </i><b>RAW UINT8 1</b></dd>
</dl>
<p>specifies, respectively, the fields:</p>
<dl> 
 
<dd><i>rootspace</i><b>.</b><i>aaaa,</i> <br/> <i>rootspace</i><b>.</b><i>bbbb,</i> <br/> <i>rootspace</i><b>.</b><i>cccc</i><b>.</b><i>dddd,</i> <br/> <i>rootspace</i><b>.</b><i>eeee</i><b>.</b><i>ffff,</i> <br/> <i>rootspace</i><b>.</b><i>newspace</i><b>.</b><i>gggg,</i> <br/> <i>rootspace</i><b>.</b><i>hhhh,</i> <br/> <i>rootspace</i><b>.</b><i>newspace</i><b>.</b><i>iiii</i><b>.</b><i>jjjj,</i> and <br/> <i>rootspace</i><b>.</b><i>kkkk</i><b>.</b><i>llll.</i></dd>
</dl>
<p>Note that a field may specify deeper subspaces under either the root namespace or the current namespace (meaning it is never necessary to use the /NAMESPACE directive). Note also that there is no way for metadata in a given fragment to refer to fields outside the fragment's root space.</p>
<p>There is one exception to this namespace scoping rule: the implicit <i>INDEX</i> vector is always in the null (top-level) namespace, and namespace tags specified with it, either explicitly or implicitly, even a fragment root namespace, are ignored. So, in a fragment with root namespace <i>rootspace</i>, and current namespace <i>rootspace<b>.</b><i>subspace</i></i><i>,</i></p>
<dl> 
 
<dd><i>INDEX</i>, <br/> <b>.</b><i>INDEX,</i> <br/> <i>namespace</i><b>.</b><i>INDEX,</i> and <br/> <b>.</b><i>namespace</i><b>.</b><i>INDEX,</i></dd>
</dl>
<p>all refer to the same <i>INDEX</i> field.</p>
 <h3>Field Types</h3>
<p>There are eighteen field types. Of these, fourteen are of vector type (<b>BIT</b>, <b>DIVIDE</b>, <b>INDIR</b>, <b>LINCOM</b>, <b>LINTERP</b>, <b>MPLEX</b>, <b>MULTIPLY</b>, <b>PHASE</b>, <b>POLYNOM</b>, <b>RAW</b>, <b>RECIP</b>, <b>SBIT</b>, <b>SINDIR</b>, and <b>WINDOW</b>) and four are of scalar type (<b>CARRAY</b>, <b>CONST</b>, <b>SARRAY</b>, and <b>STRING</b>). The thirteen vector field types other than <b>RAW</b> fields are also called <i>derived fields</i>, since they derive their value from one or more input vector fields. Any other vector field may be used as an input vector, including the implicit <i>INDEX</i> field, but excluding <b>SINDIR</b> string vectors.</p>
<p>Five of these derived fields (<b>DIVIDE</b>, <b>LINCOM</b>, <b>MPLEX</b>, <b>MULTIPLY</b>, and <b>WINDOW</b>) have more than one vector input field. In situations where these input fields have differing sample rates, the sample rate of the derived field is the same as the sample rate of the first (left-most) input field specified. Furthermore, the input fields are synchronised by aligning them on frame boundaries, assuming equally-spaced sampling throughout a frame, and using the last sample of each input field which did not occur after the sample of the derived field being computed. That is, if the first and second input fields have sample rates <i>s1</i> and <i>s2</i>, the derived field also has sample rate <i>s1</i> and, for every sample of the derived field, <i>n</i>, the <i>n</i>'th sample of the first field is used (since they have the same sample rate by definition), and the sample number used of the second field, <i>m</i>, is computed as:</p>
<dl> 
 
<dd><i>m</i> = <b>floor</b>((<i>n</i> * <i>s2</i>) / <i>s1</i>).</dd>
</dl>
<p>Starting in Standards Version 6, certain scalar field parameters in the field specifications may be specified using <b>CONST</b> or <b>CARRAY</b> fields, instead of literal values. A list of parameters for which this is allowed is given below in the <b>Field Parameters</b> section.</p>
<p>The possible fields types are:</p>
<dl> 
<dt><b>BIT</b></dt> 
<dd>The BIT vector field type extracts one or more bits out of an input vector field as an unsigned number. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>BIT</b> <i>&lt;input&gt; &lt;first-bit&gt; [<i>&lt;num-bits&gt;</i>]</i></dd></dl>
<p>which specifies <i>fieldname</i> to be <i>num-bits</i> bits extracted from the input vector field <i>input</i> starting with bit number <i>first-bit</i> (counting from the least-significant bit, which is numbered zero), after <i>input</i> has been converted from its native type to an (endianness corrected) unsigned 64-bit integer. If <i>num-bits</i> is omitted, it is assumed to be one.</p>
<p>The extracted bits are interpreted as an unsigned integer; the <b>SBIT</b> field type is a signed version of this field type. The optional <i>num-bits</i> parameter appeared in Standards Version 1.</p> <dl> 
<dt><b>CARRAY</b></dt> 
<dd>The CARRAY scalar field type is a list of constants fully specified in the format specification metadata. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>CARRAY</b> <i>&lt;type&gt; &lt;value0&gt; &lt;value1&gt; &lt;value2&gt; ...</i></dd></dl>
<p>where <i>type</i> may be any supported native data type (see the description of the <b>RAW</b> field type below), and <i>value0</i>, <i>value1</i>, &amp;c. are the values of successive elements in the scalar list interpreted as indicated by <i>type</i>. No limit is placed on the number of elements in a <b>CARRAY</b>. (Note: despite being multivalued, this is not considered a vector field since the elements of the <b>CARRAY</b> are not indexed by frames.) CARRAY appeared in Standards Version 8.</p> <dl> 
<dt><b>CONST</b></dt> 
<dd>The CONST scalar field type is a constant fully specified in the format specification metadata. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>CONST</b> <i>&lt;type&gt; &lt;value&gt;</i></dd></dl>
<p>where <i>type</i> may be any supported native data type (see the description of the <b>RAW</b> field type below), and <i>value</i> is the numerical value of the constant interpreted as indicated by <i>type</i>. CONST appeared in Standards Version 6.</p> <dl> 
<dt><b>DIVIDE</b></dt> 
<dd>The DIVIDE vector field type is the quotient of two vector fields. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>DIVIDE</b> <i>&lt;field1&gt; &lt;field1&gt;</i></dd></dl>
<p>The derived field is computed as:</p>
<dl> 
 
<dd>fieldname = field1 / field2.</dd>
</dl>
<p>It was introduced in Standards Version 8.</p> <dl> 
<dt><b>INDIR</b></dt> 
<dd>The INDIR vector field type performs an indirect translation of a CARRAY scalar field to a derived vector field based on a vector index field. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>INDIR</b> <i>&lt;index&gt; &lt;array&gt;</i></dd></dl>
<p>where <i>index</i> is the vector field, which is converted to an integer type, if necessary, and <i>array</i> is the CARRAY field. The <i>n</i>th sample of the INDIR field is the value of the <i>m</i>th element of <i>array</i> (counting from zero), where <i>m</i> is the value of the <i>n</i>th sample of <i>index</i>. When <i>index</i> is not a valid element number of <i>array</i>, the corresponding value of the INDIR is implementation dependent. INDIR appeared in Standards Version 10.</p> <dl> 
<dt><b>LINCOM</b></dt> 
<dd>The LINCOM vector field type is the linear combination of one, two or three input vector fields. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>LINCOM</b> [<i>&lt;n&gt;</i>] <i>&lt;field1&gt; &lt;a1&gt; &lt;b1&gt; </i>[<i>&lt;field2&gt; &lt;a2&gt; &lt;b2&gt; </i>[<i>&lt;field3&gt; &lt;a3&gt;</i> <i>&lt;b3&gt;</i>]]</dd></dl>
<p>where <i>n</i>, if present, indicates the number of input vector fields (1, 2, or 3). The derived field is computed as:</p>
<dl> 
 
<dd>fieldname = (a1 * field1 + b1) + (a2 * field2 + b2) + (a3 * field3 + b3)</dd>
</dl>
<p>with the <i>field2</i> and <i>field3</i> terms included only if specified.</p>
<p>If <i>n</i> is not specified, the number of fields is determined by looking at the supplied parameters. Since it is possible to create a field code which is identical to a literal number, the third token on the line is assumed to be <i>n</i> if it the entire token can be parsed as a literal number using the rules outlined in <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3). That is, if the field code specifying <i>field1</i> could be mistaken for a literal number, <i>n</i> must be specified to prevent ambiguity. In standards Version 6 and earlier, <i>n</i> is mandatory.</p> <dl> 
<dt><b>LINTERP</b></dt> 
<dd>The LINTERP vector field type specifies a table look up based on another vector field. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>LINTERP</b> <i>&lt;input&gt; &lt;table&gt;</i></dd></dl>
<p>where <i>input</i> is the input vector field for the table lookup, and <i>table</i> is the path to the lookup table file for the field. If this path is relative, it is assumed to be relative to the directory containing the fragment defining this field. The lookup table file is an ASCII text file with two whitespace separated columns of <i>x</i> and <i>y</i> values. Values are linearly interpolated between the points specified in the lookup table.</p> <dl> 
<dt><b>MPLEX</b></dt> 
<dd>The MPLEX vector field type permits the multiplexing of several low sample rate fields into a single data field of higher sample rate. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>MPLEX</b> <i>&lt;input&gt; &lt;index&gt; &lt;count&gt; [<i>&lt;period&gt;</i>]</i></dd></dl>
<p>where <i>input</i> is the input vector containing the multiplexed fields, <i>index</i> is the vector containing the mutliplex index, <i>count</i> is the value of the multiplex index when the computed field is stored in <i>input</i>, and <i>period</i>, if present and non-zero, is the number of samples between successive occurrances of the value <i>count</i> in the index vector. A <i>period</i> of zero (or, equivalently, it's omission) indicates that either the value <i>count</i> is not equally spaced in the index vector, or else that the spacing is unknown. Both <i>count</i> and <i>period</i> are integers, and <i>period</i> may not be negative.</p>
<p>At every sample <i>n</i>, the derived field is computed as:</p>
<dl> 
 
<dd>fieldname[n] = (index == count) ? input[n] : fieldname[n - 1]</dd>
</dl>
<p>The <i>index</i> vector is converted to an integer type for comparison. The value of the derived field before the first sample where <i>index</i> equals <i>count</i> is implementation dependent.</p>
<p>The values of <i>count</i> and <i>period</i> place no restrictions on values contained in <i>index</i>. Specifically, particular values of <i>index</i> (including <i>count</i>) need not be equally spaced (neither by <i>period</i> nor any other spacing); <i>index</i> need not ever take on the value <i>count</i> (in which case the value of the entirety of the derived field is implementation dependent). Different MPLEX field definitions which use the same index vector may specify different <i>period</i>s. MPLEX appeared in Standards Version 9.</p>
 <dl> 
<dt><b>MULTIPLY</b></dt> 
<dd>The MULTIPLY vector field type is the product of two vector fields. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>MULTIPLY</b> <i>&lt;field1&gt; &lt;field2&gt;</i></dd></dl>
<p>The derived field is computed as:</p>
<dl> 
 
<dd>fieldname = field1 * field2.</dd>
</dl>
<p>MULTIPLY appeared in Standards Version 2.</p> <dl> 
<dt><b>PHASE</b></dt> 
<dd>The PHASE vector field type shifts an input vector field by the specified number of samples. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>PHASE</b> <i>&lt;input&gt; &lt;shift&gt;</i></dd></dl>
<p>which specifies <i>fieldname</i> to be the input vector field, <i>input</i>, shifted by <i>shift</i> samples. A positive <i>shift</i> indicates a forward shift, towards the end-of-field. Results of shifting past the beginning- or end-of-field is implementation dependent. PHASE appeared in Standards Version 4.</p> <dl> 
<dt><b>POLYNOM</b></dt> 
<dd>The POLYNOM vector field type specifies a polynomial function of a single input vector field. Syntax is:</dd>
<dd><i>&lt;field_name&gt;</i> <b>POLYNOM</b> <i>&lt;input&gt; &lt;a0&gt; &lt;a1&gt;</i> [<i>&lt;a2&gt;</i> [<i>&lt;a3&gt;</i> [<i>&lt;a4&gt;</i> [<i>&lt;a5&gt;</i>]]]]</dd></dl>
<p>where <i>&lt;input&gt;</i> is the input field code, and the order of the computed polynomial is determined by how many co-efficients are present in the specification. The derived field is computed as:</p>
<dl> 
 
<dd>fieldname = a0 + a1 * input + a2 * input**2 + a3 * input**3 + a4 * input**4 + a5 * input**5</dd>
</dl>
<p>where <i>**</i> is the element-wise exponentiation operator, and the higher order terms are computed only if the corresponding co-efficients a<i>i</i> are specified. POLYNOM appeared in Standards Version 7.</p> <dl> 
<dt><b>RAW</b></dt> 
<dd>The RAW vector field type specifies raw time streams on disk. In this case, the field name should correspond to the name of the file containing the time stream. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>RAW</b> <i>&lt;type&gt; &lt;sample-rate&gt;</i></dd></dl>
<p>where <i>sample-rate</i> is the number of samples per dirfile frame for the time stream and <i>type</i> is a token specifying the native data type:</p> <dl> 
<dt><i>UINT8</i></dt> 
<dd>unsigned 8-bit integer</dd> 
<dt><i>INT8</i></dt> 
<dd>two's complement signed 8-bit integer</dd> 
<dt><i>UINT16</i></dt> 
<dd>unsigned 16-bit integer</dd> 
<dt><i>INT16</i></dt> 
<dd>two's complement signed 16-bit integer</dd> 
<dt><i>UINT32</i></dt> 
<dd>unsigned 32-bit integer</dd> 
<dt><i>INT32</i></dt> 
<dd>two's complement signed 32-bit integer</dd> 
<dt><i>UINT64</i></dt> 
<dd>unsigned 64-bit integer</dd> 
<dt><i>INT64</i></dt> 
<dd>two's complement signed 64-bit integer</dd> 
<dt><i>FLOAT32</i></dt> 
<dd>IEEE-754 standard 32-bit single precision floating point number</dd> 
<dt><i>FLOAT64</i></dt> 
<dd>IEEE-754 standard 64-bit double precision floating point number</dd> 
<dt><i>COMPLEX64</i></dt> 
<dd>a 64-bit complex number consisting of two IEEE-754 standard 32-bit single precision floating point numbers representing the real and imaginary parts of the complex number (Standards Version 7 and later)</dd> 
<dt><i>COMPLEX128</i></dt> 
<dd>a 128-bit complex number consisting of two IEEE-754 standard 64-bit double precision floating point numbers representing the real and imaginary parts of the complex number (Standards Version 7 and later).</dd>
</dl> <p>For more information on the storage of complex valued data, see <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5). Two additional type names exist: <i>FLOAT</i> is equivalent to <i>FLOAT32</i>, and <i>DOUBLE</i> is equivalent to <i>FLOAT64</i>. Standards Version 9 deprecates these two aliases, but still allows them.</p>
<p>All these type names (except those for complex data, which came later) were introduced in Standards Version 5. Earlier Standards Versions specified data types with single-character type aliases:</p>
 <dl> 
<dt><i>c</i></dt> 
<dd>UINT8</dd> 
<dt><i>u</i></dt> 
<dd>UINT16</dd> 
<dt><i>s</i></dt> 
<dd>INT16</dd> 
<dt><i>U</i></dt> 
<dd>UINT32</dd> 
<dt><i>i</i>, <i>S</i></dt> 
<dd>INT32</dd> 
<dt><i>f</i></dt> 
<dd>FLOAT32</dd> 
<dt><i>d</i></dt> 
<dd>FLOAT64</dd>
</dl> <p>Types <i>INT8</i>, <i>UINT64</i>, <i>INT64</i>, <i>COMPLEX64</i>, and <i>COMPLEX128</i> are not supported before Standards Version 5, so no single-character type aliases exist for these types. These single-character type aliases were deprecated in Standards Version 5 and removed in Standards Version 8.</p> <dl> 
<dt><b>RECIP</b></dt> 
<dd>The RECIP vector field type computes the reciprocal of a single input vector field. Syntax is:</dd>
<dd><i>&lt;field_name&gt;</i> <b>RECIP</b> <i>&lt;input&gt; &lt;dividend&gt;</i></dd></dl>
<p>where <i>&lt;input&gt;</i> is the input field code and <i>&lt;dividend&gt;</i> is a scalar quantity. The derived field is computed as:</p>
<dl> 
 
<dd>fieldname = dividend / input.</dd>
</dl>
<p>RECIP appeared in Standards Version 8.</p> <dl> 
<dt><b>SARRAY</b></dt> 
<dd>The SARRAY scalar field type is a list of strings fully specified in the format file metadata. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>SARRAY</b> <i>&lt;string0&gt; &lt;string1&gt; &lt;string2&gt; ...</i></dd></dl>
<p>Each <i>string</i> is a single token. To include whitespace in a string, enclose it in quotation marks (<b>&quot;</b>), or else escape the whitespace with the backslash character (<b>\</b>). No limit is placed on the number of elements in a <b>SARRAY</b>. SARRAY appeared in Standards Version 10.</p> <dl> 
<dt><b>SBIT</b></dt> 
<dd>The SBIT vector field type extracts one or more bits out of an input vector field as a (two's-complement) signed number. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>SBIT</b> <i>&lt;input&gt; &lt;first-bit&gt; [<i>&lt;num-bits&gt;</i>]</i></dd></dl>
<p>which specifies <i>fieldname</i> to be <i>num-bits</i> bits extracted from the input vector field <i>input</i> starting with bit number <i>first-bit</i> (counting from the least-significant bit, which is numbered zero), after <i>input</i> has been converted from its native type to an (endianness corrected) two's complement signed 64-bit integer. If <i>num-bits</i> is omitted, it is assumed to be one.</p>
<p>The extracted bits are interpreted as a two's complement signed integer of the specified width. (So, if <i>num-bits</i> is, for example, one, then the field can take on the value zero or negative one.) The <b>BIT</b> field type is an unsigned version of this field type. SBIT appeared in Standards Version 7.</p> <dl> 
<dt><b>SINDIR</b></dt> 
<dd>The SINDIR vector field type performs an indirect translation of a SARRAY scalar field to a derived vector field of strings based on a vector index field. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>SINDIR</b> <i>&lt;index&gt; &lt;array&gt;</i></dd></dl>
<p>where <i>index</i> is the vector field, which is converted to an integer type, if necessary, and <i>array</i> is the SARRAY field. The <i>n</i>th sample of the SINDIR field is the string value of the <i>m</i>th element of <i>array</i> (counting from zero), where <i>m</i> is the value of the <i>n</i>th sample of <i>index</i>. When <i>index</i> is not a valid element number of <i>array</i>, the corresponding value of the SINDIR is implementation dependent. SINDIR appeared in Standards Version 10.</p> <dl> 
<dt><b>STRING</b></dt> 
<dd>The STRING scalar field type is a character string fully specified in the format file metadata. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>STRING</b> <i>&lt;string&gt;</i></dd></dl>
<p>where <i>string</i> is the string value of the field. Note that <i>string</i> is a single token. To include whitespace in the string, enclose <i>string</i> in quotation marks (<b>&quot;</b>), or else escape the whitespace with the backslash character (<b>\</b>). STRING appeared in Standards Version 6.</p> <dl> 
<dt><b>WINDOW</b></dt> 
<dd>The WINDOW vector field type isolates a portion of an input vector based on a comparison. Syntax is:</dd>
<dd><i>&lt;fieldname&gt;</i> <b>WINDOW</b> <i>&lt;input&gt; &lt;check&gt; &lt;op&gt; &lt;threshold&gt;</i></dd></dl>
<p>where <i>input</i> is the vector containing the data to extract, <i>check</i> is the vector on which to test the comparison, <i>threshold</i> is the value against which <i>check</i> is compared, and <i>op</i> is one of the following tokens indicating the particular comparison performed:</p> <dl> 
<dt><i>EQ</i></dt> 
<dd>data are extracted where <i>check</i>, converted to a 64-bit signed integer, equals <i>threshold</i>,</dd> 
<dt><i>GE</i></dt> 
<dd>data are extracted where <i>check</i>, converted to a 64-bit floating-point number, is greater than or equal to <i>threshold</i>,</dd> 
<dt><i>GT</i></dt> 
<dd>data are extracted where <i>check</i>, converted to a 64-bit floating-point number, is strictly greater than <i>threshold</i>,</dd> 
<dt><i>LE</i></dt> 
<dd>data are extracted where <i>check</i>, converted to a 64-bit floating-point number, is less than or equal to <i>threshold</i>,</dd> 
<dt><i>LT</i></dt> 
<dd>data are extracted where <i>check</i>, converted to a 64-bit floating-point number, is strictly less than <i>threshold</i>,</dd> 
<dt><i>NE</i></dt> 
<dd>data are extracted where <i>check</i>, converted to a 64-bit signed integer, is not equal to <i>threshold</i>,</dd> 
<dt><i>SET</i></dt> 
<dd>data are extracted where at least one bit set in <i>threshold</i> is also set in <i>check</i>, when converted to a 64-bit unsigned integer,</dd> 
<dt><i>CLR</i></dt> 
<dd>data are extracted where at least one bit set in <i>threshold</i> is not set in <i>check</i>, when converted to a 64-bit unsigned integer,</dd>
</dl> <p>The storage type of <i>threshold</i> depends on the operator, and follows the interpretation of <i>check</i>. It may never be complex valued.</p>
<p>Outside the region extracted, the value of the derived field is implementation dependent.</p>
<p>Note: with the <b>EQ</b> operator, this derived field type is very similar to the MPLEX field type above. The primary difference is that MPLEX mandates the value of the derived field outside the extracted region, while WINDOW does not. WINDOW appeared in Standards Version 9.</p>  <h3>Field Parameters</h3>
<p>All input vector field parameters should be <i>field codes</i> (see below). Additionally, the scalar field parameters listed may be either literal numbers or else the <i>field code</i> of a <b>CONST</b> field containing the value, or the <i>field code</i> of a <b>CARRAY</b> followed by a left angle bracket (<i>&lt;</i>), then an non-negative integer used as the <b>CARRAY</b> element index, then a right angle bracket (<i>&gt;</i>), that is:</p>
<dl> 
 
<dd><i>fieldcode</i><b>&lt;</b><i>n</i><b>&gt;</b></dd>
</dl>
<p>If the angle brackets and element index are omitted from a <b>CARRAY</b> field code used as a parameter, the first element in the field (index zero) is assumed.</p>
<p>Field parameters which may be specified using a scalar field code are:</p> <dl> 
<dt><b>BIT</b>, <b>SBIT</b></dt> 
<dd><i>bitnum</i>, <i>numbits</i></dd> 
<dt><b>LINCOM</b></dt> 
<dd>any of the <i>m</i>i, or <i>b</i>i</dd> 
<dt><b>MPLEX</b></dt> 
<dd><i>count</i>, <i>max</i></dd> 
<dt><b>PHASE</b></dt> 
<dd><i>shift</i></dd> 
<dt><b>POLYNOM</b></dt> 
<dd>any of the <i>a</i>i</dd> 
<dt><b>RAW</b></dt> 
<dd><i>spf</i></dd> 
<dt><b>RECIP</b></dt> 
<dd><i>dividend</i></dd> 
<dt><b>WINDOW</b></dt> 
<dd><i>threshold</i></dd>
</dl> <p>Since it is possible to create a field code which is identical to a literal number, a parameter is assumed to be the field code of a scalar field only if the entire token cannot be parsed as a literal number using the rules outlined in <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3). For example, a <b>CONST</b> field whose field code consists solely of digits can never be used as a parameter in a field specification line.</p>
<p>Starting in Standards Version 7, literal complex number is specified as two real (floating point) numbers separated by a semicolon (<b>;</b>) with no intervening whitespace. So, for example, the tokens</p>
<dl> 
 
<dd>1;0 0;1 4;0 0;5 9.313e2;74.1</dd>
</dl>
<p>represent, respectively, the real unit, the imaginary unit, the real number four, the imaginary number 5<i>i</i>, and the complex number 931.3 + 74.1<i>i</i>. Because the semicolon character cannot be used in field names, a complex valued literal can never be mistaken for a field code. This allows, among other things, the composition of complex valued fields from purely real input fields. For example, a complex valued field, <i>z</i>, may be created from a real valued field <i>re</i>, representing the real part of the complex number, and the real valued field <i>im</i>, representing the imaginary part of the complex number, with the following <b>LINCOM</b> specification:</p>
<dl> 
 
<dd><i>z</i> <b>LINCOM</b> <i>re</i> 1 0 <i>im</i> 0;1 0</dd>
</dl>
<p>Starting in Standards Version 9, in additional to decimal notation, literal integer parameters may be specified as hexadecimal numbers, by prefixing the number (after an optional '<b>+</b>' or '<b>-</b>' sign) with <b>0x</b> or <b>0X</b>, or as octal numbers, by prefixing the number with <b>0</b>, as described in <b><a href="/docs/linux/man/3-strtol/">strtol</a></b>(3). Similarly, floating point literal numbers (both purely real ones and components of complex literals) may be specified in hexadecimal by prefixing them with <b>0x</b> or <b>0X</b>, and using <b>p</b> or <b>P</b> as the binary exponent prefix, as described in the C99 standard. Both uppercase and lowercase hexadecimal digits may be used. In cases where a literal floating point number may apear, the tokens <b>INF</b> or <b>INFINITY</b>, optionally preceded by a '<b>+</b>' or '<b>-</b>' sign, and <b>NAN</b>, optionally immediately followed by '<b>(</b>', then a sequence of characters, then '<b>)</b>', and all disregarding case, will be interpreted as the special floating point values explained in <b><a href="/docs/linux/man/3-strtod/">strtod</a></b>(3).</p>
 <h3>Field Codes</h3>
<p>When specifying the input to a field, either as a scalar parameter, or as an input vector field to a non-<b>RAW</b> vector field, <i>field codes</i> are used. A <i>field code</i> consists of, in order:</p>
<ul> <li>(since Standards Version 10:) optonally, a leading dot (<b>.</b>), indicating this field code is relative to the fragment's root namespace. Without the leading dot, the field code is taken to be relative to the current namespace. (See the discussion in the <b>Namespaces</b> section above for details.)</li> <li>(since Standards Version 10:) optionally, a non-null <i>subnamespace</i> followed by a dot (<b>.</b>) indicating a subspace under the current or root namespace. The subnamespace may be made up of any number of namespace tags separated by dots, to nest deeper in the namespace tree.</li> <li>(since Standards Version 6:) if the field in question is a metafield (see the <b>/META</b> directive above), the field name of the metafield's parent (which may be an alias) followed by a forward slash (<b>/</b>).  </li> <li>a simple field name, possibly an alias, indicating a vector or scalar field</li> <li>(since Standards Version 7:) optionally, a dot (<b>.</b>) followed by a <i>representation suffix</i>.</li>
</ul>
<p>A <i>representation suffix</i> may be used used to extract a real number from a complex value. The available suffixes (listed here with their preceding dot) and their meanings are:</p>
<dl> 
<dt><b>.a</b></dt> 
<dd>the argument of the input, that is, the angle (in radians) between the positive real axis and the input. The argument is in the range [-pi, pi], and a branch cut exists along the negative real axis. At the branch cut, -pi is returned if the imaginary part is -0, and pi is returned if the imaginary part is +0. If the input is zero, zero is returned.</dd> 
<dt><b>.i</b></dt> 
<dd>the imaginary part of the input (<i>i.e.</i> the projection of the input onto the imaginary axis)</dd> 
<dt><b>.m</b></dt> 
<dd>the modulus of the input (<i>i.e.</i> its absolue value).</dd> 
<dt><b>.r</b></dt> 
<dd>the real part of the input (<i>i.e.</i> the projection of the input onto the real axis)</dd> 
<dt><b>.z</b></dt> 
<dd>(since Standards Version 10:) the identity representation: it returns the full complex value, equivalent to simply omitting the suffix completely. It is only needed in certain cases to force the correct interpretation of a field code in the presence of a namespace tag. To wit, the field code</dd>
<dd>name.r</dd></dl>
<p>may be interpreted as the real-part (via the <b>.r</b> representation suffix) of the field called <i>name</i>. (if such a field exists). To refer to a field called <i>r</i> in the <i>name</i> namespace, the field code must be written:</p>
<dl> 
 
<dd>name.r.z</dd>
</dl>
<p>NB: The first interpretation only occurs with valid representation suffixes; the field code:</p>
<dl> 
 
<dd>name.q</dd>
</dl>
<p>is interpreted as the field <i>q</i> in the <i>name</i> namespace because <b>.q</b> is not a valid representation suffix. Furthermore, ambiguity arises only if both fields &quot;name&quot; and &quot;name.r&quot; are defined. if the field &quot;name&quot; does not exist, but the field &quot;name.r&quot; does, then the original field code is not ambiguous. This is the only representation suffix allowed on <b>SARRAY</b>, <b>SINDIR</b>, and <b>STRING</b> field codes.</p> <p>If the specified field is purely real, representations are calculated as if the imaginary part were equal to +0.</p>
 <h2>HISTORY</h2>
<p>This document describes Versions 10 and earlier of the Dirfile Standards.</p>
<p>Version 10 of the Standards (January 2017) added the <b>INDIR</b>, <b>SARRAY</b>, and <b>SINDIR</b> field types, namespaces, the <b>/NAMESPACE</b> directive, the <b>flac</b> encoding scheme, and the <i>.z</i> representation suffix.</p>
<p>Version 9 of the Standards (April 2012) added the <b>MPLEX</b> and <b>WINDOW</b> field types, the <b>/ALIAS</b> and <b>/HIDDEN</b> directives, the affixes to <b>/INCLUDE</b>, the <b>sie</b>, <b>zzip</b>, and <b>zzslim</b> encoding schemes, along with the optional <i>enc_datum</i> token to <b>/ENCODING</b>. It permitted specification of integer literals in octal and hexadecimal. Finally, it deprecated the type aliases <i>FLOAT</i> and <i>DOUBLE</i>.</p>
<p>Version 8 of the Standards (November 2010) added the <b>DIVIDE</b>, <b>RECIP</b>, and <b>CARRAY</b> field types, made the forward slash on reserved words mandatory, and prohibited using the single-character type aliases in the specification of <b>RAW</b> fields. It also introduced the optional second (<i>arm</i>) token to the <b>/ENDIAN</b> directive.</p>
<p>Version 7 of the Standards (October 2009) added the <b>SBIT</b> and <b>POLYNOM</b> field types, and the directive-less method of specifying metafields. It also introduced the data types <i>COMPLEX128</i> and <i>COMPLEX64</i>, along with the notion of <i>representations</i>, and the <b>lzma</b> encoding scheme. Finally, it made the number of fields parameter for <i>LINCOM</i> optional.</p>
<p>Version 6 of the Standards (October 2008) added the <b>/ENCODING</b>, <b>/META</b>, <b>/PROTECT</b>, and <b>/REFERENCE</b> directives, and the <b>CONST</b> and <b>STRING</b> field types. It permitted whitespace in tokens and introduced the character escape sequences. It allowed <b>CONST</b> fields to be used as parameters in field specification lines. It also removed <i>FILEFRAM</i> as an alias for <i>INDEX</i>, and prohibited <b>.</b> but allowed <b>#</b> and <b>\</b> in field names.</p>
<p>Version 5 of the Standards (August 2008) added <b>VERSION</b> and <b>ENDIAN</b>, slash demarcation of reserved words, and removed the restriction on field name length. It introduced the data types <i>INT8</i>, <i>INT64</i>, and <i>UINT64</i>, the new-style type specifiers, and increased the range of the <b>BIT</b> field type from 32 to 64 bits. It also prohibited the characters <b>&amp;;&lt;&gt;\|</b> in field names.</p>
<p>Version 4 of the Standards (October 2006) added the <b>PHASE</b> field type.</p>
<p>Version 3 of the Standards (January 2006) added <b>INCLUDE</b> and increased the allowed length of a field name from 16 to 50 characters.</p>
<p>Version 2 of the Standards (September 2005) added the <b>MULTIPLY</b> field type.</p>
<p>Version 1 of the Standards (November 2004) added <b>FRAMEOFFSET</b> and the optional fourth argument to the <b>BIT</b> field type.</p>
<p>Version 0 of the Standards (before March 2003) refers to the dirfile standards supported by the <b><a href="/docs/linux/man/3-getdata/">getdata</a></b>(3) library originally introduced into the <b><a href="/docs/linux/man/1-kst/">kst</a></b>(1) sources, which contained support for all other features covered by this document.</p>
 <h2>AUTHORS</h2>
<p>The dirfile specification was developed by C. B. Netterfield &lt;netterfield@astro.utoronto.ca&gt;.</p>
<p>Since Standards Version 3, the dirfile specification has been maintained by D. V. Wiebe &lt;getdata@ketiltrout.net&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-dirfile/">dirfile</a></b>(5), <b><a href="/docs/linux/man/5-dirfile-encoding/">dirfile-encoding</a></b>(5)</p>
