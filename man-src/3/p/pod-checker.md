---
title: "Pod::Checker(3)"
name: "pod-checker"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-checker/"
description: "Pod::Checker – check pod documents for syntax errors"
---

<p>Pod::Checker – check pod documents for syntax errors</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Checker;
  $syntax_okay = podchecker($filepath, $outputpath, %options);
  my $checker = Pod::Checker-&gt;new(%options);
  $checker-&gt;parse_from_file($filepath, \*STDERR);</code></pre><h2>OPTIONS/ARGUMENTS</h2>
<p>$filepath is the input POD to read and $outputpath is where to write POD syntax error messages. Either argument may be a scalar indicating a file-path, or else a reference to an open filehandle. If unspecified, the input-file it defaults to &quot;\*STDIN&quot;, and the output-file defaults to &quot;\*STDERR&quot;.</p> <h3><b>podchecker()</b></h3>
<p>This function can take a hash of options:</p>
<dl> 
<dt><b>-warnings</b> =&gt; <i>val</i></dt> 
<dd>Turn warnings on/off. <i>val</i> is usually 1 for on, but higher values trigger additional warnings. See &quot;Warnings&quot;.</dd> 
<dt><b>-quiet</b> =&gt; <i>val</i></dt> 
<dd>If &quot;val&quot; is true, do not print any errors/warnings.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>podchecker</b> will perform syntax checking of Perl5 POD format documentation.</p>
<p>Curious/ambitious users are welcome to propose additional features they wish to see in <b>Pod::Checker</b> and <b>podchecker</b> and verify that the checks are consistent with perlpod.</p>
<p>The following checks are currently performed:</p>
<ul> <li>Unknown '=xxxx' commands, unknown 'X&lt;...&gt;' interior-sequences, and unterminated interior sequences.</li> <li>Check for proper balancing of &quot;=begin&quot; and &quot;=end&quot;. The contents of such a block are generally ignored, i.e. no syntax checks are performed.</li> <li>Check for proper nesting and balancing of &quot;=over&quot;, &quot;=item&quot; and &quot;=back&quot;.</li> <li>Check for same nested interior-sequences (e.g. &quot;L&lt;...L&lt;...&gt;...&gt;&quot;).</li> <li>Check for malformed or non-existing entities &quot;E&lt;...&gt;&quot;.</li> <li>Check for correct syntax of hyperlinks &quot;L&lt;...&gt;&quot;. See perlpod for details.</li> <li>Check for unresolved document-internal links. This check may also reveal misspelled links that seem to be internal links but should be links to something else.</li>
</ul> <h2>DIAGNOSTICS</h2> <h3>Errors</h3>
<ul> <li>empty =headn <p>A heading (&quot;=head1&quot; or &quot;=head2&quot;) without any text? That ain't no heading!</p> </li> <li>=over on line <i>N</i> without closing =back</li> <li>You forgot a '=back' before '=head<i>N</i>'</li> <li>=over is the last thing in the document?! <p>The &quot;=over&quot; command does not have a corresponding &quot;=back&quot; before the next heading (&quot;=head1&quot; or &quot;=head2&quot;) or the end of the file.</p> </li> <li>'=item' outside of any '=over'</li> <li>=back without =over <p>An &quot;=item&quot; or &quot;=back&quot; command has been found outside a &quot;=over&quot;/&quot;=back&quot; block.</p> </li> <li>Can't have a 0 in =over <i>N</i> <p>You need to indent a strictly positive number of spaces, not 0.</p> </li> <li>=over should be: '=over' or '=over positive_number' <p>Either have an argumentless =over, or have its argument a strictly positive number.</p> </li> <li>=begin <i>TARGET</i> without matching =end <i>TARGET</i> <p>A &quot;=begin&quot; command was found that has no matching =end command.</p> </li> <li>=begin without a target? <p>A &quot;=begin&quot; command was found that is not followed by the formatter specification.</p> </li> <li>=end <i>TARGET</i> without matching =begin. <p>A standalone &quot;=end&quot; command was found.</p> </li> <li>'=end' without a target? <p>'=end' directives need to have a target, just like =begin directives.</p> </li> <li>'=end <i>TARGET</i>' is invalid. <p><i>TARGET</i> needs to be one word</p> </li> <li>=end <i>CONTENT</i> doesn't match =begin <i>TARGET</i> <p><i>CONTENT</i> needs to match =begin's <i>TARGET</i>.</p> </li> <li>=for without a target? <p>There is no specification of the formatter after the &quot;=for&quot; command.</p> </li> <li>unresolved internal link <i>NAME</i> <p>The given link to <i>NAME</i> does not have a matching node in the current POD. This also happened when a single word node name is not enclosed in &quot;&quot;.</p> </li> <li>Unknown directive: <i>CMD</i> <p>An invalid POD command has been found. Valid are &quot;=head1&quot;, &quot;=head2&quot;, &quot;=head3&quot;, &quot;=head4&quot;, &quot;=over&quot;, &quot;=item&quot;, &quot;=back&quot;, &quot;=begin&quot;, &quot;=end&quot;, &quot;=for&quot;, &quot;=pod&quot;, &quot;=cut&quot;</p> </li> <li>Deleting unknown formatting code <i>SEQ</i> <p>An invalid markup command has been encountered. Valid are: &quot;B&lt;&gt;&quot;, &quot;C&lt;&gt;&quot;, &quot;E&lt;&gt;&quot;, &quot;F&lt;&gt;&quot;, &quot;I&lt;&gt;&quot;, &quot;L&lt;&gt;&quot;, &quot;S&lt;&gt;&quot;, &quot;X&lt;&gt;&quot;, &quot;Z&lt;&gt;&quot;</p> </li> <li>Unterminated <i>SEQ</i>&lt;&gt; sequence <p>An unclosed formatting code</p> </li> <li>An E&lt;...&gt; surrounding strange content <p>The <i>STRING</i> found cannot be interpreted as a character entity.</p> </li> <li>An empty E&lt;&gt;</li> <li>An empty &quot;L&lt;&gt;&quot;</li> <li>An empty X&lt;&gt; <p>There needs to be content inside E, L, and X formatting codes.</p> </li> <li>Spurious text after =pod / =cut <p>The commands &quot;=pod&quot; and &quot;=cut&quot; do not take any arguments.</p> </li> <li>=back doesn't take any parameters, but you said =back <i>ARGUMENT</i> <p>The &quot;=back&quot; command does not take any arguments.</p> </li> <li>=pod directives shouldn't be over one line long! Ignoring all <i>N</i> lines of content <p>Self explanatory</p> </li> <li>=cut found outside a pod block. <p>A '=cut' directive found in the middle of non-POD</p> </li> <li>Invalid =encoding syntax: <i>CONTENT</i> <p>Syntax error in =encoding directive</p> </li>
</ul> <h3>Warnings</h3>
<p>These may not necessarily cause trouble, but indicate mediocre style.</p>
<ul> <li>nested commands <i>CMD</i>&lt;...<i>CMD</i>&lt;...&gt;...&gt; <p>Two nested identical markup commands have been found. Generally this does not make sense.</p> </li> <li>multiple occurrences (<i>N</i>) of link target <i>name</i> <p>The POD file has some &quot;=item&quot; and/or &quot;=head&quot; commands that have the same text. Potential hyperlinks to such a text cannot be unique then. This warning is printed only with warning level greater than one.</p> </li> <li>line containing nothing but whitespace in paragraph <p>There is some whitespace on a seemingly empty line. POD is very sensitive to such things, so this is flagged. <b>vi</b> users switch on the <b>list</b> option to avoid this problem.</p> </li> <li>=item has no contents <p>There is a list &quot;=item&quot; that has no text contents. You probably want to delete empty items.</p> </li> <li>You can't have =items (as at line <i>N</i>) unless the first thing after the =over is an =item <p>A list introduced by &quot;=over&quot; starts with a text or verbatim paragraph, but continues with &quot;=item&quot;s. Move the non-item paragraph out of the &quot;=over&quot;/&quot;=back&quot; block.</p> </li> <li>Expected '=item <i>EXPECTED VALUE</i>'</li> <li>Expected '=item *'</li> <li>Possible =item type mismatch: '<i>x</i>' found leading a supposed definition =item <p>A list started with e.g. a bullet-like &quot;=item&quot; and continued with a numbered one. This is obviously inconsistent. For most translators the type of the <i>first</i> &quot;=item&quot; determines the type of the list.</p> </li> <li>You have '=item x' instead of the expected '=item <i>N</i>' <p>Erroneous numbering of =item numbers; they need to ascend consecutively.</p> </li> <li>Unknown E content in E&lt;<i>CONTENT</i>&gt; <p>A character entity was found that does not belong to the standard ISO set or the POD specials &quot;verbar&quot; and &quot;sol&quot;. <i>Currently, this warning</i> <i>only appears if a character entity was found that does not have a Unicode</i> <i>character. This should be fixed to adhere to the original warning.</i></p> </li> <li>empty =over/=back block <p>The list opened with &quot;=over&quot; does not contain anything.</p> </li> <li>empty section in previous paragraph <p>The previous section (introduced by a &quot;=head&quot; command) does not contain any valid content. This usually indicates that something is missing. Note: A &quot;=head1&quot; followed immediately by &quot;=head2&quot; does not trigger this warning.</p> </li> <li>Verbatim paragraph in NAME section <p>The NAME section (&quot;=head1 NAME&quot;) should consist of a single paragraph with the script/module name, followed by a dash `-' and a very short description of what the thing is good for.</p> </li> <li>=head<i>n</i> without preceding higher level <p>For example if there is a &quot;=head2&quot; in the POD file prior to a &quot;=head1&quot;.</p> </li> <li>A non-empty Z&lt;&gt; <p>The &quot;Z&lt;&gt;&quot; sequence is supposed to be empty. Caveat: this issue is detected in Pod::Simple and will be flagged as an <i>ERROR</i> by any client code; any contents of &quot;Z&lt;...&gt;&quot; will be disregarded, anyway.</p> </li>
</ul> <h3>Hyperlinks</h3>
<p>There are some warnings with respect to malformed hyperlinks:</p>
<ul> <li>ignoring leading/trailing whitespace in link <p>There is whitespace at the beginning or the end of the contents of L&lt;...&gt;.</p> </li> <li>alternative text/node '%s' contains non-escaped | or / <p>The characters &quot;|&quot; and &quot;/&quot; are special in the L&lt;...&gt; context. Although the hyperlink parser does its best to determine which &quot;/&quot; is text and which is a delimiter in case of doubt, one ought to escape these literal characters like this:</p>  <pre>  /     E&lt;sol&gt;
  |     E&lt;verbar&gt;
    </pre> </li>
