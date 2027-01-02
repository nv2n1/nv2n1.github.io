---
title: "Devel::Declare::Parser(3)"
name: "devel-declare-parser"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-declare-parser/"
description: "Devel::Declare::Parser – Higher level interface to Devel-Declare"
---

<p>Devel::Declare::Parser – Higher level interface to Devel-Declare</p> <h2>DESCRIPTION</h2>
<p>Devel-Declare-Parser is a higher-level API sitting on top of Devel::Declare. It is used by Devel::Declare::Exporter to simplify exporting of Devel::Declare magic. Writing custom parsers usually only requires subclassing this module and overriding a couple methods.</p> <h2>DOCUMENTATION</h2>
<dl> 
<dt>Devel::Declare::Interface</dt> 
<dd>This is the primary interface for those who want to use Devel-Declare-Parser magic, and don't want to use Exporter-Declare.</dd> 
<dt>Devel::Declare::Parser</dt> 
<dd>This Document covers the API for Devel::Declare::Parser. This API is a useful reference when writing or modifying a custom parser.</dd>
</dl> <h2>SYNOPSIS</h2>
<pre><code>    package Devel::Declare::Parser::MyParser;
    use strict;
    use warnings;
    use base 'Devel::Declare::Parser';
    use Devel::Declare::Interface;
    # Create an accessor (See INTERNALS WARNING below)
    __PACKAGE__-&gt;add_accessor( 'my_accessor' );
    # Register the parser for use.
    Devel::Declare::Interface::register_parser( 'myparser' );
    # Override the rewrite() method to take the parsed bits (parts) and put the
    # ones you want into new_parts.
    sub rewrite {
        my $self = shift;
        my $parts = $self-&gt;parts;
        $new_parts = $self-&gt;process_parts( $parts );
        $self-&gt;new_parts( $new_parts );
        1;
    }
    1;</code></pre><h2>OVERVIEW</h2>
