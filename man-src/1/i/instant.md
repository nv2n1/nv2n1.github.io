---
title: "instant(1)"
name: "instant"
section: "1"
letter: "i"
url: "/docs/linux/man/1-instant/"
description: "instant – manipulates ESIS from parsed SGML instance"
---

<p>instant - manipulates ESIS from parsed SGML instance</p> <h2>Synopsis</h2>
<pre><code>instant [ -bhuvxHISW ] [ -t file] [ -s file] [ -c file] [ -o file] [ -D variable=value ...] [ -i id] [ -l directory] [file]</code></pre><h2>Description</h2>
<p>The <b>instant</b> program manipulates an SGML document instance in a variety of ways, including translating into a form suitable for a formatting application and printing information about this instance. Input to <b>instant</b> is the output of <b>onsgmls</b>, whose format is called Element Structure Information Set (ESIS).</p> <h2>Flags</h2>
<p>The following are the possible command line options to <b>instant</b>. Output is sent to the standard output, except where otherwise noted. <br/>
</p>
<dl> 
<dt><b>-t</b> <i>file</i></dt> 
<dd>Translate the SGML instance to another form, usually suitable for a formatting application. The <i>file</i> is called a translation spec, which specifies how the tags are to be translated. See <b>transpec</b>(5). By convention, names for <i>file</i> use the suffix <b>.ts</b>, for <i>translation spec</i>.</dd> 
<dt><b>-s</b> <i>file</i> </dt> 
<dd>Specifies a file of mappings for SDATA entities in the instance. The file is of two columns, separated by one or more tabs. Spaces can <i>not</i> be used as the separator because spaces are allowable as the content of the columns. The first column is the entity data to map, the second is the string that the data is mapped to. The entity data is typically what is found in public ISO entity sets, such as the General Technical and Publishing sets. The mappings are specific to the formatting application used. For example, to map the em dash entity, <b>[mdash ]</b>, in the Publishing set to the TeX representation, the first column would be <b>[mdash ]</b> and the second column <b>---</b>. Lines beginning with a <b>#</b> are comments, and are ignored. Empty lines are also ignored.</dd> 
<dt><b>-c</b> <i>file</i> </dt> 
<dd>Specifies a file of string mappings for characters in the instance. The file is of two columns, separated by white space. The first is the character to map, the second is the string that the character is mapped to. The mappings are specific to the formatting application used. Lines beginning with a <b>#</b> are comments, and are ignored. Empty lines are also ignored.</dd> 
<dt><b>-d</b></dt> 
<dd>strip newline at the beginning of data records</dd> 
<dt><b>-f </b><i>length</i></dt> 
<dd>Set the threshold for the length, in characters, of an &lt;Entry&gt;, over which it is called a block of filled text, to <i>length</i>.</dd> 
<dt><b>-o</b> <i>file</i> </dt> 
<dd>Write all output (except error and warning messages) to file <i>file</i>. By default, output goes to stdout.</dd> 
<dt><b>-h</b></dt> 
<dd>Print a text representation of the hierarchy of the instance elements. The deeper an element is in the tree, the more it is indented. The data content is not printed.</dd> 
<dt><b>-u</b></dt> 
<dd>Print a summary of the usage of each element in the instance. Information given includes attributes, number of children, and depth in the hierarchy.</dd> 
<dt><b>-S</b></dt> 
<dd>Print some statistics about element usage in the instance, including how often each element is used and how much PCDATA is contained.</dd> 
<dt><b>-x</b></dt> 
<dd>Print the context of each element in the instance, from each element to the root of the document tree.</dd> 
<dt><b>-v</b></dt> 
<dd>Validate the SGML instance based on the set of constraints or descriptions in the transpec file. This flags tells <b>instant</b> to turn off normal output, leaving only diagnostics.</dd> 
<dt><b>-l</b> <i>directory</i></dt> 
<dd>Try to read the translation specs or other files from in the directory <i>directory</i> if not found in the current directory. This is called the library directory. The environment variable <i>TPT_LIB</i> may also be used to specify this.</dd> 
<dt><b>-b</b></dt> 
<dd>Interactive browser mode. The user is prompted for actions, which include moving among and examining the various nodes in the hierarchy of the instance, displaying information about them, etc.</dd> 
<dt><b>-I</b></dt> 
<dd>List the IDs of all elements in the instance that have an ID. The format is more suitable for other programs than humans. Lines show the ID, element GI, filename, and line, separated by colons. (This depends on the <b>-l</b> option to <b>onsgmls</b> which provide filenames and line numbers.)</dd> 
<dt><b>-i</b> <i>id</i></dt> 
<dd>When translating the instance, begin processing at the element whose ID is <i>id</i> instead of the topmost element.</dd> 
<dt><b>-D</b> <i>variable</i><b>=</b><i>value</i></dt> 
<dd>Define the variable <i>variable</i> with value <i>value</i>.</dd> 
<dt><b>-W</b></dt> 
<dd>Do not print warning messages.</dd> 
<dt><b>-H</b></dt> 
<dd>Print a help message briefly describing the options.</dd> 
<dt><i>file</i></dt> 
<dd>Read the instance from the file <i>file</i>. This is expected to be the output of the program <b>onsgmls</b>. If not specified, <b>instant</b> reads the instance from its standard input.</dd>
</dl>
<p>In some cases it makes no sense to combine options. This is especially true if one of the options is to perform a translation. No checking is done for this.</p> <h2>Interactive Browser</h2>
<p>These are the commands to the interactive browser: <br/>
</p>
<dl> 
<dt><b>cd</b> <i>args ...</i></dt> 
<dd>Change to a different element in the hierarchy. <b>cd</b> <b>id</b> <i>id</i> will change to the element whose ID is <i>id</i>. <b>cd</b> <i>N</i> will change to the <i>N</i>th child element of the current element. Several values of <i>N</i> may be specified, so the program will change to successively descending elements in the hierarchy. The string <b>..</b> may appear for <i>N</i> to move up a level in the hierarchy (like in a unix file system). A <b>/</b> may be specified for <i>N</i> to change to the top of the hierarchy.</dd> 
<dt><b>cont</b></dt> 
<dd>Print the context of each element.</dd> 
<dt><b>data</b> <i>N</i></dt> 
<dd>Show the data content (PCDATA, RCDATA, and DATA) of child node N.</dd> 
<dt><b>find</b> <i>spec</i></dt> 
<dd>Find paths to elements matching <i>spec</i>, where <i>spec</i> may be one of:</dd>
</dl> <dl> 
<dt><b>parent</b> <i>gi</i></dt> 
<dd>Find all elements whose parent element is <i>gi</i>.</dd> 
<dt><b>child</b> <i>gi</i></dt> 
<dd>Find all elements which have a child element <i>gi</i>.</dd> 
<dt><b>gi</b> <i>gi</i></dt> 
<dd>Find all elements whose name is <i>gi</i>.</dd> 
<dt><b>attr</b> <i>name</i> <i>value</i></dt> 
<dd>Find all elements that have a attribute <i>name</i> that have a value <i>value</i>.</dd>
</dl><dl> 
<dt><b>id</b> <i>ID</i></dt> 
<dd>Show location of element whose ID is <i>ID</i>. If <i>ID</i> is <b>?</b>, it will list all IDs with the paths to them.</dd> 
<dt><b>ls</b></dt> 
<dd>List information about the current element in the hierarchy. This includes element name, line number in instance, context, attributes and their values, child elements, data directly within this element, and the order of the current element among its siblings.</dd> 
<dt><b>q</b> <i>relation</i> <i>element</i></dt> 
<dd>Report whether or not the current element has the relation <i>relation</i> to the named element <i>element</i>. Values of <i>relation</i> are the same as for <b>_followrel</b> in <b>transpec</b> reference page.</dd> 
<dt><b>stat</b></dt> 
<dd>Show statistics about the hierarchy.</dd> 
<dt><b>sum</b></dt> 
<dd>Show a tag usage summary about the hierarchy.</dd> 
<dt><b>tran</b> <i>transpec</i> <i>outfile</i></dt> 
<dd>Write translated output using trans spec <i>transpec</i> to file <i>outfile</i>. If <i>outfile</i> is not specified, output is sent to stdout.</dd> 
<dt><b>tree</b></dt> 
<dd>Print a textual representation of the hierarchy of the instance, where deeper elements are indented more.</dd> 
<dt><b>where</b></dt> 
<dd>Show current position in the hierarchy.</dd> 
<dt>&lt;<b>control-D</b>&gt;</dt> 
<dd>Exits the program.</dd>
</dl>
<p>The <b>stat</b>, <b>sum</b>, <b>tree</b>, <b>cont</b> commands take an optional first argument (of any value), which means to only consider the entire instance instead of the hierarchy from the current element.</p> <h2>Files</h2>
<dl> 
<dt><i>file</i><b>.ts</b></dt> 
<dd>Translation specification file.</dd> 
<dt><i>file</i><b>.sdata</b></dt> 
<dd>SDATA entity mapping file.</dd> 
<dt><i>file</i><b>.cmap</b></dt> 
<dd>Character mapping file.</dd>
</dl> <h2>Related Information</h2>
<p><b>transpec</b>(5), <b><a href="/docs/linux/man/1-onsgmls/">onsgmls</a></b>(1), Standard Generalized Markup Language (SGML), ISO 8879.</p>
