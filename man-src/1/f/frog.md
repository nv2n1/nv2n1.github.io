---
title: "frog(1)"
name: "frog"
section: "1"
letter: "f"
url: "/docs/linux/man/1-frog/"
description: "frog – Dutch Natural Language Toolkit"
---

<p>frog – Dutch Natural Language Toolkit</p> <h2>SYNOPSIS</h2>
<p>frog [-t] test-file</p><p>frog [options]</p><h2>DESCRIPTION</h2>
<p>Frog is an integration of memory‐-based natural language processing (NLP) modules developed for Dutch. Frog's current version will (optionally) tokenize, tag, lemmatize, and morphologically segment word tokens in Dutch text files, add IOB chunks, add Named Entities and will assign a dependency graph to each sentence.</p>
 <h2>OPTIONS</h2>
<p><b>-c</b> &lt;file&gt; or <b>--config</b>=&lt;file&gt;</p>
<p>set the configuration using 'file'.</p><p>you can use <b>-c lang/config-file</b> to select the 'config-file' for an installed language 'lang'</p> <p><b>--debug</b>=&lt;module&gt;&lt;level&gt;,...</p>
<p>set debug level per module, indicated by a single letter: Tagger (T), Tokenizer (t), Lemmatizer (l), Morphological Analyzer (a), Chunker (c), Multi‐Word Units (m), Named Entity Recognition (n), or Parser (p). Different modules must be separated by commas.</p><p>(e.g. --debug=l5,n3 sets the level for the Lemmatizer to 5 and for the NER to 3 )</p>
<p>Debugging lines are written to a file <b>frog.&lt;number&gt;.debug</b></p><p>The name of that file is given at the end of the run.</p><p><b>-d</b> &lt;level&gt;</p>
<p>set a global debug level for all modules at once.</p>
<p><b>--deep‐morph</b></p>
<p>Add a deep morphological analysis to the 'Tabbed' and JSON output. This analysis is added to XML unconditionally.</p> <p><b>--compounds</b></p>
<p>include compound information as a column to 'Tabbed' output. This information is added to XML and JSON unconditionally.</p> <p><b>-e</b> &lt;encoding&gt;</p>
<p>set input encoding. (default UTF8)</p>
<p><b>-h</b> or <b>--help</b></p>
<p>give some help</p>
<p><b>--language=</b>&lt;comma separated list of languages&gt;</p>
<p>Set the languages to work on. This parameter is passed to the tokenizer. The strings are assumed to be ISO 639-2 codes.</p><p>The first language in the list will be the default, unspecified languages are asumed to be of that default.</p>
<p>e.g. --language=nld,eng,por means: detect Dutch, English and Portuguese, with Dutch being the default, using TextCat. Mainly useful for XML processing.</p>
<p>Specifying a unsupported language is a fatal error. However, you can add the special language 'und' which assures that sentences in an unknown languages will be labeled as such, and processed no further.</p>
<p><b>IMPORTANT</b> Frog can at the moment handle only one language at a time, as determined by the config file. So other languages mentioned here will be tokenized correctly, but further they will be handled as that language.</p> <p><b>-n</b></p>
<p>assume inputfile to have one sentence per line. (newline separators)</p><p>Very useful when running interactive, otherwise an empty line is needed to signal end of input.</p> <p><b>--nostdout</b></p>
<p>suppress the 'Tabbed' or JSON output to stdout. (when no outputfile was specified with -o or --outputdir)</p><p>Especially useful when XML output is specified with -X or --xmldir.</p> 
<p><b>-o</b> &lt;file&gt;</p>
<p>send 'Tabbed' output to 'file' instead of stdout. Defaults to the name of the inputfile with '.out' appended.</p>
<p><b>--outputdir</b> &lt;dir&gt;</p>
<p>send all 'Tabbed' or JSON output to 'dir' instead of stdout. Creates filenames from the inputfilename(s) with '.out' appended.</p>
<p><b>--retry</b></p>
<p>assume a re-run on the same input file(s). Frog wil only process those files that haven't been processed yet.</p>

<p><b>--skip</b>=[tlacnmp]</p>
<p>skip parts of the process: Tokenizer (t), Lemmatizer (l), Morphological Analyzer (a), Chunker (c), Named Entity Recognition (n), Multi-Word Units (m) or Parser (p).</p><p>The Tagger cannot be skipped.</p>
<p>Skipping the Multiword Unit implies disabling the Parser too.</p> <p><b>--alpino</b></p>
<p>Use a locally installed Alpino parser. Disables our build-in Dependency parser</p>
<p><b>--alpino</b>=server</p>
<p>use a remote installed Alpino server, as specified in the frog configuration file.</p>

