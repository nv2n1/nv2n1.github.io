---
title: "Locale::Po4a::TransTractor(3)"
name: "locale-po4a-transtractor"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-po4a-transtractor/"
description: "Locale::Po4a::TransTractor – generic trans(lator ex)tractor."
---

<p>Locale::Po4a::TransTractor – generic trans(lator ex)tractor.</p> <h2>DESCRIPTION</h2>
<p>The po4a (PO for anything) project goal is to ease translations (and more interestingly, the maintenance of translations) using gettext tools on areas where they were not expected like documentation.</p>
<p>This class is the ancestor of every po4a parser used to parse a document, to search translatable strings, to extract them to a PO file and to replace them by their translation in the output document.</p>
<p>More formally, it takes the following arguments as input:</p>
<ul> <li>a document to translate;</li> <li>a PO file containing the translations to use.</li>
</ul>
<p>As output, it produces:</p>
<ul> <li>another PO file, resulting of the extraction of translatable strings from the input document;</li> <li>a translated document, with the same structure than the one in input, but with all translatable strings replaced with the translations found in the PO file provided in input.</li>
</ul>
<p>Here is a graphical representation of this:</p>

<pre>   Input document --\                             /---&gt; Output document
                     \                           /       (translated)
                      +-&gt; parse() function -----+
                     /                           \
   Input PO --------/                             \---&gt; Output PO
                                                         (extracted)
</pre> <h2>FUNCTIONS YOUR PARSER SHOULD OVERRIDE</h2>
<dl> 
<dt><b>parse()</b></dt> 
<dd>This is where all the work takes place: the parsing of input documents, the generation of output, and the extraction of the translatable strings. This is pretty simple using the provided functions presented in the section <b>INTERNAL FUNCTIONS</b> below. See also the <b>SYNOPSIS</b>, which presents an example. <p>This function is called by the <b>process()</b> function below, but if you choose to use the <b>new()</b> function, and to add content manually to your document, you will have to call this function yourself.</p> </dd> 
<dt><b>docheader()</b></dt> 
<dd>This function returns the header we should add to the produced document, quoted properly to be a comment in the target language. See the section <b>Educating developers about translations</b>, from <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7), for what it is good for.</dd>
</dl> <h2>SYNOPSIS</h2>
<p>The following example parses a list of paragraphs beginning with "&lt;p&gt;". For the sake of simplicity, we assume that the document is well formatted, i.e. that '&lt;p&gt;' tags are the only tags present, and that this tag is at the very beginning of each paragraph.</p><pre><code> sub parse {
   my $self = shift;
   PARAGRAPH: while (1) {
       my ($paragraph,$pararef)=("","");
       my $first=1;
       my ($line,$lref)=$self-&gt;shiftline();
       while (defined($line)) {
           if ($line =~ m/&lt;p&gt;/ &amp;&amp; !$first--; ) {
               # Not the first time we see &lt;p&gt;.
               # Reput the current line in input,
               #  and put the built paragraph to output
               $self-&gt;unshiftline($line,$lref);
               # Now that the document is formed, translate it:
               #   - Remove the leading tag
               $paragraph =~ s/^&lt;p&gt;//s;
               #   - push to output the leading tag (untranslated) and the
               #     rest of the paragraph (translated)
               $self-&gt;pushline(  "&lt;p&gt;"
                               . $self-&gt;translate($paragraph,$pararef)
                               );
               next PARAGRAPH;
           } else {
               # Append to the paragraph
               $paragraph .= $line;
               $pararef = $lref unless(length($pararef));
           }
           # Reinit the loop
           ($line,$lref)=$self-&gt;shiftline();
       }
       # Did not get a defined line? End of input file.
       return;
   }
 }</code></pre><p>Once you've implemented the parse function, you can use your document class, using the public interface presented in the next section.</p><h2>PUBLIC INTERFACE for scripts using your parser</h2> <h3>Constructor</h3>
