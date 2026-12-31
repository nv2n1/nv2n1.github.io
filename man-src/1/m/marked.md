---

title: "marked(1)"
name: "marked"
section: "1"
letter: "m"
url: "/docs/linux/man/1-marked/"
description: "marked – a javascript markdown parser"
---

<p><b>marked</b> - a javascript markdown parser</p> <h2>SYNOPSIS</h2>
<pre><code>marked [-o &lt;output file&gt;] [-i &lt;input file&gt;] [-s &lt;markdown string&gt;] [-c &lt;config file&gt;] [--help] [--version] [--tokens] [--no-clobber] [--pedantic] [--gfm] [--breaks] [--no-etc...] [--silent] [filename]</code></pre><h2>DESCRIPTION</h2>
<p>marked is a full-featured javascript markdown parser, built for speed. <br/> It also includes multiple GFM features.</p> <h2>EXAMPLES</h2> <pre>cat in.md | marked &gt; out.html</pre> <pre>echo &quot;hello *world*&quot; | marked</pre> <pre>marked -o out.html -i in.md --gfm</pre> <pre>marked --output=&quot;hello world.html&quot; -i in.md --no-breaks</pre> <h2>OPTIONS</h2> <ul> <li>-o, --output [output file] <br/> Specify file output. If none is specified, write to stdout.</li> <li>-i, --input [input file] <br/> Specify file input, otherwise use last argument as input file. <br/> If no input file is specified, read from stdin.</li> <li>-s, --string [markdown string] <br/> Specify string input instead of a file.</li> <li>-c, --config [config file] <br/> Specify config file to use instead of the default <b>~/.marked.json</b> or <b>~/.marked.js</b> or <b>~/.marked/index.js</b>.</li> <li>-t, --tokens <br/> Output a token list instead of html.</li> <li>-n, --no-clobber <br/> Do not overwrite <b>output</b> if it exists.</li> <li>--pedantic <br/> Conform to obscure parts of markdown.pl as much as possible. <br/> Don't fix original markdown bugs.</li> <li>--gfm <br/> Enable github flavored markdown.</li> <li>--breaks <br/> Enable GFM line breaks. Only works with the gfm option.</li> <li>--no-breaks, -no-etc... <br/> The inverse of any of the marked options above.</li> <li>--silent <br/> Silence error output.</li> <li>-h, --help <br/> Display help information.  </li>
</ul> <h2>CONFIGURATION</h2>
<p>For configuring and running programmatically.</p>
<p>Example</p> <pre>import { Marked } from 'marked';
const marked = new Marked({ gfm: true });
marked.parse('*foo*');</pre> <h2>BUGS</h2>
<p>Please report any bugs to https://github.com/markedjs/marked</p> <h2>LICENSE</h2>
<p>Copyright (c) 2018+, MarkedJS. (MIT License) <br/> Copyright (c) 2011-2018, Christopher Jeffrey. (MIT License)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-markdown/">markdown</a>(1), <a href="/docs/linux/man/1-nodejs/">nodejs</a>(1)</p>
