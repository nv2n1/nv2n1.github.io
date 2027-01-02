---
title: "ruby-beautify(1)"
name: "ruby-beautify"
section: "1"
letter: "r"
url: "/docs/linux/man/1-ruby-beautify/"
description: "ruby-beautify, rbeautify – CLI binary that will pretty up Ruby code"
---

<p>ruby-beautify, rbeautify – CLI binary that will pretty up Ruby code</p> <h2>SYNOPSIS</h2>
<p>ruby-beautify [-hVts] [-c &lt;count&gt;] [--overwrite] [&lt;file&gt;...]</p><p>rbeautify [-hVts] [-c &lt;count&gt;] [--overwrite] [&lt;file&gt;...]</p><h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Show some help.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version.</p>
<p><b>-t</b>, <b>--tabs</b></p>
<p>Use tab(s) as indent character.</p>
<p><b>-s</b>, <b>--spaces</b></p>
<p>Use space(s) as indent character.</p>
<p><b>-c &lt;count&gt;</b>, <b>--indent_count &lt;count&gt;</b></p>
<p>Count of characters to use for indenting.</p>
<p><b>--overwrite</b></p>
<p>Overwrites file(s) in place. It won’t overwrite files that fail syntax check.</p>
<p><b>&lt;file&gt;...</b></p>
<p>Pretty up provided file(s).</p>
<p>If it is run without specifying a filename, it will read from STDIN.</p> <h2>CONFIGURATION FILE</h2>
<p>Options presented above can be set inside a configuration file named <b>.ruby-beautify</b>. It can be placed anywhere up in the directory tree. Options need to be separated by a new line and options that use parameter value require &quot;=&quot; to be added between parameter name and the value.</p> <h2>HISTORY</h2>
<p>The original analyzer that ruby-beautify was based on is available at: http://www.arachnoid.com/ruby/rubyBeautifier.html.</p>
<p>Original work is based on sublime-text2 plugin: https://github.com/CraigWilliams/BeautifyRuby which was cleaned up and made suitable for use directly in a shell.</p>
<p>Ruby-beautify was recently re-written to use the stdlib ripper gem to do the lexical analyzing. Consequently all of the old legacy code was dropped.</p> <h2>AUTHOR</h2>
<p>Ernie Brodeur &lt;ebrodeur@ujami.net&gt;</p>
<p>This manpage was written by Tomasz Nitecki &lt;tnnn@tnnn.pl&gt; based on the original README.md.</p> <h2>DATE</h2>
<p>2015-04-09</p>