<dl> 
<dt>process(%)</dt> 
<dd>This function can do all you need to do with a po4a document in one invocation. Its arguments must be packed as a hash. ACTIONS:</dd>
</dl> <dl> 
<dt>a.</dt> 
<dd>Reads all the PO files specified in po_in_name</dd> 
<dt>b.</dt> 
<dd>Reads all original documents specified in file_in_name</dd> 
<dt>c.</dt> 
<dd>Parses the document</dd> 
<dt>d.</dt> 
<dd>Reads and applies all the addenda specified</dd> 
<dt>e.</dt> 
<dd>Writes the translated document to file_out_name (if given)</dd> 
<dt>f.</dt> 
<dd>Writes the extracted PO file to po_out_name (if given)</dd>
</dl> <p>ARGUMENTS, beside the ones accepted by <b>new()</b> (with expected type):</p>
<dl> 
<dt>file_in_name (@)</dt> 
<dd>List of filenames where we should read the input document.</dd> 
<dt>file_in_charset ($)</dt> 
<dd>Charset used in the input document (if it isn't specified, use UTF-8).</dd> 
<dt>file_out_name ($)</dt> 
<dd>Filename where we should write the output document.</dd> 
<dt>file_out_charset ($)</dt> 
<dd>Charset used in the output document (if it isn't specified, use UTF-8).</dd> 
<dt>po_in_name (@)</dt> 
<dd>List of filenames where we should read the input PO files from, containing the translation which will be used to translate the document.</dd> 
<dt>po_out_name ($)</dt> 
<dd>Filename where we should write the output PO file, containing the strings extracted from the input document.</dd> 
<dt>addendum (@)</dt> 
<dd>List of filenames where we should read the addenda from.</dd> 
<dt>addendum_charset ($)</dt> 
<dd>Charset for the addenda.</dd>
</dl> 
<dl> 
<dt>new(%)</dt> 
<dd>Create a new po4a document. Accepted options (in the hash passed as a parameter):</dd>
</dl> <dl> 
<dt>verbose ($)</dt> 
<dd>Sets the verbosity.</dd> 
<dt>debug ($)</dt> 
<dd>Sets the debugging.</dd> 
<dt>wrapcol ($)</dt> 
<dd>The column at which we should wrap text in output document (default: 76). <p>The negative value means not to wrap lines at all.</p> </dd>
</dl> <p>Also it accepts next options for underlying Po-files: <b>porefs</b>, <b>copyright-holder</b>, <b>msgid-bugs-address</b>, <b>package-name</b>, <b>package-version</b>, <b>wrap-po</b>.</p> <h3>Manipulating document files</h3>
<dl> 
<dt>read($$$)</dt> 
<dd>Add another input document data at the end of the existing array &quot;@{$self-&gt;{TT}{doc_in}}&quot;. <p>This function takes two mandatory arguments and an optional one. <br/> * The filename to read on disk; <br/> * The name to use as filename when building the reference in the PO file; <br/> * The charset to use to read that file (UTF-8 by default)</p> <p>This array &quot;@{$self-&gt;{TT}{doc_in}}&quot; holds this input document data as an array of strings with alternating meanings. <br/> * The string $textline holding each line of the input text data. <br/> * The string &quot;$filename:$linenum&quot; holding its location and called as <br/> &quot;reference&quot; (&quot;linenum&quot; starts with 1).</p> <p>Please note that it does not parse anything. You should use the <b>parse()</b> function when you're done with packing input files into the document.</p> </dd> 
<dt>write($)</dt> 
<dd>Write the translated document to the given filename. <p>This translated document data are provided by: <br/> * &quot;$self-&gt;docheader()&quot; holding the header text for the plugin, and <br/> * &quot;@{$self-&gt;{TT}{doc_out}}&quot; holding each line of the main translated text in the array.</p> </dd>
</dl> <h3>Manipulating PO files</h3>
<dl> 
<dt>readpo($)</dt> 
<dd>Add the content of a file (which name is passed as argument) to the existing input PO. The old content is not discarded.</dd> 
<dt>writepo($)</dt> 
<dd>Write the extracted PO file to the given filename.</dd> 
<dt><b>stats()</b></dt> 
<dd>Returns some statistics about the translation done so far. Please note that it's not the same statistics than the one printed by msgfmt --statistic. Here, it's stats about recent usage of the PO file, while msgfmt reports the status of the file. It is a wrapper to the Locale::Po4a::Po::stats_get function applied to the input PO file. Example of use:  <pre>    [normal use of the po4a document...]
    ($percent,$hit,$queries) = $document-&gt;stats();
    print &quot;We found translations for $percent\%  ($hit from $queries) of strings.\n&quot;;
    </pre> </dd>
</dl> <h3>Manipulating addenda</h3>
<dl> 
<dt>addendum($)</dt> 
<dd>Please refer to <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7) for more information on what addenda are, and how translators should write them. To apply an addendum to the translated document, simply pass its filename to this function and you are done ;) <p>This function returns a non-null integer on error.</p> </dd>
</dl> <h2>INTERNAL FUNCTIONS used to write derivative parsers</h2> <h3>Getting input, providing output</h3>
<p>Four functions are provided to get input and return output. They are very similar to shift/unshift and push/pop of Perl.</p>