<p><b>-S</b> &lt;port&gt;</p>
<p>Run Frog as a server on 'port'</p>
<p><b>-t</b> &lt;file&gt;</p>
<p>process 'file'.</p><p>This option can be omitted. Frog will run on any &lt;file&gt; found on the qcommand-line. Wildcards are allowed too. When NO files are specified, Frog will start in interactive mode.</p>
<p>Files with the extension '.gz' or '.bz2' are handled too. The corresponding output-files will be compressed using the same compression again. Except when an explicit output filename is specified.</p> <p><b>-x</b> &lt;xmlfile&gt;</p>
<p>process 'xmlfile', which is supposed to be in FoLiA format! If 'xmlfile' is empty, and <b>--testdir</b>=&lt;dir&gt; is provided, all '.xml' files in 'dir' will be processed as FoLia XML.</p><p>This option can be omitted. Frog will process files with the 'xml' extension as FoLiA files.</p>
<p>Files with the extension '.xml.gz' or '.xml.bz2' are handled too. The corresponding output-files will be compressed using the same compression again. Except when an explicit output filename is specified.</p> <p><b>-X</b> &lt;xmlfile&gt;</p>
<p>When 'xmlfile' is specified, create a FoLiA XML output file with that name.</p><p>When 'xmlfile' is empty, generate FoLiA XML output for every inputfile.</p> <p><b>--textclass</b>=&lt;cls&gt;</p>
<p>When <b>-x</b> is given, use 'cls' to find AND store text in the FoLiA document(s). Using --inputclass and --ptclass is in general a better choice.</p>
<p><b>--inputclass</b>=&lt;cls&gt;</p>
<p>use 'cls' to find text in the FoLiA input document(s).</p>
<p><b>--outputclass</b>=&lt;cls&gt;</p>
<p>use 'cls' to output text in the FoLiA input document(s). Preferably this is another class then the inputclass.</p>
<p><b>--testdir</b>=&lt;dir&gt;</p>
<p>process all files in 'dir'. When the input mode is XML, only '.xml' files, <b>--outputdir</b></p>
<p><b>--uttmarker</b>=&lt;mark&gt;</p>
<p>assume all utterances are separated by 'mark'. (the default is none).</p>
<p><b>--threads</b>=&lt;n&gt;</p>
<p>use a maximum of 'n' threads. The default is to take whatever is needed. In servermode we always run on 1 thread per session.</p>
<p><b>-V</b> or <b>--version</b></p>
<p>show version info</p>
<p><b>--xmldir</b>=&lt;dir&gt;</p>
<p>generate FoLiA XML output and send it to 'dir'. Creates filenames from the inputfilename with '.xml' appended. (Except when it already ends with '.xml')</p>
<p><b>-X</b> &lt;file&gt;</p>
<p>generate FoLiA XML output and send it to 'file'. Defaults to the name of the inputfile(s) with '.xml' appended. (Except when it already ends with '.xml')</p>
<p><b>--id</b>=&lt;id&gt;</p>
<p>When <b>-X</b> for FoLia is given, use 'id' to give the doc an ID. The default is an xml:id based on the filename.</p>
<p><b>--allow-word-corrections</b></p>
<p>Allow the <b>ucto</b> tokenizer to apply simple corrections on words while processing FoLiA output. For instance splitting punctuation.</p>
<p><b>--max-parser-tokens</b>=&lt;num&gt;</p>
<p>Limit the size of sentences to be handled by the Parser. (Default 500 words).</p><p>The Parser is very memory consuming. 500 Words will already need 16Gb of RAM.</p> <p><b>--JSONin</b></p>
<p>The input is in JSON format. Mainly for Server mode, but works on files too.</p><p>This implies --JSONout too!</p> <p><b>--JSONout</b></p>
<p>Output will be in JSON instead of 'Tabbed'.</p>
<p><b>--JSONout</b>=&lt;indent&gt;</p>
<p>Output will be in JSON instead of 'Tabbed'. The JSON will be idented by value
<br/> 'indent'. (Default is indent=0. Meaning al the JSON will be on 1 line)</p>
<p><b>-T</b> or <b>--textredundancy</b>=[full|medium|none]</p>
<p>Set the text redundancy level in the tokenizer for text nodes in FoLiA output: <b>full</b> add text to all levels: &lt;p&gt; &lt;s&gt; &lt;w&gt; etc. <b>minimal</b> don't introduce text on higher levels, but retain what is already there. <b>none</b> only introduce text on &lt;w&gt;, AND remove all text from higher levels</p>
<p><b>--override</b>=&lt;section&gt;.&lt;parameter&gt;=&lt;value&gt;</p>
<p>Override a parameter from the configuration file with a different value.</p><p>This option may be repeated several times.</p>  <h2>BUGS</h2>
<p>likely</p>
 <h2>AUTHORS</h2>
<p>Maarten van Gompel</p>
<p>Ko van der Sloot</p>
<p>Antal van den Bosch</p>
<p>e-mail: lamasoftware@science.ru.nl</p> <h2>SEE ALSO</h2>
<p><b>ucto</b>(1) <b>mblem</b>(1) <b>mbma</b>(1) <b>ner</b>(1)</p>
