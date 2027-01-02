---
title: "markdownlint(1)"
name: "markdownlint"
section: "1"
letter: "m"
url: "/docs/linux/man/1-markdownlint/"
description: "markdownlint – Markdown lint tool"
---

<p>markdownlint – Markdown lint tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>mdl [ options ] [FILE.md|DIR ...]</code></pre><h2>DESCRIPTION</h2>
<p>markdownlint checks an individual markdown file, or a directory of markdown files against a set of rules for syntax consistency. In its report back to the CLI, the Ruby based implementation reports the line(s) with an issue identified and how to improve it.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-c, --config FILE</dt> 
<dd>The configuration file to use</dd> 
<dt>-g, --git-recurse</dt> 
<dd>Only process files known to git when given a directory</dd> 
<dt>-i, --[no]-ignore-front-matter</dt> 
<dd>Ignore YAML front matter</dd> 
<dt>-j, --json</dt> 
<dd>JSON output</dd> 
<dt>-l, --list-rules</dt> 
<dd>Don't process any files, just list enabled rules</dd> 
<dt>-r, --rules RULE1,RULE2</dt> 
<dd>Only process these rules</dd> 
<dt>-u, --rulesets RULESET1,RULESET2</dt> 
<dd>Specify additional ruleset files to load</dd> 
<dt>-S, --sarif</dt> 
<dd>SARIF output</dd> 
<dt>-a, --[no]show-aliases</dt> 
<dd>Show rule aliases instead of rule ID when viewing rules</dd> 
<dt>-w, --[no]warnings</dt> 
<dd>Show kramdown warnings</dd> 
<dt>-d, --skip-default-ruleset</dt> 
<dd>Don't load the default markdownlint ruleset</dd> 
<dt>-s, --style STYLE</dt> 
<dd>Load the given style</dd> 
<dt>-t, --tags TAG1,TAG2</dt> 
<dd>Only process rules with these tags</dd> 
<dt>-v, --[no-]verbose</dt> 
<dd>Increase verbosity</dd> 
<dt>-h, --help</dt> 
<dd>Show this message</dd> 
<dt>-V, --version</dt> 
<dd>Show version  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Equally visit folders <i>docs</i> and <i>example</i> of the GitHub repository.</p> <h3>use rules by a flag</h3>
<p>List the objectives of rules MD012, MD022, MD031 and MD032:</p>
<dl> 
 
<dd> <pre>mdl -r MD012,MD022,MD031,MD032 -l
    </pre> </dd>
</dl>
<p>Scrutinize file example.md only by rules MD012, MD022, MD031 and MD032:</p>
<dl> 
 
<dd> <pre>mdl -r MD012,MD022,MD031,MD032 example.md
    </pre> </dd>
</dl>
<p>Scrutinize file example.md by all rules available except MD033 and MD034:</p>
<dl> 
 
<dd> <pre>mdl -r ~MD033,~MD034 example.md
    </pre> </dd>
</dl>
<p>List all rules associated to the tag <i>indentation</i>:</p>
<dl> 
 
<dd> <pre>mdl -t indentation -l
    </pre> </dd>
</dl>
<p>Scrutinize file example.md by all rules without tag <i>indentation</i>:</p>
<dl> 
 
<dd> <pre>mdl -t ~indentation example.md
    </pre> </dd>
</dl>
<p>By default, markdownlint reports sort the issues by their rule. With GNU coreutils, your shell may resort the output by the corresponding line number of the file:</p>
<dl> 
 
<dd> <pre>mdl example.md | sort -t &quot;:&quot; -k 2 -n
    </pre>  </dd>
</dl> <h3>use rules by a local style file</h3>
<p>Recurrent (personalized) check criteria can be saved as a style file, for instance <i>mystyle.rb</i>. The snippet below illustrates the syntax available. Instead of pairs of single quotes, pairs of double quotes may be used, too.</p>
<dl> 
 
<dd> <pre>all  # initiate with all rules implemented
rule 'MD013', :line_length =&gt; 100, :ignore_code_blocks =&gt; true
exclude_rule 'MD014'
# tag :blockquote
exclude_tag :indentation
    </pre> </dd>
