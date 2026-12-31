---

title: "tidy(1)"
name: "tidy"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tidy/"
description: "tidy – check, correct, and pretty-print HTML(5) files"
---

<p><b>tidy</b> - check, correct, and pretty-print HTML(5) files</p> <h2>SYNOPSIS</h2>
<pre><code>tidy [options] [file ...] [options] [file ...] ...</code></pre><h2>DESCRIPTION</h2>
<p>Tidy reads HTML, XHTML, and XML files and writes cleaned-up markup. For HTML variants, it detects, reports, and corrects many common coding errors and strives to produce visually equivalent markup that is both conformant to the HTML specifications and that works in most browsers.</p>
<p>A common use of Tidy is to convert plain HTML to XHTML. For generic XML files, Tidy is limited to correcting basic well-formedness errors and pretty printing.</p>
<p>If no input file is specified, Tidy reads the standard input. If no output file is specified, Tidy writes the tidied markup to the standard output. If no error file is specified, Tidy writes messages to the standard error.</p> <h2>OPTIONS</h2>
<p>Tidy supports two different kinds of options. Purely <i>command-line</i> options, starting with a single dash '<b>-</b>', can only be used on the command-line, not in configuration files. They are listed in the first part of this section. <i>Configuration</i> options, on the other hand, can either be passed on the command line, starting with two dashes <b>--</b>, or specified in a configuration file, using the option name, followed by a colon <b>:</b>, plus the value, without the starting dashes. They are listed in the second part of this section, with a sample config file.</p>
<p>For <i>command-line</i> options that expect a numerical argument, a default is assumed if no meaningful value can be found. On the other hand, <i>configuration</i> options cannot be used without a value; a <i>configuration</i> option without a value is simply discarded and reported as an error.</p>
<p>Using a <i>command-line</i> option is sometimes equivalent to setting the value of a <i>configuration</i> option. The equivalent option and value are shown in parentheses in the list below, as they would appear in a configuration file. For example, <b>-quiet, -q</b> (<i>quiet: yes</i>) means that using the <i>command-line</i> option <b>-quiet</b> or <b>-q</b> is equivalent to setting the <i>configuration</i> option <i>quiet</i> to <i>yes</i>.</p>
<p>Single-letter <i>command-line</i> options without an associated value can be combined; for example '<b>-i</b>', '<b>-m</b>' and '<b>-u</b>' may be combined as '<b>-imu</b>'.</p> <h3>File manipulation</h3>
<dl> 
<dt><b>-output &lt;file&gt;</b>, <b>-o &lt;file&gt;</b> (<i>output-file: &lt;file&gt;</i>)</dt> 
<dd>write output to the specified &lt;file&gt;</dd> 
<dt><b>-config &lt;file&gt;</b></dt> 
<dd>set configuration options from the specified &lt;file&gt;</dd> 
<dt><b>-file &lt;file&gt;</b>, <b>-f &lt;file&gt;</b> (<i>error-file: &lt;file&gt;</i>)</dt> 
<dd>write errors and warnings to the specified &lt;file&gt;</dd> 
<dt><b>-modify</b>, <b>-m</b> (<i>write-back: yes</i>)</dt> 
<dd>modify the original input files</dd>
</dl> <h3>Processing directives</h3>
<dl> 
<dt><b>-indent</b>, <b>-i</b> (<i>indent: auto</i>)</dt> 
<dd>indent element content</dd> 
<dt><b>-wrap &lt;column&gt;</b>, <b>-w &lt;column&gt;</b> (<i>wrap: &lt;column&gt;</i>)</dt> 
<dd>wrap text at the specified &lt;column&gt;. 0 is assumed if &lt;column&gt; is missing. When this option is omitted, the default of the configuration option 'wrap' applies.</dd> 
<dt><b>-upper</b>, <b>-u</b> (<i>uppercase-tags: yes</i>)</dt> 
<dd>force tags to upper case</dd> 
<dt><b>-clean</b>, <b>-c</b> (<i>clean: yes</i>)</dt> 
<dd>replace FONT, NOBR and CENTER tags with CSS</dd> 
<dt><b>-bare</b>, <b>-b</b> (<i>bare: yes</i>)</dt> 
<dd>strip out smart quotes and em dashes, etc.</dd> 
<dt><b>-gdoc</b>, <b>-g</b> (<i>gdoc: yes</i>)</dt> 
<dd>produce clean version of html exported by Google Docs</dd> 
<dt><b>-numeric</b>, <b>-n</b> (<i>numeric-entities: yes</i>)</dt> 
<dd>output numeric rather than named entities</dd> 
<dt><b>-errors</b>, <b>-e</b> (<i>markup: no</i>)</dt> 
<dd>show only errors and warnings</dd> 
<dt><b>-quiet</b>, <b>-q</b> (<i>quiet: yes</i>)</dt> 
<dd>suppress nonessential output</dd> 
<dt><b>-omit</b> (<i>omit-optional-tags: yes</i>)</dt> 
<dd>omit optional start tags and end tags</dd> 
<dt><b>-xml</b> (<i>input-xml: yes</i>)</dt> 
<dd>specify the input is well formed XML</dd> 
<dt><b>-asxml</b>, <b>-asxhtml</b> (<i>output-xhtml: yes</i>)</dt> 
<dd>convert HTML to well formed XHTML</dd> 
<dt><b>-ashtml</b> (<i>output-html: yes</i>)</dt> 
<dd>force XHTML to well formed HTML</dd> 
<dt><b>-access &lt;level&gt;</b> (<i>accessibility-check: &lt;level&gt;</i>)</dt> 
<dd>do additional accessibility checks (&lt;level&gt; = 0, 1, 2, 3). 0 is assumed if &lt;level&gt; is missing.</dd>
</dl> <h3>Character encodings</h3>
<dl> 
<dt><b>-raw</b></dt> 
<dd>output values above 127 without conversion to entities</dd> 
<dt><b>-ascii</b></dt> 
<dd>use ISO-8859-1 for input, US-ASCII for output</dd> 
<dt><b>-latin0</b></dt> 
<dd>use ISO-8859-15 for input, US-ASCII for output</dd> 
<dt><b>-latin1</b></dt> 
<dd>use ISO-8859-1 for both input and output</dd> 
<dt><b>-iso2022</b></dt> 
<dd>use ISO-2022 for both input and output</dd> 
<dt><b>-utf8</b></dt> 
<dd>use UTF-8 for both input and output</dd> 
<dt><b>-mac</b></dt> 
<dd>use MacRoman for input, US-ASCII for output</dd> 
<dt><b>-win1252</b></dt> 
<dd>use Windows-1252 for input, US-ASCII for output</dd> 
<dt><b>-ibm858</b></dt> 
<dd>use IBM-858 (CP850+Euro) for input, US-ASCII for output</dd> 
<dt><b>-utf16le</b></dt> 
<dd>use UTF-16LE for both input and output</dd> 
<dt><b>-utf16be</b></dt> 
<dd>use UTF-16BE for both input and output</dd> 
<dt><b>-utf16</b></dt> 
<dd>use UTF-16 for both input and output</dd> 
<dt><b>-big5</b></dt> 
<dd>use Big5 for both input and output</dd> 
<dt><b>-shiftjis</b></dt> 
<dd>use Shift_JIS for both input and output</dd>
</dl> <h3>Miscellaneous</h3>
<dl> 
<dt><b>-version</b>, <b>-v</b></dt> 
<dd>show the version of Tidy</dd> 
<dt><b>-help</b>, <b>-h</b>, <b>-?</b></dt> 
<dd>list the command line options</dd> 
<dt><b>-help-config</b></dt> 
<dd>list all configuration options</dd> 
<dt><b>-help-env</b></dt> 
<dd>show information about the environment and runtime configuration</dd> 
<dt><b>-show-config</b></dt> 
<dd>list the current configuration settings</dd> 
<dt><b>-export-config</b></dt> 
<dd>list the current configuration settings, suitable for a config file</dd> 
<dt><b>-export-default-config</b></dt> 
<dd>list the default configuration settings, suitable for a config file</dd> 
<dt><b>-help-option &lt;option&gt;</b></dt> 
<dd>show a description of the &lt;option&gt;</dd> 
<dt><b>-language &lt;lang&gt;</b> (<i>language: &lt;lang&gt;</i>)</dt> 
<dd>set Tidy's output language to &lt;lang&gt;. Specify '-language help' for more help. Use before output-causing arguments to ensure the language takes effect, e.g.,`tidy -lang es -lang help`.</dd>
</dl> <h3>XML</h3>
<dl> 
<dt><b>-xml-help</b></dt> 
<dd>list the command line options in XML format</dd> 
<dt><b>-xml-config</b></dt> 
<dd>list all configuration options in XML format</dd> 
<dt><b>-xml-strings</b></dt> 
<dd>output all of Tidy's strings in XML format</dd> 
<dt><b>-xml-error-strings</b></dt> 
<dd>output error constants and strings in XML format</dd> 
<dt><b>-xml-options-strings</b></dt> 
<dd>output option descriptions in XML format</dd>
</dl> <h3>Configuration Options General</h3>
<p><i>Configuration</i> options can be specified by preceding each option with <b>--</b> at the command line, followed by its desired value, OR by placing the options and values in a configuration file, and telling tidy to read that file with the <b>-config</b> option:</p>
<p> <br/> <b>tidy --</b><i>option1 </i>value1 <b>--</b><i>option2 </i>value2 ... <br/> <b>tidy -config </b><i>config-file </i> ...</p>
<p><i>Configuration</i> options can be conveniently grouped in a single config file. A Tidy configuration file is simply a text file, where each option is listed on a separate line in the form</p>
<p> <br/> <i>option1</i>: <i>value1</i> <br/> <i>option2</i>: <i>value2</i> <br/> etc.</p>
<p>The permissible values for a given option depend on the option's Type. There are five Types: <i>Boolean</i>, <i>AutoBool</i>, <i>DocType</i>, <i>Enum</i>, and <i>String</i>. <i>Boolean</i> Types allow any of <b>yes/no, y/n, true/false, t/f, 1/0</b>. <i>AutoBool</i>s allow <b>auto</b> in addition to the values allowed by <i>Booleans</i>. <i>Integer</i> Types take non-negative integers. <i>String</i> Types generally have no defaults, and you should provide them in non-quoted form (unless you wish the output to contain the literal quotes).</p>
<p><i>Enum</i>, <i>Encoding</i>, and <i>DocType</i> Types have a fixed repertoire of items, which are listed in the <i>Supported values</i> sections below.</p>
<p>You only need to provide options and values for those whose defaults you wish to override, although you may wish to include some already-defaulted options and values for the sake of documentation and explicitness.</p>
<p>Here is a sample config file, with at least one example of each of the five Types:</p>
<p> <br/> <i>// sample Tidy configuration options</i> <br/> <i> output-xhtml: yes</i> <br/> <i> add-xml-decl: no</i> <br/> <i> doctype: strict</i> <br/> <i> char-encoding: ascii</i> <br/> <i> indent: auto</i> <br/> <i> wrap: 76</i> <br/> <i> repeated-attributes: keep-last</i> <br/> <i> error-file: errs.txt</i> <i></i></p>
<p>Below is a summary and brief description of each of the options. They are listed alphabetically within each category.</p> <h3>Document Display options</h3>
<dl> 
<dt><b>--gnu-emacs</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies that Tidy should change the format for reporting errors and warnings to a format that is more easily parsed by GNU Emacs or some other program. It changes them from the default <p> <br/> line &lt;line number&gt; column &lt;column number&gt; - (Error|Warning): &lt;message&gt;</p> <p>to a form which includes the input filename:</p> <p> <br/> &lt;filename&gt;:&lt;line number&gt;:&lt;column number&gt;: (Error|Warning): &lt;message&gt;</p> <p>See also: <b>--show-filename</b></p> </dd> 
<dt><b>--markup</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should generate a pretty printed version of the markup. Note that Tidy won't generate a pretty printed version if it finds significant errors (see <i>force-output</i>).</dd> 
<dt><b>--mute</b> <i>String</i></dt> 
<dd>Use this option to prevent Tidy from displaying certain types of report output, for example, for conditions that you wish to ignore. <p>This option takes a list of one or more keys indicating the message type to mute. You can discover these message keys by using the <i>mute-id</i> configuration option and examining Tidy's output.</p> <p>See also: <b>--mute-id</b></p> </dd> 
<dt><b>--mute-id</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option indicates whether or not Tidy should display message ID's with each of its error reports. This could be useful if you wanted to use the <i>mute</i> configuration option in order to filter out certain report messages. <p>See also: <b>--mute</b></p> </dd> 
<dt><b>--quiet</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>When enabled, this option limits Tidy's non-document output to report only document warnings and errors.</dd> 
<dt><b>--show-body-only</b> <i>Enum</i> (<b>no</b> if unset)</dt> 
<dd>Supported values: <b>no, yes, auto</b> <p>This option specifies if Tidy should print only the contents of the body tag as an HTML fragment.</p> <p>If set to <b>auto</b>, this is performed only if the body tag has been inferred.</p> <p>Useful for incorporating existing whole pages as a portion of another page.</p> <p>This option has no effect if XML output is requested.</p> </dd> 
<dt><b>--show-errors</b> <i>Integer</i> (<b>6</b> if unset)</dt> 
<dd>This option specifies the number Tidy uses to determine if further errors should be shown. If set to <b>0</b>, then no errors are shown.</dd> 
<dt><b>--show-filename</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should show the filename in messages. eg: <p> <br/> tidy -q -e --show-filename yes index.html</p> <p> <br/> index.html: line 43 column 3 - Warning: replacing invalid UTF-8 bytes (char. code U+00A9)</p> <p>See also: <b>--gnu-emacs</b></p> </dd> 
<dt><b>--show-info</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should display info-level messages.</dd> 
<dt><b>--show-warnings</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should suppress warnings. This can be useful when a few errors are hidden in a flurry of warnings.</dd>
</dl> <h3>Document In and Out options</h3>
<dl> 
<dt><b>--add-meta-charset</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option, when enabled, adds a <i>&lt;meta&gt;</i> element and sets the <i>charset</i> attribute to the encoding of the document. Set this option to <b>yes</b> to enable it.</dd> 
<dt><b>--add-xml-decl</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should add the XML declaration when outputting XML or XHTML. <p>Note that if the input already includes an <i>&lt;?xml ... ?&gt;</i> declaration then this option will be ignored.</p> <p>If the encoding for the output is different from <b>ascii</b>, one of the <b>utf*</b> encodings, or <b>raw</b>, then the declaration is always added as required by the XML standard.</p> <p>See also: <b>--char-encoding</b>, <b>--output-encoding</b></p> </dd> 
<dt><b>--add-xml-space</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should add <i>xml:space=&quot;preserve&quot;</i> to elements such as <i>&lt;pre&gt;</i>, <i>&lt;style&gt;</i> and <i>&lt;script&gt;</i> when generating XML. <p>This is needed if the whitespace in such elements is to be parsed appropriately without having access to the DTD.</p> </dd> 
<dt><b>--doctype</b> <i>String</i> (<b>auto</b> if unset)</dt> 
<dd>This option specifies the DOCTYPE declaration generated by Tidy. <p>If set to <b>omit</b> the output won't contain a DOCTYPE declaration. Note this this also implies <i>numeric-entities</i> is set to <b>yes</b>.</p> <p>If set to <b>html5</b> the DOCTYPE is set to <i>&lt;!DOCTYPE html&gt;</i>.</p> <p>If set to <b>auto</b> (the default) Tidy will use an educated guess based upon the contents of the document. Note that selecting this option will <i>not</i> change the current document's DOCTYPE on output.</p> <p>If set to <b>strict</b>, Tidy will set the DOCTYPE to the HTML4 or XHTML1 strict DTD.</p> <p>If set to <b>loose</b>, the DOCTYPE is set to the HTML4 or XHTML1 loose (transitional) DTD.</p> <p>Alternatively, you can supply a string for the formal public identifier (FPI).</p> <p>For example:</p> <p><i>doctype: &quot;-//ACME//DTD HTML 3.14159//EN&quot;</i></p> <p>If you specify the FPI for an XHTML document, Tidy will set the system identifier to an empty string. For an HTML document, Tidy adds a system identifier only if one was already present in order to preserve the processing mode of some browsers. Tidy leaves the DOCTYPE for generic XML documents unchanged.</p> <p>This option does not offer a validation of document conformance.</p> </dd> 
<dt><b>--input-xml</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should use the XML parser rather than the error correcting HTML parser.</dd> 
<dt><b>--output-html</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should generate pretty printed output, writing it as HTML.</dd> 
<dt><b>--output-xhtml</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should generate pretty printed output, writing it as extensible HTML. <p>This option causes Tidy to set the DOCTYPE and default namespace as appropriate to XHTML, and will use the corrected value in output regardless of other sources.</p> <p>For XHTML, entities can be written as named or numeric entities according to the setting of <i>numeric-entities</i>.</p> <p>The original case of tags and attributes will be preserved, regardless of other options.</p> </dd> 
<dt><b>--output-xml</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should pretty print output, writing it as well-formed XML. <p>Any entities not defined in XML 1.0 will be written as numeric entities to allow them to be parsed by an XML parser.</p> <p>The original case of tags and attributes will be preserved, regardless of other options.</p> </dd>
</dl> <h3>File Input-Output options</h3>
<dl> 
<dt><b>--error-file</b> <i>String</i></dt> 
<dd>This option specifies the error file Tidy uses for errors and warnings. Normally errors and warnings are output to <i>stderr</i>. <p>See also: <b>--output-file</b></p> </dd> 
<dt><b>--keep-time</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should keep the original modification time of files that Tidy modifies in place. <p>Setting the option to <b>yes</b> allows you to tidy files without changing the file modification date, which may be useful with certain tools that use the modification date for things such as automatic server deployment.</p> <p>Note this feature is not supported on some platforms.</p> </dd> 
<dt><b>--output-file</b> <i>String</i></dt> 
<dd>This option specifies the output file Tidy uses for markup. Normally markup is written to <i>stdout</i>. <p>See also: <b>--error-file</b></p> </dd> 
<dt><b>--write-back</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should write back the tidied markup to the same file it read from. <p>You are advised to keep copies of important files before tidying them, as on rare occasions the result may not be what you expect.</p> </dd>
</dl> <h3>Diagnostics options</h3>
<dl> 
<dt><b>--accessibility-check</b> <i>Enum</i> (<b>0 (Tidy Classic)</b> if unset)</dt> 
<dd>Supported values: <b>0 (Tidy Classic), 1 (Priority 1 Checks), 2 (Priority 2 Checks), 3 (Priority 3 Checks)</b> <p>This option specifies what level of accessibility checking, if any, that Tidy should perform.</p> <p>Level <b>0 (Tidy Classic)</b> performs no additional accessibility checking.</p> <p>Level <b>1 (Priority 1 Checks)</b> performs the Priority Level 1 checks.</p> <p>Level <b>2 (Priority 2 Checks)</b> performs the Priority Level 1 and 2 checks.</p> <p>Level <b>3 (Priority 3 Checks)</b> performs the Priority Level 1, 2, and 3 checks.</p> <p>For more information on Tidy's accessibility checking, including the specific checks that are made for each Priority Level, please visit Tidy's Accessibility Page at <i>http://www.html-tidy.org/accessibility/</i>.</p> </dd> 
<dt><b>--force-output</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should produce output even if errors are encountered. <p>Use this option with care; if Tidy reports an error, this means Tidy was not able to (or is not sure how to) fix the error, so the resulting output may not reflect your intention.</p> </dd> 
<dt><b>--show-meta-change</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option enables a message whenever Tidy changes the <i>content</i> attribute of a meta charset declaration to match the encoding of the document. Set this option to <b>yes</b> to enable it.</dd> 
<dt><b>--warn-proprietary-attributes</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should warn on proprietary attributes.</dd>
</dl> <h3>Encoding options</h3>
<dl> 
<dt><b>--char-encoding</b> <i>Encoding</i> (<b>utf8</b> if unset)</dt> 
<dd>Supported values: <b>raw, ascii, latin0, latin1, utf8, iso2022, mac, win1252, ibm858, utf16le, utf16be, utf16, big5, shiftjis</b> <p>This option specifies the character encoding Tidy uses for input, and when set, automatically chooses an appropriate character encoding to be used for output. The output encoding Tidy chooses may be different from the input encoding.</p> <p>For <b>ascii</b>, <b>latin0</b>, <b>ibm858</b>, <b>mac</b>, and <b>win1252</b> input encodings, the <i>output-encoding</i> option will automatically be set to <b>ascii</b>. You can set <i>output-encoding</i> manually to override this.</p> <p>For other input encodings, the <i>output-encoding</i> option will automatically be set to the the same value.</p> <p>Regardless of the preset value, you can set <i>output-encoding</i> manually to override this.</p> <p>Tidy is not an encoding converter. Although the Latin and UTF encodings can be mixed freely, it is not possible to convert Asian encodings to Latin encodings with Tidy.</p> <p>See also: <b>--input-encoding</b>, <b>--output-encoding</b></p> </dd> 
<dt><b>--input-encoding</b> <i>Encoding</i> (<b>utf8</b> if unset)</dt> 
<dd>Supported values: <b>raw, ascii, latin0, latin1, utf8, iso2022, mac, win1252, ibm858, utf16le, utf16be, utf16, big5, shiftjis</b> <p>This option specifies the character encoding Tidy uses for input. Tidy makes certain assumptions about some of the input encodings.</p> <p>For <b>ascii</b>, Tidy will accept Latin-1 (ISO-8859-1) character values and convert them to entities as necessary.</p> <p>For <b>raw</b>, Tidy will make no assumptions about the character values and will pass them unchanged to output.</p> <p>For <b>mac</b> and <b>win1252</b>, vendor specific characters values will be accepted and converted to entities as necessary.</p> <p>Asian encodings such as <b>iso2022</b> will be handled appropriately assuming the corresponding <i>output-encoding</i> is also specified.</p> <p>Tidy is not an encoding converter. Although the Latin and UTF encodings can be mixed freely, it is not possible to convert Asian encodings to Latin encodings with Tidy.</p> <p>See also: <b>--char-encoding</b></p> </dd> 
<dt><b>--newline</b> <i>Enum</i> (<b>LF</b> if unset)</dt> 
<dd>Supported values: <b>LF, CRLF, CR</b> <p>The default is appropriate to the current platform.</p> <p>Genrally <b>CRLF</b> on PC-DOS, Windows and OS/2; <b>CR</b> on Classic Mac OS; and <b>LF</b> everywhere else (Linux, macOS, and Unix).</p> </dd> 
<dt><b>--output-bom</b> <i>Enum</i> (<b>auto</b> if unset)</dt> 
<dd>Supported values: <b>no, yes, auto</b> <p>This option specifies if Tidy should write a Unicode Byte Order Mark character (BOM; also known as Zero Width No-Break Space; has value of U+FEFF) to the beginning of the output, and only applies to UTF-8 and UTF-16 output encodings.</p> <p>If set to <b>auto</b> this option causes Tidy to write a BOM to the output only if a BOM was present at the beginning of the input.</p> <p>A BOM is always written for XML/XHTML output using UTF-16 output encodings.</p> </dd> 
<dt><b>--output-encoding</b> <i>Encoding</i> (<b>utf8</b> if unset)</dt> 
<dd>Supported values: <b>raw, ascii, latin0, latin1, utf8, iso2022, mac, win1252, ibm858, utf16le, utf16be, utf16, big5, shiftjis</b> <p>This option specifies the character encoding Tidy uses for output. Some of the output encodings affect whether or not some characters are translated to entities, although in all cases, some entities will be written according to other Tidy configuration options.</p> <p>For <b>ascii</b>, <b>mac</b>, and <b>win1252</b> output encodings, entities will be used for all characters with values over 127.</p> <p>For <b>raw</b> output, Tidy will write values above 127 without translating them to entities.</p> <p>Output using <b>latin1</b> will cause Tidy to write character values higher than 255 as entities.</p> <p>The UTF family such as <b>utf8</b> will write output in the respective UTF encoding.</p> <p>Asian output encodings such as <b>iso2022</b> will write output in the specified encoding, assuming a corresponding <i>input-encoding</i> was specified.</p> <p>Tidy is not an encoding converter. Although the Latin and UTF encodings can be mixed freely, it is not possible to convert Asian encodings to Latin encodings with Tidy.</p> <p>See also: <b>--char-encoding</b></p> </dd>
</dl> <h3>Cleanup options</h3>
<dl> 
<dt><b>--bare</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should replace smart quotes and em dashes with ASCII, and output spaces rather than non-breaking spaces, where they exist in the input.</dd> 
<dt><b>--clean</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should perform cleaning of some legacy presentational tags (currently <i>&lt;i&gt;</i>, <i>&lt;b&gt;</i>, <i>&lt;center&gt;</i> when enclosed within appropriate inline tags, and <i>&lt;font&gt;</i>). If set to <b>yes</b>, then the legacy tags will be replaced with CSS <i>&lt;style&gt;</i> tags and structural markup as appropriate.</dd> 
<dt><b>--drop-empty-elements</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should discard empty elements.</dd> 
<dt><b>--drop-empty-paras</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should discard empty paragraphs.</dd> 
<dt><b>--drop-proprietary-attributes</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should strip out proprietary attributes, such as Microsoft data binding attributes. Additionally attributes that aren't permitted in the output version of HTML will be dropped if used with <i>strict-tags-attributes</i>.</dd> 
<dt><b>--gdoc</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should enable specific behavior for cleaning up HTML exported from Google Docs.</dd> 
<dt><b>--logical-emphasis</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should replace any occurrence of <i>&lt;i&gt;</i> with <i>&lt;em&gt;</i> and any occurrence of <i>&lt;b&gt;</i> with <i>&lt;strong&gt;</i>. Any attributes are preserved unchanged. <p>This option can be set independently of the <i>clean</i> option.</p> </dd> 
<dt><b>--merge-divs</b> <i>Enum</i> (<b>auto</b> if unset)</dt> 
<dd>Supported values: <b>no, yes, auto</b> <p>This option can be used to modify the behavior of <i>clean</i> when set to <b>yes</b>.</p> <p>This option specifies if Tidy should merge nested <i>&lt;div&gt;</i> such as <i>&lt;div&gt;&lt;div&gt;...&lt;/div&gt;&lt;/div&gt;</i>.</p> <p>If set to <b>auto</b> the attributes of the inner <i>&lt;div&gt;</i> are moved to the outer one. Nested <i>&lt;div&gt;</i> with <i>id</i> attributes are <i>not</i> merged.</p> <p>If set to <b>yes</b> the attributes of the inner <i>&lt;div&gt;</i> are discarded with the exception of <i>class</i> and <i>style</i>.</p> <p>See also: <b>--clean</b>, <b>--merge-spans</b></p> </dd> 
<dt><b>--merge-spans</b> <i>Enum</i> (<b>auto</b> if unset)</dt> 
<dd>Supported values: <b>no, yes, auto</b> <p>This option can be used to modify the behavior of <i>clean</i> when set to <b>yes</b>.</p> <p>This option specifies if Tidy should merge nested <i>&lt;span&gt;</i> such as <i>&lt;span&gt;&lt;span&gt;...&lt;/span&gt;&lt;/span&gt;</i>.</p> <p>The algorithm is identical to the one used by <i>merge-divs</i>.</p> <p>See also: <b>--clean</b>, <b>--merge-divs</b></p> </dd> 
<dt><b>--word-2000</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should go to great pains to strip out all the surplus stuff Microsoft Word 2000 inserts when you save Word documents as &quot;Web pages&quot;. It doesn't handle embedded images or VML. <p>You should consider saving using Word's <b>Save As...</b>, and choosing <b>Web Page, Filtered</b>.</p> </dd>
</dl> <h3>Entities options</h3>
<dl> 
<dt><b>--ascii-chars</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>Can be used to modify behavior of the <i>clean</i> option when set to <b>yes</b>. <p>If set to <b>yes</b> when using <i>clean</i>, <i>&amp;emdash;</i>, <i>&amp;rdquo;</i>, and other named character entities are downgraded to their closest ASCII equivalents.</p> <p>See also: <b>--clean</b></p> </dd> 
<dt><b>--ncr</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should allow numeric character references.</dd> 
<dt><b>--numeric-entities</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should output entities other than the built-in HTML entities (<i>&amp;amp;</i>, <i>&amp;lt;</i>, <i>&amp;gt;</i>, and <i>&amp;quot;</i>) in the numeric rather than the named entity form. <p>Only entities compatible with the DOCTYPE declaration generated are used.</p> <p>Entities that can be represented in the output encoding are translated correspondingly.</p> <p>See also: <b>--doctype</b>, <b>--preserve-entities</b></p> </dd> 
<dt><b>--preserve-entities</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should preserve well-formed entities as found in the input.</dd> 
<dt><b>--quote-ampersand</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should output unadorned <i>&amp;</i> characters as <i>&amp;amp;</i>, in legacy doctypes only.</dd> 
<dt><b>--quote-marks</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should output <i>&quot;</i> characters as <i>&amp;quot;</i> as is preferred by some editing environments. <p>The apostrophe character <i>'</i> is written out as <i>&amp;#39;</i> since many web browsers don't yet support <i>&amp;apos;</i>.</p> </dd> 
<dt><b>--quote-nbsp</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should output non-breaking space characters as entities, rather than as the Unicode character value 160 (decimal).</dd>
</dl> <h3>Repair options</h3>
<dl> 
<dt><b>--alt-text</b> <i>String</i></dt> 
<dd>This option specifies the default <i>alt=</i> text Tidy uses for <i>&lt;img&gt;</i> attributes when the <i>alt=</i> attribute is missing. <p>Use with care, as it is your responsibility to make your documents accessible to people who cannot see the images.</p> </dd> 
<dt><b>--anchor-as-name</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option controls the deletion or addition of the <i>name</i> attribute in elements where it can serve as anchor. <p>If set to <b>yes</b> a <i>name</i> attribute, if not already existing, is added along an existing <i>id</i> attribute if the DTD allows it.</p> <p>If set to <b>no</b> any existing name attribute is removed if an <i>id</i> attribute exists or has been added.</p> </dd> 
<dt><b>--assume-xml-procins</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should change the parsing of processing instructions to require <i>?&gt;</i> as the terminator rather than <i>&gt;</i>. <p>This option is automatically set if the input is in XML.</p> </dd> 
<dt><b>--coerce-endtags</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should coerce a start tag into an end tag in cases where it looks like an end tag was probably intended; for example, given <p><i>&lt;span&gt;foo &lt;b&gt;bar&lt;b&gt; baz&lt;/span&gt;</i></p> <p>Tidy will output</p> <p><i>&lt;span&gt;foo &lt;b&gt;bar&lt;/b&gt; baz&lt;/span&gt;</i></p> </dd> 
<dt><b>--css-prefix</b> <i>String</i> (<b>c</b> if unset)</dt> 
<dd>This option specifies the prefix that Tidy uses for styles rules. <p>By default, <b>c</b> will be used.</p> </dd> 
<dt><b>--custom-tags</b> <i>Enum</i> (<b>no</b> if unset)</dt> 
<dd>Supported values: <b>no, blocklevel, empty, inline, pre</b> <p>This option enables the use of tags for autonomous custom elements, e.g. <i>&lt;flag-icon&gt;</i> with Tidy. Custom tags are disabled if this value is <b>no</b>. Other settings - <b>blocklevel</b>, <b>empty</b>, <b>inline</b>, and <b>pre</b> will treat <i>all</i> detected custom tags accordingly.</p> <p>The use of <i>new-blocklevel-tags</i>, <i>new-empty-tags</i>, <i>new-inline-tags</i>, or <i>new-pre-tags</i> will override the treatment of custom tags by this configuration option. This may be useful if you have different types of custom tags.</p> <p>When enabled these tags are determined during the processing of your document using opening tags; matching closing tags will be recognized accordingly, and unknown closing tags will be discarded.</p> <p>See also: <b>--new-blocklevel-tags</b>, <b>--new-empty-tags</b>, <b>--new-inline-tags</b>, <b>--new-pre-tags</b></p> </dd> 
<dt><b>--enclose-block-text</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should insert a <i>&lt;p&gt;</i> element to enclose any text it finds in any element that allows mixed content for HTML transitional but not HTML strict.</dd> 
<dt><b>--enclose-text</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should enclose any text it finds in the body element within a <i>&lt;p&gt;</i> element. <p>This is useful when you want to take existing HTML and use it with a style sheet.</p> </dd> 
<dt><b>--escape-scripts</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option causes items that look like closing tags, like <i>&lt;/g</i> to be escaped to <i>&lt;\/g</i>. Set this option to <b>no</b> if you do not want this.</dd> 
<dt><b>--fix-backslash</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should replace backslash characters <i>\</i> in URLs with forward slashes <i>/</i>.</dd> 
<dt><b>--fix-bad-comments</b> <i>Enum</i> (<b>auto</b> if unset)</dt> 
<dd>Supported values: <b>no, yes, auto</b> <p>This option specifies if Tidy should replace unexpected hyphens with <i>=</i> characters when it comes across adjacent hyphens.</p> <p>The default is <b>auto</b> will which will act as <b>no</b> for HTML5 document types, and <b>yes</b> for all other document types.</p> <p>HTML has abandoned SGML comment syntax, and allows adjacent hyphens for all versions of HTML, although XML and XHTML do not. If you plan to support older browsers that require SGML comment syntax, then consider setting this value to <b>yes</b>.</p> </dd> 
<dt><b>--fix-style-tags</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should move all style tags to the head of the document.</dd> 
<dt><b>--fix-uri</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should check attribute values that carry URIs for illegal characters and if such are found, escape them as HTML4 recommends.</dd> 
<dt><b>--literal-attributes</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies how Tidy deals with whitespace characters within attribute values. <p>If the value is <b>no</b> Tidy normalizes attribute values by replacing any newline or tab with a single space, and further by replacing any contiguous whitespace with a single space.</p> <p>To force Tidy to preserve the original, literal values of all attributes and ensure that whitespace within attribute values is passed through unchanged, set this option to <b>yes</b>.</p> </dd> 
<dt><b>--lower-literals</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should convert the value of an attribute that takes a list of predefined values to lower case. <p>This is required for XHTML documents.</p> </dd> 
<dt><b>--repeated-attributes</b> <i>Enum</i> (<b>keep-last</b> if unset)</dt> 
<dd>Supported values: <b>keep-first, keep-last</b> <p>This option specifies if Tidy should keep the first or last attribute, if an attribute is repeated, e.g. has two <i>align</i> attributes.</p> <p>See also: <b>--join-classes</b>, <b>--join-styles</b></p> </dd> 
<dt><b>--skip-nested</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies that Tidy should skip nested tags when parsing script and style data.</dd> 
<dt><b>--strict-tags-attributes</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This options ensures that tags and attributes are applicable for the version of HTML that Tidy outputs. When set to <b>yes</b> and the output document type is a strict doctype, then Tidy will report errors. If the output document type is a loose or transitional doctype, then Tidy will report warnings. <p>Additionally if <i>drop-proprietary-attributes</i> is enabled, then not applicable attributes will be dropped, too.</p> <p>When set to <b>no</b>, these checks are not performed.</p> </dd> 
<dt><b>--uppercase-attributes</b> <i>Enum</i> (<b>no</b> if unset)</dt> 
<dd>Supported values: <b>no, yes, preserve</b> <p>This option specifies if Tidy should output attribute names in upper case.</p> <p>When set to <b>no</b>, attribute names will be written in lower case. Specifying <b>yes</b> will output attribute names in upper case, and <b>preserve</b> can used to leave attribute names untouched.</p> <p>When using XML input, the original case is always preserved.</p> </dd> 
<dt><b>--uppercase-tags</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should output tag names in upper case. <p>The default is <b>no</b> which results in lower case tag names, except for XML input where the original case is preserved.</p> </dd>
</dl> <h3>Transformation options</h3>
<dl> 
<dt><b>--decorate-inferred-ul</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should decorate inferred <i>&lt;ul&gt;</i> elements with some CSS markup to avoid indentation to the right.</dd> 
<dt><b>--escape-cdata</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should convert <i>&lt;![CDATA[]]&gt;</i> sections to normal text.</dd> 
<dt><b>--hide-comments</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should not print out comments.</dd> 
<dt><b>--join-classes</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should combine class names to generate a single, new class name if multiple class assignments are detected on an element.</dd> 
<dt><b>--join-styles</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should combine styles to generate a single, new style if multiple style values are detected on an element.</dd> 
<dt><b>--merge-emphasis</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should merge nested <i>&lt;b&gt;</i> and <i>&lt;i&gt;</i> elements; for example, for the case <p><i>&lt;b class=&quot;rtop-2&quot;&gt;foo &lt;b class=&quot;r2-2&quot;&gt;bar&lt;/b&gt; baz&lt;/b&gt;</i>,</p> <p>Tidy will output <i>&lt;b class=&quot;rtop-2&quot;&gt;foo bar baz&lt;/b&gt;</i>.</p> </dd> 
<dt><b>--replace-color</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should replace numeric values in color attributes with HTML/XHTML color names where defined, e.g. replace <i>#ffffff</i> with <i>white</i>.</dd>
</dl> <h3>Teaching Tidy options</h3>
<dl> 
<dt><b>--new-blocklevel-tags</b> <i>Tag Names</i></dt> 
<dd>Supported values: <b>tagX, tagY, ...</b> <p>This option specifies new block-level tags. This option takes a space or comma separated list of tag names.</p> <p>Unless you declare new tags, Tidy will refuse to generate a tidied file if the input includes previously unknown tags.</p> <p>Note you can't change the content model for elements such as <i>&lt;table&gt;</i>, <i>&lt;ul&gt;</i>, <i>&lt;ol&gt;</i> and <i>&lt;dl&gt;</i>.</p> <p>This option is ignored in XML mode.</p> <p>See also: <b>--new-empty-tags</b>, <b>--new-inline-tags</b>, <b>--new-pre-tags</b>, <b>--custom-tags</b></p> </dd> 
<dt><b>--new-empty-tags</b> <i>Tag Names</i></dt> 
<dd>Supported values: <b>tagX, tagY, ...</b> <p>This option specifies new empty inline tags. This option takes a space or comma separated list of tag names.</p> <p>Unless you declare new tags, Tidy will refuse to generate a tidied file if the input includes previously unknown tags.</p> <p>Remember to also declare empty tags as either inline or blocklevel.</p> <p>This option is ignored in XML mode.</p> <p>See also: <b>--new-blocklevel-tags</b>, <b>--new-inline-tags</b>, <b>--new-pre-tags</b>, <b>--custom-tags</b></p> </dd> 
<dt><b>--new-inline-tags</b> <i>Tag Names</i></dt> 
<dd>Supported values: <b>tagX, tagY, ...</b> <p>This option specifies new non-empty inline tags. This option takes a space or comma separated list of tag names.</p> <p>Unless you declare new tags, Tidy will refuse to generate a tidied file if the input includes previously unknown tags.</p> <p>This option is ignored in XML mode.</p> <p>See also: <b>--new-blocklevel-tags</b>, <b>--new-empty-tags</b>, <b>--new-pre-tags</b>, <b>--custom-tags</b></p> </dd> 
<dt><b>--new-pre-tags</b> <i>Tag Names</i></dt> 
<dd>Supported values: <b>tagX, tagY, ...</b> <p>This option specifies new tags that are to be processed in exactly the same way as HTML's <i>&lt;pre&gt;</i> element. This option takes a space or comma separated list of tag names.</p> <p>Unless you declare new tags, Tidy will refuse to generate a tidied file if the input includes previously unknown tags.</p> <p>Note you cannot as yet add new CDATA elements.</p> <p>This option is ignored in XML mode.</p> <p>See also: <b>--new-blocklevel-tags</b>, <b>--new-empty-tags</b>, <b>--new-inline-tags</b>, <b>--custom-tags</b></p> </dd>
</dl> <h3>Pretty Print options</h3>
<dl> 
<dt><b>--break-before-br</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should output a line break before each <i>&lt;br&gt;</i> element.</dd> 
<dt><b>--indent</b> <i>Enum</i> (<b>no</b> if unset)</dt> 
<dd>Supported values: <b>no, yes, auto</b> <p>This option specifies if Tidy should indent block-level tags.</p> <p>If set to <b>auto</b> Tidy will decide whether or not to indent the content of tags such as <i>&lt;title&gt;</i>, <i>&lt;h1&gt;</i>-<i>&lt;h6&gt;</i>, <i>&lt;li&gt;</i>, <i>&lt;td&gt;</i>, or <i>&lt;p&gt;</i> based on the content including a block-level element.</p> <p>Setting <i>indent</i> to <b>yes</b> can expose layout bugs in some browsers.</p> <p>Use the option <i>indent-spaces</i> to control the number of spaces or tabs output per level of indent, and <i>indent-with-tabs</i> to specify whether spaces or tabs are used.</p> <p>See also: <b>--indent-spaces</b></p> </dd> 
<dt><b>--indent-attributes</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should begin each attribute on a new line.</dd> 
<dt><b>--indent-cdata</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should indent <i>&lt;![CDATA[]]&gt;</i> sections.</dd> 
<dt><b>--indent-spaces</b> <i>Integer</i> (<b>2</b> if unset)</dt> 
<dd>This option specifies the number of spaces or tabs that Tidy uses to indent content when <i>indent</i> is enabled. <p>Note that the default value for this option is dependent upon the value of <i>indent-with-tabs</i> (see also).</p> <p>See also: <b>--indent</b></p> </dd> 
<dt><b>--indent-with-tabs</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should indent with tabs instead of spaces, assuming <i>indent</i> is <b>yes</b>. <p>Set it to <b>yes</b> to indent using tabs instead of the default spaces.</p> <p>Use the option <i>indent-spaces</i> to control the number of tabs output per level of indent. Note that when <i>indent-with-tabs</i> is enabled the default value of <i>indent-spaces</i> is reset to <b>1</b>.</p> <p>Note <i>tab-size</i> controls converting input tabs to spaces. Set it to zero to retain input tabs.</p> </dd> 
<dt><b>--keep-tabs</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>With the default <b>no</b> Tidy will replace all source tabs with spaces, controlled by the option <i>tab-size</i>, and the current line offset. Of course, except in the special blocks/elements enumerated below, this will later be reduced to just one space. <p>If set <b>yes</b> this option specifies Tidy should keep certain tabs found in the source, but only in preformatted blocks like <i>&lt;pre&gt;</i>, and other CDATA elements like <i>&lt;script&gt;</i>, <i>&lt;style&gt;</i>, and other pseudo elements like <i>&lt;?php ... ?&gt;</i>. As always, all other tabs, or sequences of tabs, in the source will continue to be replaced with a space.</p> </dd> 
<dt><b>--omit-optional-tags</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should omit optional start tags and end tags when generating output. <p>Setting this option causes all tags for the <i>&lt;html&gt;</i>, <i>&lt;head&gt;</i>, and <i>&lt;body&gt;</i> elements to be omitted from output, as well as such end tags as <i>&lt;/p&gt;</i>, <i>&lt;/li&gt;</i>, <i>&lt;/dt&gt;</i>, <i>&lt;/dd&gt;</i>, <i>&lt;/option&gt;</i>, <i>&lt;/tr&gt;</i>, <i>&lt;/td&gt;</i>, and <i>&lt;/th&gt;</i>.</p> <p>This option is ignored for XML output.</p> </dd> 
<dt><b>--priority-attributes</b> <i>Attributes Names</i></dt> 
<dd>Supported values: <b>attributeX, attributeY, ...</b> <p>This option allows prioritizing the writing of attributes in tidied documents, allowing them to written before the other attributes of an element. For example, you might specify that <b>id</b> and <b>name</b> are written before every other attribute.</p> <p>This option takes a space or comma separated list of attribute names.</p> </dd> 
<dt><b>--punctuation-wrap</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should line wrap after some Unicode or Chinese punctuation characters.</dd> 
<dt><b>--sort-attributes</b> <i>Enum</i> (<b>none</b> if unset)</dt> 
<dd>Supported values: <b>none, alpha</b> <p>This option specifies that Tidy should sort attributes within an element using the specified sort algorithm. If set to <b>alpha</b>, the algorithm is an ascending alphabetic sort.</p> <p>When used while sorting with <i>priority-attributes</i>, any attribute sorting will take place after the priority attributes have been output.</p> <p>See also: <b>--priority-attributes</b></p> </dd> 
<dt><b>--tab-size</b> <i>Integer</i> (<b>8</b> if unset)</dt> 
<dd>This option specifies the number of columns that Tidy uses between successive tab stops. It is used to map tabs to spaces when reading the input.</dd> 
<dt><b>--tidy-mark</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should add a <i>meta</i> element to the document head to indicate that the document has been tidied. <p>Tidy won't add a meta element if one is already present.</p> </dd> 
<dt><b>--vertical-space</b> <i>Enum</i> (<b>no</b> if unset)</dt> 
<dd>Supported values: <b>no, yes, auto</b> <p>This option specifies if Tidy should add some extra empty lines for readability.</p> <p>The default is <b>no</b>.</p> <p>If set to <b>auto</b> Tidy will eliminate nearly all newline characters.</p> </dd> 
<dt><b>--wrap</b> <i>Integer</i> (<b>68</b> if unset)</dt> 
<dd>This option specifies the right margin Tidy uses for line wrapping. <p>Tidy tries to wrap lines so that they do not exceed this length.</p> <p>Set <i>wrap</i> to <b>0</b> (zero) if you want to disable line wrapping.</p> </dd> 
<dt><b>--wrap-asp</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should line wrap text contained within ASP pseudo elements, which look like: <i>&lt;% ... %&gt;</i>.</dd> 
<dt><b>--wrap-attributes</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should line-wrap attribute values, meaning that if the value of an attribute causes a line to exceed the width specified by <i>wrap</i>, Tidy will add one or more line breaks to the value, causing it to be wrapped into multiple lines. <p>Note that this option can be set independently of <i>wrap-script-literals</i>. By default Tidy replaces any newline or tab with a single space and replaces any sequences of whitespace with a single space.</p> <p>To force Tidy to preserve the original, literal values of all attributes, and ensure that whitespace characters within attribute values are passed through unchanged, set <i>literal-attributes</i> to <b>yes</b>.</p> <p>See also: <b>--wrap-script-literals</b>, <b>--literal-attributes</b></p> </dd> 
<dt><b>--wrap-jste</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should line wrap text contained within JSTE pseudo elements, which look like: <i>&lt;# ... #&gt;</i>.</dd> 
<dt><b>--wrap-php</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should add a new line after a PHP pseudo elements, which look like: <i>&lt;?php ... ?&gt;</i>.</dd> 
<dt><b>--wrap-script-literals</b> <i>Boolean</i> (<b>no</b> if unset)</dt> 
<dd>This option specifies if Tidy should line wrap string literals assigned to element event handler attributes, such as element.onmouseover(). <p>See also: <b>--wrap-attributes</b></p> </dd> 
<dt><b>--wrap-sections</b> <i>Boolean</i> (<b>yes</b> if unset)</dt> 
<dd>This option specifies if Tidy should line wrap text contained within <i>&lt;![ ... ]&gt;</i> section tags.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>HTML_TIDY</b></dt> 
<dd>Name of the default configuration file. This should be an absolute path, since you will probably invoke <b>tidy</b> from different directories. The value of HTML_TIDY will be parsed after the compiled-in default (defined with -DTIDY_CONFIG_FILE), but before any of the files specified using <b>-config</b>.  </dd> 
<dt><b>RUNTIME CONFIGURATION FILES</b></dt> 
<dd>You can also specify runtime configuration files from which <b>tidy</b> will attempt to load a configuration automatically.</dd>
<dd>The system runtime configuration file (/etc/tidy.conf), if it exists will be loaded and applied first, followed by the user runtime configuration file (~/.tidyrc). Subsequent usage of a specific option will override any previous usage.</dd> 
 
