---
title: "Text::MediawikiFormat::Blocks(3)"
name: "text-mediawikiformat-blocks"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-mediawikiformat-blocks/"
description: "Text::MediawikiFormat::Blocks – blocktypes for Text::MediawikiFormat"
---

<p>Text::MediawikiFormat::Blocks – blocktypes for Text::MediawikiFormat</p> <h2>SYNOPSIS</h2>
<p>None. Use Text::MediawikiFormat as the public interface, unless you want to create your own block type.</p><h2>DESCRIPTION</h2>
<p>This module merely creates subclasses of Text::MediawikiFormat::Block, which is the interesting code. A block is a collection of related lines, such as a code block (text to display verbatim in a monospaced font), a header, an unordered list, an ordered list, and a paragraph (text to display in a proportional font).</p>
<p>Every block extends &quot;Text::MediawikiFormat::Block&quot;.</p> <h2>METHODS</h2>
<p>The following methods exist:</p>
<dl> 
<dt>•</dt> 
<dd>&quot;new( %args )&quot; <p>Creates and returns a new block. The valid arguments are:</p> </dd>
</dl> <ul> <li>&quot;text&quot; <p>The text of the line found in the block.</p> </li> <li>&quot;args&quot; <p>The arguments captured by the block-identifying regular expression.</p> </li> <li>&quot;level&quot; <p>The level of indentation for the block (usually only useful for list blocks).</p> </li> <li>&quot;tags&quot; <p>The tags in effect for the current type of wiki formatting.</p> </li> <li>&quot;opts&quot; <p>The options in effect for the current type of wiki formatting.</p> </li>
</ul> <p>Use the accessors of the same names to retrieve the values of the attributes.</p> <ul> <li>&quot;add_text( @lines_of_text )&quot; <p>Adds a list of lines of text to the current text for the block. This is very useful when you encounter a block and want to merge it with the previous block of the same type</p> </li> <li>&quot;add_args( @arguments )&quot; <p>Adds further arguments to the block; useful when merging blocks.</p> </li> <li>&quot;formatted_text()&quot; <p>Returns text formatted appropriately for this block. Blocks don't have to have formatters, but they may.</p> </li> <li>&quot;formatter( $line_of_text )&quot; <p>Formats the $line using &quot;Text::MediawikiFormat::format_line()&quot;. You can add your own formatter here; this is worth overriding.</p> </li> <li>&quot;merge( $next_block )&quot; <p>Merges the current block with $next_block (the next block encountered) if they're of the same type and are at the same level. This adds the text and args of $next_block to the current block. It's your responsibility to remove $next_block from whatever your code iterates over.</p> </li> <li>&quot;nests()&quot; <p>Returns true if this block should nest (as in lists and unordered lists) for the active wiki formatting.</p> </li> <li>&quot;nest( $next_block )&quot; <p>Nests $next_block under this block if the both nest and if $next_block has a level greater than the current block. This actually adds $next_block as a text item within the current block. Beware.</p> </li>
</ul> <h2>AUTHOR</h2>
<p>chromatic, &quot;chromatic at wgz dot org&quot;</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2006, chromatic. Some rights reserved.</p>
<p>This module is free software; you can use, redistribute, and modify it under the same terms as Perl 5.8.x.</p>