</dl>
<p>List the rules a local style file activates:</p>
<dl> 
 
<dd> <pre>mdl -s mystyle.rb -l
    </pre> </dd>
</dl>
<p>A personalized local style then is used by</p>
<dl> 
 
<dd> <pre>mdl -s mystyle.rb example.md
    </pre> </dd>
</dl>
<p>Local flags are of higher priority than a local style file. Therefore, the next command removes rule MD013 from consideration, regardless of any definition about said rule in <i>mystyle.rb</i>:</p>
<dl> 
 
<dd> <pre>mdl -s mystyle.rb -r ~MD013 example.md
    </pre>  </dd>
</dl> <h3>use rules by a global style file</h3>
<p>To deploy a markdownlint style all across your computer, set up a style file (e.g., <i>mystyle.rb</i>). Second, add a <i>.mdlrc</i> file to your home directory to indicate the location of said style file by</p>
<dl> 
 
<dd> <pre>style &quot;#{File.dirname(__FILE__)}/{your_markdown_rule_file_path}.rb&quot;
    </pre> </dd>
</dl>
<p>Subsequently, a call by</p>
<dl> 
 
<dd> <pre>mdl example.md
    </pre> </dd>
</dl>
<p>then applies the global style set. In similar logic as above, a local style file overrules definitions of a global style, i.e.</p>
<dl> 
 
<dd> <pre>mdl example.md -s local_style.rb
    </pre>  </dd>
</dl> <h3>use rules for a project with continuous integration</h3>
<p>The setup of a markdownlint style <i>per project</i> equally consists of two files. As an example, define <i>.exclude_example.rb</i> with</p>
<dl> 
 
<dd> <pre># First, include all rules:
all
# Then, exclude MD013 (long lines), with:
exclude_rule 'MD013'
    </pre> </dd>
</dl>
<p>as a style file, and a <i>.mdlrc</i> as indicator of its location with</p>
<dl> 
 
<dd> <pre>#The custom style file is referenced by .mdlrc as below
style &quot;.exclude_example.rb&quot;
    </pre> </dd>
</dl>
<p>at the current root. Again, a call like</p>
<dl> 
 
<dd> <pre>mdl example.md
    </pre> </dd>
</dl>
<p>then applies the rules defined.</p>
 <h2>AUTHOR</h2>
<p>Mark Harrison, Ciro Santilli, Making GitHub Delicious., Brandon High, Matt Jankowski, David Anson, Tobias Bengfort, Loic Nageleisen, Will Fleming, Jean-Christophe GAY, sudodoki, David Rodríguez, Garth Braithwaite, garthdb, Alexander Köplinger, Simon Symeonidis, psyomn, Jakub Wilk, Eitan Adler, Phil Dibowitz, David Somers-Harris, copperwalls, John Trammell, Waylan Limberg, Ash, Paul B, Andrew Janke, Adam Strickland, Naomi Reeves, Olle Jonsson, Lauritz Hilsøe, Roman Kolesnev, Alex Harvey, Tim Smith, tsuburin, Mikael Kjaer, Caleb Buxton, Mark E. Schill, Waldir Pimenta, Jose Angel Pardillo Vela, androidseb, jtcarnes, Gene Gotimer, Sami Ahmed Siddiqui, Karol Babioch, Eric Knibbe, Alexander Jaust, orviz, Lennart Jern, Benjamin Quorning, Ting Chen, Kai, adamroyjones, Bengt Lüers, JP Hastings-Spital, nbehrnd, iafelix, ColemanTom, Levente Polyak, Gunes Bayir, Mathieu Rul, Markus Lehtonen, Matthias Thym, Benjamin Bannier, AJRepo, Ulysses Zhan, Lucas Ventura.</p> <h2>LICENSE</h2>
<p>MIT</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to and suggest improvements on the project page, <br/> <a href="https://github.com/markdownlint/markdownlint">https://github.com/markdownlint/markdownlint</a></p>
 <h2>VERSION</h2>
<p>This is about markdownlint version 0.17.0 (June 13, 2026).</p>
