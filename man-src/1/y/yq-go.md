---
title: "yq-go(1)"
name: "yq-go"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yq-go/"
description: "yq – portable command-line YAML, JSON, XML, CSV, TOML, HCL and properties processor"
---

<p>yq – portable command-line YAML, JSON, XML, CSV, TOML, HCL and properties processor</p> <h2>DESCRIPTION</h2>
<p>yq is a portable command-line data file processor (https://github.com/mikefarah/yq/) See https://mikefarah.gitbook.io/yq/ for detailed documentation and examples.</p> <h3>Usage:</h3>
<dl> 
 
<dd>yq [flags] yq [command]</dd>
</dl> <h2>EXAMPLES</h2>
<p># yq tries to auto-detect the file format based off the extension, and defaults to YAML if it's unknown (or piping through STDIN) # Use the '-p/--input-format' flag to specify a format type. cat file.xml | yq -p xml</p>
<p># read the &quot;stuff&quot; node from &quot;myfile.yml&quot; yq '.stuff' &lt; myfile.yml</p>
<p># update myfile.yml in place yq -i '.stuff = &quot;foo&quot;' myfile.yml</p>
<p># print contents of sample.json as idiomatic YAML yq -P -oy sample.json</p> <h3>Available Commands:</h3>
<dl> 
<dt>completion</dt> 
<dd>Generate the autocompletion script for the specified shell</dd> 
<dt>eval</dt> 
<dd>(default) Apply the expression to each document in each yaml file in sequence</dd> 
<dt>eval-all</dt> 
<dd>Loads _all_ yaml documents of _all_ yaml files and runs expression once</dd> 
<dt>help</dt> 
<dd>Help about any command</dd>
</dl> <h3>Flags:</h3>
<dl> 
<dt>-C, --colors</dt> 
<dd>force print with colors</dd> 
<dt>--csv-auto-parse</dt> 
<dd>parse CSV YAML/JSON values (default true)</dd> 
<dt>--csv-separator char</dt> 
<dd>CSV Separator character (default ,)</dd> 
<dt>--debug-node-info</dt> 
<dd>debug node info</dd> 
<dt>-e, --exit-status</dt> 
<dd>set exit status if there are no matches or null or false is returned</dd> 
<dt>--expression string</dt> 
<dd>forcibly set the expression argument. Useful when yq argument detection thinks your expression is a file.</dd> 
<dt>--from-file string</dt> 
<dd>Load expression from specified file.</dd> 
<dt>-f, --front-matter string</dt> 
<dd>(extract|process) first input as yaml front-matter. Extract will pull out the yaml content, process will run the expression against the yaml content, leaving the remaining data intact</dd> 
<dt>--header-preprocess</dt> 
<dd>Slurp any header comments and separators before processing expression. (default true)</dd> 
<dt>-h, --help</dt> 
<dd>help for yq</dd> 
<dt>-I, --indent int</dt> 
<dd>sets indent level for output (default 2)</dd> 
<dt>--ini-preserve-quotes</dt> 
<dd>preserve surrounding quotes on INI values during round-trip</dd> 
<dt>-i, --inplace</dt> 
<dd>update the file in place of first file given.</dd> 
<dt>-p, --input-format string</dt> 
<dd>[auto|a|yaml|y|kyaml|ky|json|j|props|p|csv|c|tsv|t|xml|x|base64|uri|toml|hcl|h|lua|l|ini|i] parse format for input. (default &quot;auto&quot;)</dd> 
<dt>--lua-globals</dt> 
<dd>output keys as top-level global variables</dd> 
<dt>--lua-prefix string</dt> 
<dd>prefix (default &quot;return &quot;)</dd> 
<dt>--lua-suffix string</dt> 
<dd>suffix (default &quot;;\n&quot;)</dd> 
<dt>--lua-unquoted</dt> 
<dd>output unquoted string keys (e.g. {foo=&quot;bar&quot;})</dd> 
<dt>-M, --no-colors</dt> 
<dd>force print with no colors</dd> 
<dt>-N, --no-doc</dt> 
<dd>Don't print document separators (---)</dd> 
<dt>-0, --nul-output</dt> 
<dd>Use NUL char to separate values. If unwrap scalar is also set, fail if unwrapped scalar contains NUL char.</dd> 
<dt>-n, --null-input</dt> 
<dd>Don't read input, simply evaluate the expression given. Useful for creating docs from scratch.</dd> 
<dt>-o, --output-format string</dt> 
<dd>[auto|a|yaml|y|kyaml|ky|json|j|props|p|csv|c|tsv|t|xml|x|base64|uri|toml|hcl|h|shell|s|lua|l|ini|i] output format type. (default &quot;auto&quot;)</dd> 
<dt>-P, --prettyPrint</dt> 
<dd>pretty print, shorthand for '... style = &quot;&quot;'</dd> 
<dt>--properties-array-brackets</dt> 
<dd>use [x] in array paths (e.g. for SpringBoot)</dd> 
<dt>--properties-separator string</dt> 
<dd>separator to use between keys and values (default &quot; = &quot;)</dd> 
<dt>--security-disable-env-ops</dt> 
<dd>Disable env related operations.</dd> 
<dt>--security-disable-file-ops</dt> 
<dd>Disable file related operations (e.g. load)</dd> 
<dt>--security-enable-system-operator</dt> 
<dd>Enable system operator to allow execution of external commands.</dd> 
<dt>--shell-key-separator string</dt> 
<dd>separator for shell variable key paths (default &quot;_&quot;)</dd> 
<dt>-s, --split-exp string</dt> 
<dd>print each result (or doc) into a file named (exp). [exp] argument must return a string. You can use $index in the expression as the result counter. The necessary directories will be created.</dd> 
<dt>--split-exp-file string</dt> 
<dd>Use a file to specify the split-exp expression.</dd> 
<dt>--string-interpolation</dt> 
<dd>Toggles strings interpolation of \(exp) (default true)</dd> 
<dt>--tsv-auto-parse</dt> 
<dd>parse TSV YAML/JSON values (default true)</dd> 
<dt>-r, --unwrapScalar</dt> 
<dd>unwrap scalar, print the value with no quotes, colours or comments. Defaults to true for yaml (default true)</dd> 
<dt>-v, --verbose</dt> 
<dd>verbose mode</dd> 
<dt>-V, --version</dt> 
<dd>Print version information and quit</dd> 
<dt>--xml-attribute-prefix string</dt> 
<dd>prefix for xml attributes (default &quot;+@&quot;)</dd> 
<dt>--xml-content-name string</dt> 
<dd>name for xml content (if no attribute name is present). (default &quot;+content&quot;)</dd> 
<dt>--xml-directive-name string</dt> 
<dd>name for xml directives (e.g. &lt;!DOCTYPE thing cat&gt;) (default &quot;+directive&quot;)</dd> 
<dt>--xml-keep-namespace</dt> 
<dd>enables keeping namespace after parsing attributes (default true)</dd> 
<dt>--xml-proc-inst-prefix string</dt> 
<dd>prefix for xml processing instructions (e.g. &lt;?xml version=&quot;1&quot;?&gt;) (default &quot;+p_&quot;)</dd> 
<dt>--xml-raw-token</dt> 
<dd>enables using RawToken method instead Token. Commonly disables namespace translations. See https://pkg.go.dev/encoding/xml#Decoder.RawToken for details. (default true)</dd> 
<dt>--xml-skip-directives</dt> 
<dd>skip over directives (e.g. &lt;!DOCTYPE thing cat&gt;)</dd> 
<dt>--xml-skip-proc-inst</dt> 
<dd>skip over process instructions (e.g. &lt;?xml version=&quot;1&quot;?&gt;)</dd> 
<dt>--xml-strict-mode</dt> 
<dd>enables strict parsing of XML. See https://pkg.go.dev/encoding/xml for more details.</dd> 
<dt>-c, --yaml-compact-seq-indent</dt> 
<dd>Use compact sequence indentation where '- ' is considered part of the indentation.</dd> 
<dt>--yaml-fix-merge-anchor-to-spec</dt> 
<dd>Fix merge anchor to match YAML spec. Will default to true in late 2025</dd>
</dl>
<p>Use &quot;yq [command] --help&quot; for more information about a command.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>yq</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>yq</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info yq</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