<dd>Note that if you use the <b>HTML_TIDY</b> environment variable, then the user runtime configuration file will not be used. This is a feature, not a bug.  </dd></dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>All input files were processed successfully.</dd> 
<dt>1</dt> 
<dd>There were warnings.</dd> 
<dt>2</dt> 
<dd>There were errors.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>For more information about HTML Tidy:</p> <p>http://www.html-tidy.org/</p> <p>For more information on HTML:</p> <p><b>HTML: Edition for Web Authors</b> (the latest HTML specification) <br/> http://dev.w3.org/html5/spec-author-view</p>
<p><b>HTML: The Markup Language</b> (an HTML language reference) <br/> http://dev.w3.org/html5/markup/</p> <p>For bug reports and comments:</p> <p>https://github.com/htacg/tidy-html5/issues/</p> <p>Or send questions and comments to <b>public-htacg@w3.org</b>.</p>
<p>Validate your HTML documents using the <b>W3C Nu Markup Validator</b>:</p> <p>http://validator.w3.org/nu/</p> <h2>AUTHOR</h2>
<p><b>Tidy</b> was written by <b>Dave Raggett</b> &lt;dsr@w3.org&gt;, and subsequently maintained by a team at http://tidy.sourceforge.net/, and now maintained by <b>HTACG</b> (http://www.htacg.org).</p>
<p>The sources for <b>HTML Tidy</b> are available at https://github.com/htacg/tidy-html5/ under the MIT Licence.</p>
