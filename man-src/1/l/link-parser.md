---

title: "link-parser(1)"
name: "link-parser"
section: "1"
letter: "l"
url: "/docs/linux/man/1-link-parser/"
description: "link-parser – parse natural language sentences using Link Grammar"
---

<p>link-parser – parse natural language sentences using Link Grammar</p> <h2>SYNOPSIS</h2>
<p>link-parser --help link-parser --version</p><pre><code>link-parser [language|dict_location] [--quiet] [-&lt;special_"!"_command&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><b>link-parser</b> is the command-line wrapper to the link-grammar natural language parsing library. This library will parse sentences written in English, Russian and other languages, generating linkage trees showing relationships between the subject, the verb, and various adjectives, adverbs, etc. in the sentence.</p> <h2>EXAMPLE</h2>
<pre><b>link-parser</b>
</pre>
<p>Starts the parser interactive shell. Enter any sentence to parse:</p>

<pre>linkparser&gt; <b>Reading a man page is informative.</b>
Found 18 linkages (18 had no P.P. violations)
        Linkage 1, cost vector = (UNUSED=0 DIS= 0.00 LEN=16)
    +------------------------Xp------------------------+
    +---------------&gt;WV--------------&gt;+                |
    |         +----------Ss*g---------+                |
    |         +--------Os-------+     |                |
    |         |     +---Ds**x---+     |                |
    +---&gt;Wd---+     +-PHc+---A--+     +---Pa---+       |
    |         |     |    |      |     |        |       |
LEFT-WALL reading.g a man.ij page.n is.v informative.a .
</pre> <h2>BACKGROUND</h2>
<p>The <b>link-parser</b> command-line tool is useful for general exploration and use, although it is presumed that, for the parsing of large quantities of text, developers will create a custom application, making use of the link-grammar library. Several such applications are described on the Link Grammar web page (see SEE ALSO below).</p>
<p>The theory of Link Grammar is explained in many academic papers. In the first of these, Daniel Sleator and Davy Temperley, &quot;Parsing English with a Link Grammar&quot; (1991), the authors defined a new formal grammatical system called a &quot;link grammar&quot;. A sequence of words is in the language of a link grammar if there is a way to draw &quot;links&quot; between words in such a way that the local requirements of each word are satisfied, the links do not cross, and the words form a consistent connected graph. The authors encoded English grammar into such a system, and wrote <b>link-parser</b> to parse English using this grammar.</p>
<p>The engine that performs the parsing is separate from the dictionaries describing a language. Currently, the most fully developed, complete dictionaries are for the English and Russian languages, although experimental, incomplete dictionaries exist for German and eight other languages.</p>
 <h2>OVERVIEW</h2>
<p><b>link-parser</b>, when invoked manually, starts an interactive shell, taking control of the terminal. Any lines beginning with an exclamation mark are assumed to be a &quot;special command&quot;; these are described below. The command <b>!help</b> will provide more info; the command <b>!variables</b> will print all of the special commands. These are also called &quot;variables&quot;, as almost all commands have a value associated with them: the command typically enable or disable some function, or they alter some multi-valued setting.</p>
<p>All other input is treated as a single, English-language sentence; it is parsed, and the result of the parse is printed. The variables control what is printed: By default, an ASCII-graphics linkage is printed, although post-script output is also possible. The printing of the constituent tree can also be enabled. Other output controls include the printing of disjuncts and complete link data.</p>
<p>In order to analyze sentences, <b>link-parser</b> depends on a link-grammar dictionary. This contains lists of words and associated metadata about their grammatical properties. An English language dictionary is provided by default. If other language dictionaries are installed in the default search locations, these may be explicitly specified by means of a 2-letter ISO language code: so, for example:</p>
 <pre><b>link-parser de</b>
</pre> <p>will start the parser shell with the German dictionary.</p>
<p>Alternately, the dictionary location can be specified explicitly with either an absolute or a relative file path; so, for example:</p>
 <pre><b>link-parser /usr/share/link-grammar/en</b>
</pre> <p>will run <b>link-parser</b> using the English dictionary located in the typical install directory.</p>
<p><b>link-parser</b> can also be used in a non-interactive mode (&quot;batch mode&quot;) via the <b>-batch</b> option (a special command, see below): So, for example:</p>
 <pre><b>cat thesis.txt | link-parser -batch</b>
</pre> <p>will read lines from the file <b>thesis.txt</b>, processing each one as a complete sentence. For sentences that don't have a full parse, it will print <br/> <b>+++++ error N</b> <br/> (<b>N</b> is a number) to the standard output.</p>
<p>Alternately, an input file may be specified with the <b>!file</b> <i>filename</i> special command, described below.</p>
<p>Note that using &quot;batch mode&quot; disables the usual ASCII-graphics linkage printing. The input sentences also don't appear by default on stdout. These features may be re-enabled via special commands; special commands may be interspersed with the input.</p>
<p>Instead of specifying <b>-batch</b> in the command-line, <b>!batch</b> can be specified in the said input file.</p>
<p>For more details, use <b>!help batch</b> in <b>link-parser</b>'s interactive shell.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Print usage and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Print program version and configuration details, and exit.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Suppress the version messages on startup.  </dd>
</dl> <h3>Special ! commands</h3>
<p>The special &quot;!&quot; commands can be specified as command-line options in the command-line, or within the interactive shell itself by prefixing them with &quot;!&quot; on line start. The full option name does not need to be used; only enough letters to make the option unique must be specified.</p>
<p>When specifying as a command-line option, a special command is proceeded by &quot;-&quot; instead of &quot;!&quot;.</p>
<p>Boolean variables may be toggled simply by giving the <b>!</b><i>varname</i>, for example, <b>!batch</b>. Setting other variables require using an equals sign: <i>!varname=value</i>, for example, <b>!width=100</b>.</p>
<p>The <b>!help</b> command prints general help. When issued from the interactive shell, it can get an argument, usually a special command. The <b>!variables</b> command prints all of the current variable settings. The <b>!file</b> command reads input from its argument file. The <b>!file</b> command is <i>not</i> a variable; it cannot be set. It can be used repeatedly.</p>
<p>The <b>!exit</b> command instructs <b>link-parser</b> to exit.</p>
<p>The exclamation mark &quot;!&quot; is also a special command by itself, used to inspect the dictionary entry for any given word (optionally terminated by a subscript). Thus two exclamation marks are needed before such a word when doing so from the interactive shell. The wildcard character &quot;*&quot; can be specified as the last character of the word in order to find multiple matches.</p>
<p>Default values of the special commands below are shown in parenthesis. Most of them are the default ones of the link-grammar library. <br/> Boolean default values are shown as <b>on</b> (1) or <b>off</b> (0).</p>

<dl> 
<dt><b>!bad</b> (off)</dt> 
<dd>Enable display of bad linkages.</dd> 
<dt><b>!batch</b> (off)</dt> 
<dd>Enable batch mode.</dd> 
<dt><b>!constituents</b> (0)</dt> 
<dd>Generate constituent output. Its value may be:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Disabled</dd> 
<dt>1</dt> 
<dd>Treebank-style constituent tree</dd> 
<dt>2</dt> 
<dd>Flat, bracketed tree [A like [B this B] A]</dd> 
<dt>3</dt> 
<dd>Flat, treebank-style tree (A like (B this))</dd>
</dl> <dl> 
<dt><b>!cost-max</b> (2.7)</dt> 
<dd>Largest cost to be considered.</dd> 
<dt><b>!dialect</b> (no value)</dt> 
<dd>Use the specified (comma-separated) names. <br/> They modify the disjunct cost of dictionary words whose expressions contain symbolic cost specifications.</dd> 
<dt><b>!disjuncts</b> (off)</dt> 
<dd>Display of disjuncts used.</dd> 
<dt><b>!echo</b> (off)</dt> 
<dd>Echo input sentence.</dd> 
<dt><b>!graphics</b> (on)</dt> 
<dd>Enable graphical display of linkage. For each linkage, the sentence is printed along with a graphical representation of its linkage above it.</dd>
</dl>

<p>The following notations are used for words in the sentence:</p><dl> 
<dt>[word]</dt> 
<dd>A word with no linkage.</dd> 
<dt>word[?].x</dt> 
<dd>An unknown word whose POS category x has been found by the parser.</dd> 
<dt>word[!]</dt> 
<dd>An unknown word whose link-grammar dictionary entry has been assigned by a RegEx. (Use !morphology=1 to see the said dictionary entry.)</dd> 
<dt>word[~]</dt> 
<dd>There was an unknown word in this position, and it has got replaced, using a spell guess with this word, that is found in the link-grammar dictionary.</dd> 
<dt>word[&amp;]</dt> 
<dd>This word is a part of an unknown word which has been found to consist of two or more words that are in the link-grammar dictionary.</dd> 
<dt>word.POS</dt> 
<dd>This word found in the dictionary as word.POS.</dd> 
<dt>word.#CORRECTION</dt> 
<dd>This word is probably a typo - got linked as an alternative word CORRECTION.</dd>
</dl>
<p>For dictionaries that support morphology (enable with !morphology=1):</p>
<dl> 
<dt>word=</dt> 
<dd>A prefix morpheme</dd> 
<dt>=word</dt> 
<dd>A suffix morpheme</dd> 
<dt>word.=</dt> 
<dd>A stem</dd>
</dl> <dl> 
<dt><b>!islands-ok</b> (on)</dt> 
<dd>Use null-linked islands.</dd> 
<dt><b>!limit</b> (1000)</dt> 
<dd>Limit the maximum linkages processed.</dd> 
<dt><b>!links</b> (off)</dt> 
<dd>Enable display of complete link data.</dd> 
<dt><b>!null</b> (on)</dt> 
<dd>Allow null links.</dd> 
<dt><b>!morphology</b> (off)</dt> 
<dd>Display word morphology. When a word matches a RegEx, show the matching dictionary entry.</dd> 
<dt><b>!panic</b> (on)</dt> 
<dd>Use &quot;panic mode&quot; if a parse cannot be quickly found. <br/> The command <b>!panic_variables</b> prints the special variables that are used only in &quot;panic mode&quot;.</dd> 
<dt><b>!postscript</b> (off)</dt> 
<dd>Generate postscript output.</dd> 
<dt><b>!short</b> (16)</dt> 
<dd>Maximum length of short links.</dd> 
<dt><b>!spell</b> (7)</dt> 
<dd>If zero, no spell and run-on corrections of unknown words are performed. <br/> Else, use up to this many spell-guesses per unknown word. In that case, the number of run-on corrections (word split) of unknown words is not limited.</dd> 
<dt><b>!timeout</b> (30)</dt> 
<dd>Abort parsing after this many seconds.</dd> 
<dt><b>!use-sat</b> (off)</dt> 
<dd>Use Boolean SAT-based parser.</dd> 
<dt><b>!verbosity</b> (1)</dt> 
<dd>Level of detail in output. Some useful values:</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>No prompt, minimal library messages</dd> 
<dt>1</dt> 
<dd>Normal verbosity</dd> 
<dt>2</dt> 
<dd>Show times of the parsing steps</dd> 
<dt>3</dt> 
<dd>Display some more information messages</dd> 
<dt>4</dt> 
<dd>Display data file search and locale setup</dd> 
<dt>5-9</dt> 
<dd>Tokenizer and parser debugging</dd> 
<dt>10-19</dt> 
<dd>Dictionary debugging</dd> 
<dt>101</dt> 
<dd>Print all the dictionary connectors, along with their length limit</dd>
</dl> 
<dl> 
<dt><b>!walls</b> (off)</dt> 
<dd>Display wall words.</dd> 
<dt><b>!width</b> (16381)(*)</dt> 
<dd>The width of the display. <br/> * When writing to a terminal, this value is set from its width.</dd> 
<dt><b>!wordgraph</b> (0)</dt> 
<dd>Display the wordgraph (word-split graph).</dd>
</dl> <dl> 
<dt>0</dt> 
<dd>Disabled</dd> 
<dt>1</dt> 
<dd>Default display</dd> 
<dt>2</dt> 
<dd>Display parent tokens as subgraphs</dd> 
<dt>3</dt> 
<dd>Use esoteric display flags as set by !test=wg:FLAGS</dd>
</dl>  <h2>FILES</h2>
<p>The following files are per-language, when <i>LL</i> is the 2-letter ISO language code.</p>
<dl> 
<dt><i>LL</i>/4.0.dict</dt> 
<dd>The Link Grammar dictionary.</dd> 
<dt><i>LL</i>/4.0.affix</dt> 
<dd>Values of entities used in tokenization.</dd> 
<dt><i>LL</i>/4.0.regex</dt> 
<dd>Regular expressions (see <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7)) that are used to match tokens not found in the dictionary.</dd> 
<dt><i>LL</i>/4.0.dialect</dt> 
<dd>Dialect component definitions.</dd> 
<dt><i>LL</i>/4.0.knowledge</dt> 
<dd>Post-processing definitions.</dd> 
<dt><i>LL</i>/4.0.constituent-knowledge</dt> 
<dd>Definitions for producing a constituent tree.</dd> 
<dt>command-help-<i>LL</i>.txt<i> <b>or</b></i><b> command-help-</b><i><b>LL-CC</b></i><b>.txt</b></dt> 
<dd>Help text for the <b>!help</b> <i>topic</i> special &quot;!&quot; command. If several such files are provided, the desired one can be selected by e.g. the LANGUAGE environment variable if it is set to <i>LL</i> or <i>LL-CC</i> (default is <b>en</b>). Currently only <b>command-help-en.txt</b> is provided.  </dd> 
<dt>The directory search order for these files is:</dt> 
<dd>• <i>./</i> <br/> • <i>data/</i> <br/> • <i>../</i> <br/> • <i>../data/</i> <br/> •  A custom data directory, as set by the API call <b>dictionary_set_data_dir()</b>. <br/> •  Installation-depended system data directory (*) <p>* This location is displayed as DICTIONARY_DIR when the <b>--version</b> argument is provided to <b>link-parser</b> on the command line. On windows it may be relative to the location of the link-grammar library DLL; in that case the actual location is displayed as &quot;System data directory&quot; when <b>link-parser</b> is invoked with -verbosity=4.</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p>The <b>link-generator</b> command can be used to generate random sentences from a given dictionary.</p>
<p>Information on the link-grammar shared-library API and the link types used in the parse is available at the <a href="https://opencog.github.io/link-grammar-website/">Link Grammar website</a>.</p>
<p>Peer-reviewed papers explaining Link Grammar can be found at <a href="http://www.link.cs.cmu.edu/link/papers">original CMU site</a>.</p>
<p>The source code of <b>link-parser</b> and the link-grammar library is located at <a href="https://github.com/opencog/link-grammar">GitHub</a>.</p>
<p>The mailing list for Link Grammar discussion is at <a href="http://groups.google.com/group/link-grammar?hl=en">link-grammar Google group</a>.</p> <h2>AUTHOR</h2>
<p><b>link-parser</b> and the link-grammar library were written by Daniel Sleator &lt;sleator@cs.cmu.edu&gt;, Davy Temperley &lt;dtemp@theory.esm.rochester.edu&gt;, and John Lafferty &lt;lafferty@cs.cmu.edu&gt;</p>
<p>This manual page was written by Ken Bloom &lt;kbloom@gmail.com&gt; for the Debian project and updated by Linas Vepstas &lt;linasvepstas@gmail.com&gt;.</p>