<p>This is a brief overview of how a parser is used.</p> <h3>WORKFLOW</h3>
<dl> 
<dt>Parser is constructed</dt> 
<dd>Name, Declarator, and Offset are provided by Devel::Declare.</dd> 
<dt>The <b>process()</b> method is called</dt> 
<dd>The process method calls all of the following in sequence, if any returns false, <b>process()</b> will return.</dd>
</dl> <dl> 
<dt><b>pre_parse()</b></dt> 
<dd>Check if we want to process the line at all.</dd> 
<dt><b>parse()</b></dt> 
<dd>Turn the line into 'parts' (see below).</dd> 
<dt><b>post_parse()</b></dt> 
<dd>Hook, currently does nothing.</dd> 
<dt><b>rewrite()</b></dt> 
<dd>Hook, currently takes all the arguments between the declarator and the codeblock/semicolon (which have been turned into 'parts' structures in the <b>parts()</b> attribute) and puts them into the <b>new_parts()</b> attribute. <p>This is usually the method you want to override.</p> </dd> 
<dt><b>write_line()</b></dt> 
<dd>Opens, fills in, and closes the line as a string, then rewrites the actual line using Devel::Declare.</dd> 
<dt><b>edit_line()</b></dt> 
<dd>Hook, currently does nothing.</dd>
</dl>  <h3>&quot;PARTS&quot;</h3>
<p>'Parts' are datastructures created by the <b>parse()</b> method. Every argument on the line (space separated) up until an opening curly brace ({) or a semicolon (;) will be turned into a part. Here are the parts to expect:</p>
<p>Parts will either be a plain string, or an arrayref containing a string and the quote character used to define the string. &quot;String&quot; or [ &quot;String&quot;, '&quot;' ]. Variables and operators (excluding those containing only string characters) are typically the only parts left in a plain string form.</p>
<p>See the <b>format_parts()</b> method for an easy way to get what you need from a 'part' datastructure.</p>
<dl> 
<dt>Bareword or Package Name</dt> 
<dd>A bareword name is anything that starts with [a-zA-z] and contains only alpha-numerics plus underscore. It is also not quoted. Examples include my_name, something5, etc. <p>The structure will be an arrayref, the first element will be the string form of the bareword name, the second element will be undef.</p> <p>Example:</p>  <pre>    # my_keyword My::Package;
    $part = [
        'My::Package',
        undef,
    ];
    # my_keyword some_name;
    $part = [
        &quot;some_name&quot;,
        undef,
    ];
    </pre> </dd> 
<dt>Quoted or Enclosed Element</dt> 
<dd>A quoted or enclosed element includes strings quoted with single or double quotes, and text contained within opening and closing brackets, braces or parens (excluding the curly brace '{'). <p>Example Structures:</p>  <pre>    # my_keyword &quot;double quoted string&quot;;
    $part = [
        'double quoted string',
        '&quot;',
    ];
    # my_keyword 'single quoted string';
    $part = [
        'double quoted string',
        '&quot;',
    ];
    # my_keyword ... ( a =&gt; 'b', c =&gt; 'd' );
    $part = [
        &quot; a =&gt; 'b', c =&gt; 'd' &quot;,
        &quot;(&quot;,
    ];
    </pre> </dd> 
<dt>Variable or Operator</dt> 
<dd>Anything starting with a non-alphanumeric, non-quoting character will be placed as-is (not interpolated) into a string. This catches most variables and operators, the exception are alpha-numeric operators such as 'eq', 'gt', 'cmp', etc. Eventually I plan to add logic to catch all operators, but it appears I will have to hard-code them.  <pre>    # my_keyword $variable
    $part = '$variable';
    # my_keyword &lt;=&gt;
    $part = '&lt;=&gt;';
    </pre> </dd>
</dl> <h3>EVENTUAL OUTPUT</h3>
<p>Parser is designed such that it will transform any and all uses of your keyword into proper function calls.</p>
<p>That is this:</p>

<pre>    function x { ... }
</pre>
<p>Will become this:</p>

<pre>    function( 'x', sub { ... });
</pre>
<p><b>Note</b> Parser does not read in the entire codeblock, rather it injects a statement into the start of the block that uses a callback to attach the ');' to the end of the statement. This is per the documentation of Devel::Declare. Reading in the entire sub is not a desirable scenario.</p> <h2>DEVEL-DECLARE-PARSER API</h2> <h3>INTERNALS WARNING</h3>
<p><b>Parser objects are blessed arrays, not hashrefs.</b></p>
<p>If you want to create a new accessor use the <b>add_accessor()</b> class method. It will take care of assigning an unused array element to the attribute, and will create a read/write accessor sub for you.</p>

<pre>    __PACKAGE__-&gt;add_accessor( 'my_accessor' );
</pre>
<p>There are many public and private methods on the parser base class. Only the public methods are fully documented. Be sure to refer often to the list of private methods at the end of this document, accidently overriding a private method could have devastating consequences.</p> <h3>CLASS METHODS</h3>
<dl> 
<dt>$class-&gt;new( $name, $declarator, $offset )</dt> 
<dd>The constructor, &quot;DO NOT OVERRIDE THIS!&quot;</dd> 
<dt>$class-&gt;DEBUG($bool)</dt> 
<dd>Turn debugging on/off. This will output the line after it has been modified, as well as some context information. <p><b>NOTE:</b> This has a global effect, all parsers will start debugging.</p> </dd>
</dl> <h3>UTILITY METHODS</h3>
<dl> 
<dt>bail( @messages )</dt> 
<dd>Like croak, dies providing you context information. Since any death occurs inside the parser, carp provides useless information.</dd> 
<dt>diag( @message )</dt> 
<dd>Like carp, warns providing you context information. Since the warn occurs inside the parser carp provides useless information.</dd> 
<dt>end_quote($start_char)</dt> 
<dd>Find the end-character for the provide starting quote character. As in '{' returns '}' and '(' returns ')'. If there is no counter-part the start character is returned: &quot;'&quot; returns &quot;'&quot;.</dd> 
<dt><b>filename()</b></dt> 
<dd>Filename the rewrite is occurring against.</dd> 
<dt><b>linenum()</b></dt> 
<dd>Linenum the rewrite is occurring on.</dd> 
<dt><b>format_part()</b></dt> 
<dd>Returns the stringified form of a part datastructure. For variables and operators that is just the item itself as a string. For barewords or package names it is the item itself with single quotes wrapped around it. For quoted items it is the string wrapped in its proper quoting characters. If a second parameter is provided (and true) no single quotes will be added to barewords.</dd>
</dl> <h3>ACCESSORS</h3>
<p>These are the read/write accessors used by Parser. <b>Not all of these act on an</b> <b>array element, some will directly alter the current line.</b></p>
<dl> 
<dt><b>line()</b></dt> 
<dd>This will retrieve the current line from Devel-Declare. If given a value, that value will be set as the current line using Devel-Declare.</dd> 
<dt><b>name()</b></dt> 
<dd>Name of the declarator as provided via the parser.</dd> 
<dt><b>declarator()</b></dt> 
<dd>Name of the declarator as provided via the Devel-Declare.</dd> 
<dt><b>original_offset()</b></dt> 
<dd>Offset on the line when the parsing was started.</dd> 
<dt><b>offset()</b></dt> 
<dd>Current line offset.</dd> 
<dt><b>parts()</b></dt> 
<dd>Arrayref of parts (may be undef)</dd> 
<dt><b>new_parts()</b></dt> 
<dd>Arrayref of new parts (may be undef)</dd> 
<dt><b>end_char()</b></dt> 
<dd>Will be set to the character just after the completely parsed line (usually '{' or ';')</dd> 
<dt><b>prototype()</b></dt> 
<dd>Used internally for prototype tracking.</dd> 
<dt><b>contained()</b></dt> 
<dd>True if the parser determined this was a contained call. This means your keyword was followed by an opening paren, and the statement ended with a closing paren and semicolon. By default Parser will not modify such lines.</dd>
</dl> <h3>OVERRIDABLE METHODS</h3>
<p>These are methods you can, should, or may override in your baseclass.</p>
<dl> 
<dt><b>quote_chars()</b></dt> 
<dd>Specify the starting characters for quoted strings. (returns a list)</dd> 
<dt><b>end_chars()</b></dt> 
<dd>Characters to recognise as end of statement characters (';' and '{') (returns a list)</dd> 
<dt><b>inject()</b></dt> 
<dd>Code to inject into functions enhanced by this parser.</dd> 
<dt><b>pre_parse()</b></dt> 
<dd>Check if we want to process the line at all.</dd> 
<dt><b>parse()</b></dt> 
<dd>Turn the line into 'parts'.</dd> 
<dt><b>post_parse()</b></dt> 
<dd>Hook, currently does nothing.</dd> 
<dt><b>rewrite()</b></dt> 
<dd>Hook, currently takes all the arguments between the declarator and the codeblock/semicolon (which have been turned into 'parts' structures in the <b>parts()</b> attribute) and puts them into the <b>new_parts()</b> attribute. <p>This is usually the method you want to override.</p> </dd> 
<dt><b>write_line()</b></dt> 
<dd>Opens, fills in, and closes the line as a string, then rewrites the actual line using Devel::Declare.</dd> 
<dt><b>edit_line()</b></dt> 
<dd>Hook, currently does nothing.</dd> 
<dt><b>open_line()</b></dt> 
<dd>Usually returns '('. This is how to start a line following your keyword</dd> 
<dt><b>close_line()</b></dt> 
<dd>End the line, this means either re-inserting the opening '{' on the codeblock, along with any injections, or returning ');'</dd>
</dl> <h3>POSITION TRACKING</h3>
<dl> 
<dt>advance( $num_chars )</dt> 
<dd>Advances the offset by $num_chars.</dd> 
<dt><b>skip_declarator()</b></dt> 
<dd>Skips the declarator at the start of the line.</dd> 
<dt><b>skipspace()</b></dt> 
<dd>Advances the offset past any whitespace.</dd>
</dl> <h3>LINE EXAMINATION (NON-MODIFYING)</h3>
<p>These are used by <b>pre_parse()</b> to examine the line prior to any modification.</p>
<dl> 
<dt><b>is_contained()</b></dt> 
<dd>True if the line is of the format:  <pre>    keyword( ... );
    </pre> </dd> 
<dt><b>is_arrow_contained()</b></dt> 
<dd>True if the line is of the format:  <pre>    keyword word_or_string =&gt; ( ... );
    </pre> </dd> 
<dt><b>is_defenition()</b></dt> 
<dd>True if the line matches the regex m/sub[\s\n]+$name/sm</dd>
</dl> <h3>PART EXAMINATION</h3>
<p>These are methods that let you investigate the parts already parsed and placed in the <b>parts()</b> attribute.</p>
<dl> 
<dt><b>has_non_string_or_quote_parts()</b></dt> 
<dd>Returns a list of parts that are not strings, quotes, or barewords.</dd> 
<dt><b>has_string_or_quote_parts()</b></dt> 
<dd>Returns a list of parts that are strings, quotes, or barewords.</dd> 
<dt>has_keyword( $word )</dt> 
<dd>Check for a keyword in the parts</dd> 
<dt><b>has_comma()</b></dt> 
 
<dt><b>has_fat_comma()</b></dt> 

</dl> <h3>LINE EXAMINATION (MODIFYING)</h3>
<p>This examines the line returning part structures and removing elements from the line each time they are called.</p>
<dl> 
<dt><b>strip_item()</b></dt> 
 
<dt><b>strip_length()</b></dt> 
 
<dt><b>strip_remaining_items()</b></dt> 

</dl> <h3>LOOKING AHEAD</h3>
<p>These methods help the parser determine what comes next in a line. In most cases these are non-modifying.</p>
<dl> 
<dt><b>peek_is_block()</b></dt> 
 
<dt><b>peek_is_end()</b></dt> 
 
<dt><b>peek_is_other()</b></dt> 
 
<dt><b>peek_is_quote()</b></dt> 
 
<dt><b>peek_is_word()</b></dt> 
 
<dt><b>peek_item()</b></dt> 
 
<dt><b>peek_item_type()</b></dt> 
 
<dt><b>peek_num_chars()</b></dt> 
 
<dt><b>peek_other()</b></dt> 
 
<dt><b>peek_quote()</b></dt> 
 
<dt><b>peek_remaining()</b></dt> 
 
<dt><b>peek_word()</b></dt> 

</dl> <h3>PRIVATE METHODS</h3>
<p>Do not use these, and definitely do not override them in a subclass.</p>
<dl> 
<dt><b>_block_end_injection()</b></dt> 
 
<dt><b>_debug()</b></dt> 
 
<dt><b>_edit_block_end()</b></dt> 
 
<dt><b>_item_via_()</b></dt> 
 
<dt><b>_linestr_offset_from_dd()</b></dt> 
 
<dt><b>_move_via_()</b></dt> 
 
<dt><b>_peek_is_package()</b></dt> 
 
<dt><b>_peek_is_word()</b></dt> 
 
<dt><b>_quoted_from_dd()</b></dt> 
 
<dt><b>_scope_end()</b></dt> 
 
<dt><b>_stash()</b></dt> 
 
<dt><b>_unstash()</b></dt> 

</dl> <h2>FENNEC PROJECT</h2>
<p>This module is part of the Fennec project. See Fennec for more details. Fennec is a project to develop an extendable and powerful testing framework. Together the tools that make up the Fennec framework provide a potent testing environment.</p>
<p>The tools provided by Fennec are also useful on their own. Sometimes a tool created for Fennec is useful outside the greator framework. Such tools are turned into their own projects. This is one such project.</p>
<dl> 
<dt>Fennec - The core framework</dt> 
<dd>The primary Fennec project that ties them all together.</dd>
</dl> <h2>AUTHORS</h2>
<p>Chad Granum exodist7@gmail.com</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2010 Chad Granum</p>
<p>Devel-Declare-Parser is free software; Standard perl licence.</p>
<p>Devel-Declare-Parser is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the license for more details.</p>
