---
title: "detox.tbl(5)"
name: "detox-tbl"
section: "5"
letter: "d"
url: "/docs/linux/man/5-detox-tbl/"
description: "detox.tbl – translation table for detox(1)"
---

<p><code>detox.tbl</code> – translation table for detox(1)</p> <h2>OVERVIEW</h2>
<p><code>detox</code> allows for configuration of how the safe, ISO-8859-1, and UTF-8 (Unicode) filters operate. Through text-based translation tables, it is possible to tune how these character sets are interpreted.</p> <h2>SYNTAX</h2>
<p>The format of the translation tables is simple. There are two levels: one containing meta data and one containing the actual translations.</p>
<dl> 
<dt><code>default</code> <var>_</var></dt> 
<dd>Default specifies the default translation for a character. An empty or non-existent default indicates that any unknown character should fall through to the next filter. In this manner, it is possible to chain together multiple translation tables in a sequence.</dd> 
<dt><code>start</code></dt> 
<dd>Indicates the start of a value list within the translation table.</dd> 
<dt><code>start</code> <var>lang</var></dt> 
<dd>Indicates the start of a language specific value list within the translation table.</dd> 
<dt><code>end</code></dt> 
<dd>Indicates the end of a value list within the translation table.</dd> 
<dt><var>value translation</var></dt> 
<dd>Value can be specified in decimal (1), hex (0x01) or octal (01). The same rules that apply to sscanf apply here. <p>Translation can be a string or a quoted string, with either single or double quotes.</p> </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example shows a portion of a <var>safe</var> table, with only a few character replacements specified.</p> <pre>#
# This is a simple example of a &quot;safe&quot; table.  It only translates 4 characters.
#
# The default is commented out, so any character that is not in this table will
# be ignored.
#

# default   _

#
# This is the main replacement block.  Each line specifies a character and a
# string to replace it with.
#

start
0x09	_tab_		# comments work on lines, too
0x24	_dollar_	# $$$
0x26	_and_		# ampersand
end

#
# Starts an optional, language-specific translation block.  detox will read
# your locale and load the block if the word after start matches the language
# portion of your locale.
#
# In the example here, the character $ will be replaced with &quot;_money_&quot; if the
# user is working in English.  If the user is using a different language, $
# will be replaced with the value configured in the previous block, &quot;_dollar_&quot;.
#

start en
0x24	_money_		# money money
end

# EOF</pre> <p>You could then enable this table in your ~/.detoxrc, in conjunction with other filters.</p> <pre># Sample detoxrc

sequence default {
	safe {
		filename &quot;/home/MYUSERNAME/.local/share/detox/safe.tbl&quot;;
	};
	safe;
	wipeup;
};

# EOF</pre> <p>When <code>detox</code> is run, it will run the custom safe filter first, then run the default <var>safe</var> filter, and the finally the <var>wipeup</var> filter. See detoxrc(5) for more details on the various filter types.</p> <h2>SEE ALSO</h2>
<p>detox(1), detoxrc(5), <a href="/docs/linux/man/7-ascii/">ascii</a>(7), <a href="/docs/linux/man/7-iso_8859-1/">iso_8859-1</a>(7), <a href="/docs/linux/man/7-unicode/">unicode</a>(7), <a href="/docs/linux/man/7-utf-8/">utf-8</a>(7)</p> <h2>AUTHORS</h2>
<p>detox was written by Doug Harple.</p>