<pre> * Perl shift returns the first array item and drop it from the array.
 * Perl unshift prepends an item to the array as the first array item.
 * Perl pop returns the last array item and drop it from the array.
 * Perl push appends an item to the array as the last array item.
</pre>
<p>The first pair is about input, while the second is about output. Mnemonic: in input, you are interested in the first line, what shift gives, and in output you want to add your result at the end, like push does.</p>
<dl> 
<dt><b>shiftline()</b></dt> 
<dd>This function returns the first line to be parsed and its corresponding reference (packed as an array) from the array &quot;@{$self-&gt;{TT}{doc_in}}&quot; and drop these first 2 array items. Here, the reference is provided by a string &quot;$filename:$linenum&quot;.</dd> 
<dt>unshiftline($$)</dt> 
<dd>Unshifts the last shifted line of the input document and its corresponding reference back to the head of &quot;{$self-&gt;{TT}{doc_in}}&quot;.</dd> 
<dt>pushline($)</dt> 
<dd>Push a new line to the end of &quot;{$self-&gt;{TT}{doc_out}}&quot;.</dd> 
<dt><b>popline()</b></dt> 
<dd>Pop the last pushed line from the end of &quot;{$self-&gt;{TT}{doc_out}}&quot;.</dd>
</dl> <h3>Marking strings as translatable</h3>
<p>One function is provided to handle the text which should be translated.</p>
<dl> 
<dt>translate($$$)</dt> 
<dd>Mandatory arguments:</dd>
</dl> <ul> <li>A string to translate</li> <li>The reference of this string (i.e. position in inputfile)</li> <li>The type of this string (i.e. the textual description of its structural role; used in <b>Locale::Po4a::Po::gettextization()</b>; see also <b><a href="/docs/linux/man/7-po4a/">po4a</a></b>(7), section <b>Gettextization: how does it work?</b>)</li>
</ul> <p>This function can also take some extra arguments. They must be organized as a hash. For example:</p>

<pre>  $self-&gt;translate(&quot;string&quot;,&quot;ref&quot;,&quot;type&quot;,
                   'wrap' =&gt; 1);
</pre>
<dl> 
<dt><b>wrap</b></dt> 
<dd>boolean indicating whether we can consider that whitespaces in string are not important. If yes, the function canonizes the string before looking for a translation or extracting it, and wraps the translation.</dd> 
<dt><b>wrapcol</b></dt> 
<dd>the column at which we should wrap (default: the value of <b>wrapcol</b> specified during creation of the TransTractor or 76). <p>The negative value will be substracted from the default.</p> </dd> 
<dt><b>comment</b></dt> 
<dd>an extra comment to add to the entry.</dd>
</dl> <p>Actions:</p>
<ul> <li>Pushes the string, reference and type to po_out.</li> <li>Returns the translation of the string (as found in po_in) so that the parser can build the doc_out.</li> <li>Handles the charsets to recode the strings before sending them to po_out and before returning the translations.</li>
</ul>  <h3>Misc functions</h3>
<dl> 
<dt><b>verbose()</b></dt> 
<dd>Returns if the verbose option was passed during the creation of the TransTractor.</dd> 
<dt><b>debug()</b></dt> 
<dd>Returns if the debug option was passed during the creation of the TransTractor.</dd> 
<dt><b>get_in_charset()</b></dt> 
<dd>This function return the charset that was provided as master charset</dd> 
<dt><b>get_out_charset()</b></dt> 
<dd>This function will return the charset that should be used in the output document (usually useful to substitute the input document's detected charset where it has been found). <p>It will use the output charset specified in the command line. If it wasn't specified, it will use the input PO's charset, and if the input PO has the default &quot;CHARSET&quot;, it will return the input document's charset, so that no encoding is performed.</p> </dd>
</dl> <h2>FUTURE DIRECTIONS</h2>
<p>One shortcoming of the current TransTractor is that it can't handle translated document containing all languages, like debconf templates, or .desktop files.</p>
<p>To address this problem, the only interface changes needed are:</p>
<ul> <li>take a hash as po_in_name (a list per language)</li> <li>add an argument to translate to indicate the target language</li> <li>make a pushline_all function, which would make pushline of its content for all languages, using a map-like syntax:  <pre>    $self-&gt;pushline_all({ &quot;Description[&quot;.$langcode.&quot;]=&quot;.
                          $self-&gt;translate($line,$ref,$langcode)
                        });
    </pre> </li>
</ul>
<p>Will see if it's enough ;)</p> <h2>AUTHORS</h2>
<pre> Denis Barbier &lt;barbier@linuxfr.org&gt;
 Martin Quinson (mquinson#debian.org)
 Jordi Vilalta &lt;jvprat@gmail.com&gt;
</pre>
