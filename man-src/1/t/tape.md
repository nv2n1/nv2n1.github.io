---
title: "tape(1)"
name: "tape"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tape/"
description: "tape – tap-producing test harness for node and browsers"
---

<p><code>tape</code> – tap-producing test harness for node and browsers</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>tape</code></td> <td>[<code>-r</code> <var>module</var>] [<var>file</var>] [<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>tape</code> is a tap-producing test harness for node and browsers requiring only a few line of code. It can be used for unit and integration testing. <code>tape</code> will execute test described by file option. File are interpreted using glob module by default. You may therefore need to quote file in order to avoid globbing by shell. Tests are written in pure javascript, so tests could be run using Node.js.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-r,</code> <code>--require</code></dt> 
<dd>load one or more modules before running any tests. Please note that all modules loaded using the -r flag will run before any tests, regardless of when they are specified. For example, <code>tape</code> -r a b -r c will actually load a and c before loading b, since they are flagged as required modules.</dd>
</dl>
<dl> 
<dt><code>-i,</code> <code>--ignore</code></dt> 
<dd>ignore tests from certain folders and/or files are not intended to be run. It defaults to `.gitignore` file when passed with no argument. For example: <pre>tape -i .ignore **/*.js`</pre> </dd>
</dl>
<dl> 
<dt><code>--no-only</code></dt> 
<dd>This is particularly useful in a CI environment where an &quot;only test&quot; is not supposed to go unnoticed. By passing the `--no-only` flag, any existing &quot;only test&quot; causes tests to fail: <pre>tape --no-only **/*.js`</pre> Alternatively, the environment variable `NODE_TAPE_NO_ONLY_TEST` can be set to `true` to achieve the same behavior; the command-line flag takes precedence.</dd>
</dl> <h2>METHODS</h2>
<p>The assertion methods in `tape` are heavily influenced or copied from the methods in node-tap.</p>
<pre><cite>
var test = require('tape')</cite></pre>
<dl>
</dl> <h2>EXAMPLES</h2>
<pre>tape 'tests/**/*.js'
tape -r './my/local/module' 'tests/**/*.js'
tape -r 'babel-register' 'tests/**/*.js'</pre> <h2>SEE ALSO</h2>
<p>/usr/share/doc/node-tape/readme.markdown.gz, tap(1), <a href="/docs/linux/man/1-nodejs/">nodejs</a>(1), <a href="/docs/linux/man/7-glob/">glob</a>(7)</p>