</ul>
<p>Note that the line number of the error/warning may refer to the line number of the start of the paragraph in which the error/warning exists, not the line number that the error/warning is on. This bug is present in errors/warnings related to formatting codes. <i>This should be fixed.</i></p> <h2>RETURN VALUE</h2>
<p><b>podchecker</b> returns the number of POD syntax errors found or -1 if there were no POD commands at all found in the file.</p> <h2>EXAMPLES</h2>
<p>See &quot;SYNOPSIS&quot;</p> <h2>SCRIPTS</h2>
<p>The <b>podchecker</b> script that comes with this distribution is a lean wrapper around this module. See the online manual with</p>

<pre>  podchecker -help
  podchecker -man
</pre> <h2>INTERFACE</h2>
<p>While checking, this module collects document properties, e.g. the nodes for hyperlinks (&quot;=headX&quot;, &quot;=item&quot;) and index entries (&quot;X&lt;&gt;&quot;). POD translators can use this feature to syntax-check and get the nodes in a first pass before actually starting to convert. This is expensive in terms of execution time, but allows for very robust conversions.</p>
<p>Since v1.24 the <b>Pod::Checker</b> module uses only the <b>poderror</b> method to print errors and warnings. The summary output (e.g. &quot;Pod syntax OK&quot;) has been dropped from the module and has been included in <b>podchecker</b> (the script). This allows users of <b>Pod::Checker</b> to control completely the output behavior. Users of <b>podchecker</b> (the script) get the well-known behavior.</p>
<p>v1.45 inherits from Pod::Simple as opposed to all previous versions inheriting from Pod::Parser. Do <b>not</b> use Pod::Simple's interface when using Pod::Checker unless it is documented somewhere on this page. I repeat, DO <b>NOT</b> USE POD::SIMPLE'S INTERFACE.</p>
<p>The following list documents the overrides to Pod::Simple, primarily to make Pod::Coverage happy:</p>
<dl> 
<dt>end_B</dt> 
 
<dt>end_C</dt> 
 
<dt>end_Document</dt> 
 
<dt>end_F</dt> 
 
<dt>end_I</dt> 
 
<dt>end_L</dt> 
 
<dt>end_Para</dt> 
 
<dt>end_S</dt> 
 
<dt>end_X</dt> 
 
<dt>end_fcode</dt> 
 
<dt>end_for</dt> 
 
<dt>end_head</dt> 
 
<dt>end_head1</dt> 
 
<dt>end_head2</dt> 
 
<dt>end_head3</dt> 
 
<dt>end_head4</dt> 
 
<dt>end_item</dt> 
 
<dt>end_item_bullet</dt> 
 
<dt>end_item_number</dt> 
 
<dt>end_item_text</dt> 
 
<dt>handle_pod_and_cut</dt> 
 
<dt>handle_text</dt> 
 
<dt>handle_whiteline</dt> 
 
<dt>hyperlink</dt> 
 
<dt>scream</dt> 
 
<dt>start_B</dt> 
 
<dt>start_C</dt> 
 
<dt>start_Data</dt> 
 
<dt>start_F</dt> 
 
<dt>start_I</dt> 
 
<dt>start_L</dt> 
 
<dt>start_Para</dt> 
 
<dt>start_S</dt> 
 
<dt>start_Verbatim</dt> 
 
<dt>start_X</dt> 
 
<dt>start_fcode</dt> 
 
<dt>start_for</dt> 
 
<dt>start_head</dt> 
 
<dt>start_head1</dt> 
 
<dt>start_head2</dt> 
 
<dt>start_head3</dt> 
 
<dt>start_head4</dt> 
 
<dt>start_item_bullet</dt> 
 
<dt>start_item_number</dt> 
 
<dt>start_item_text</dt> 
 
<dt>start_over</dt> 
 
<dt>start_over_block</dt> 
 
<dt>start_over_bullet</dt> 
 
<dt>start_over_empty</dt> 
 
<dt>start_over_number</dt> 
 
<dt>start_over_text</dt> 
 
<dt>whine</dt> 
 
<dt>&quot;Pod::Checker-&gt;new( %options )&quot;</dt> 
<dd>Return a reference to a new Pod::Checker object that inherits from Pod::Simple and is used for calling the required methods later. The following options are recognized: <p>&quot;-warnings =&gt; num&quot; <br/> Print warnings if &quot;num&quot; is true. The higher the value of &quot;num&quot;, the more warnings are printed. Currently there are only levels 1 and 2.</p> <p>&quot;-quiet =&gt; num&quot; <br/> If &quot;num&quot; is true, do not print any errors/warnings. This is useful when Pod::Checker is used to munge POD code into plain text from within POD formatters.</p> </dd> 
<dt>&quot;$checker-&gt;poderror( @args )&quot;</dt> 
 
<dt>&quot;$checker-&gt;poderror( {%opts}, @args )&quot;</dt> 
<dd>Internal method for printing errors and warnings. If no options are given, simply prints &quot;@_&quot;. The following options are recognized and used to form the output:  <pre>  -msg
    </pre> <p>A message to print prior to @args.</p>  <pre>  -line
    </pre> <p>The line number the error occurred in.</p>  <pre>  -file
    </pre> <p>The file (name) the error occurred in. Defaults to the name of the current file being processed.</p>  <pre>  -severity
    </pre> <p>The error level, should be 'WARNING' or 'ERROR'.</p> </dd> 
<dt>&quot;$checker-&gt;num_errors()&quot;</dt> 
<dd>Set (if argument specified) and retrieve the number of errors found.</dd> 
<dt>&quot;$checker-&gt;num_warnings()&quot;</dt> 
<dd>Set (if argument specified) and retrieve the number of warnings found.</dd> 
<dt>&quot;$checker-&gt;name()&quot;</dt> 
<dd>Set (if argument specified) and retrieve the canonical name of POD as found in the &quot;=head1 NAME&quot; section.</dd> 
<dt>&quot;$checker-&gt;node()&quot;</dt> 
<dd>Add (if argument specified) and retrieve the nodes (as defined by &quot;=headX&quot; and &quot;=item&quot;) of the current POD. The nodes are returned in the order of their occurrence. They consist of plain text, each piece of whitespace is collapsed to a single blank.</dd> 
<dt>&quot;$checker-&gt;idx()&quot;</dt> 
<dd>Add (if argument specified) and retrieve the index entries (as defined by &quot;X&lt;&gt;&quot;) of the current POD. They consist of plain text, each piece of whitespace is collapsed to a single blank.</dd> 
<dt>&quot;$checker-&gt;hyperlinks()&quot;</dt> 
<dd>Retrieve an array containing the hyperlinks to things outside the current POD (as defined by &quot;L&lt;&gt;&quot;). <p>Each is an instance of a class with the following methods:</p> </dd> 
<dt><b>line()</b></dt> 
<dd>Returns the approximate line number in which the link was encountered</dd> 
<dt><b>type()</b></dt> 
<dd>Returns the type of the link; one of: &quot;url&quot; for things like &quot;http://www.foo&quot;, &quot;man&quot; for man pages, or &quot;pod&quot;.</dd> 
<dt><b>page()</b></dt> 
<dd>Returns the linked-to page or url.</dd> 
<dt><b>node()</b></dt> 
<dd>Returns the anchor or node within the linked-to page, or an empty string (&quot;&quot;) if none appears in the link.</dd>
</dl> <h2>AUTHOR</h2>
<p>Please report bugs using &lt;http://rt.cpan.org&gt;.</p>
<p>Brad Appleton &lt;bradapp@enteract.com&gt; (initial version), Marek Rouchal &lt;marekr@cpan.org&gt;, Marc Green &lt;marcgreen@cpan.org&gt; (port to Pod::Simple) Ricardo Signes &lt;rjbs@cpan.org&gt; (more porting to Pod::Simple) Karl Williamson &lt;khw@cpan.org&gt; (more porting to Pod::Simple)</p>
<p>Based on code for <b>Pod::Text::pod2text()</b> written by Tom Christiansen &lt;tchrist@mox.perl.com&gt;</p>
