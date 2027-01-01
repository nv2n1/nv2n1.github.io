---
title: "nyc(1)"
name: "nyc"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nyc/"
description: "nyc.js – istanbul command line interface"
---

<p>nyc.js – istanbul command line interface</p> <h2>DESCRIPTION</h2>
<p>nyc.js [command] [options] nyc.js [options] [bin-to-instrument]</p> <h3>Commands:</h3>
<dl> 
<dt>nyc.js check-coverage</dt> 
<dd>check whether coverage is within thresholds provided</dd> 
<dt>nyc.js instrument &lt;input&gt; [output]</dt> 
<dd>instruments a file or a directory tree and writes the instrumented code to the desired output location</dd> 
<dt>nyc.js report</dt> 
<dd>run coverage report for .nyc_output</dd> 
<dt>nyc.js merge &lt;input-directory&gt;</dt> 
<dd>merge istanbul format coverage</dd> 
<dt>[output-file]</dt> 
<dd>output in a given folder</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--cwd</b></dt> 
<dd>working directory used when resolving paths [string] [default: &quot;.&quot;]</dd> 
<dt><b>--nycrc-path</b></dt> 
<dd>specify an explicit path to find nyc configuration</dd> 
<dt><b>-t</b>, <b>--temp-dir</b></dt> 
<dd>directory to output raw coverage information to [string] [default: &quot;./.nyc_output&quot;]</dd> 
<dt><b>-x</b>, <b>--exclude</b></dt> 
<dd>a list of specific files and directories that should be excluded from coverage, glob patterns are supported [string] [default:</dd>
<dd>[&quot;coverage/**&quot;,&quot;packages/*/test{,s}/**&quot;,&quot;**/*.d.ts&quot;,&quot;test{,s}/**&quot;,&quot;test{,-*}.{ js,cjs,mjs,ts,tsx,jsx}&quot;,&quot;**/*{.,-}test.{js,cjs,mjs,ts,tsx,jsx}&quot;,&quot;**/__tests__/ **&quot;,&quot;**/{ava,babel,nyc}.config.{js,cjs,mjs}&quot;,&quot;**/jest.config.{js,cjs,mjs,ts}&quot;,</dd> 
 
<dd>&quot;**/{karma,rollup,webpack}.config.js&quot;,&quot;**/.{eslint,mocha}rc.{js,cjs}&quot;]]</dd></dl>
<dl> 
<dt><b>--exclude-node-modules</b></dt> 
<dd>whether or not to exclude all node_module folders (i.e. **/node_modules/**) by default</dd>
<dd>[boolean] [default: true]</dd></dl>
<dl> 
<dt><b>-n</b>, <b>--include</b></dt> 
<dd>a list of specific files that should be covered, glob patterns are supported</dd>
<dd>[string] [default: []]</dd></dl>
<dl> 
<dt><b>-e</b>, <b>--extension</b></dt> 
<dd>a list of extensions that nyc should handle in addition to .js</dd>
<dd>[string] [default: [&quot;.js&quot;,&quot;.cjs&quot;,&quot;.mjs&quot;,&quot;.ts&quot;,&quot;.tsx&quot;,&quot;.jsx&quot;]]</dd></dl>
<dl> 
<dt><b>--ignore-class-methods</b></dt> 
<dd>class method names to ignore for coverage [string] [default: []]</dd> 
<dt><b>--auto-wrap</b></dt> 
<dd>allow `return` statements outside of functions [boolean] [default: true]</dd> 
<dt><b>--es-modules</b></dt> 
<dd>should files be treated as ES Modules [boolean] [default: true]</dd> 
<dt><b>--parser-plugins</b></dt> 
<dd>babel parser plugins to use when parsing the source</dd>
<dd>[string] [default: [&quot;asyncGenerators&quot;,&quot;bigInt&quot;,&quot;classProperties&quot;,&quot;classPrivate Properties&quot;,&quot;classPrivateMethods&quot;,&quot;dynamicImport&quot;,&quot;importMeta&quot;,&quot;numericSeparat</dd> 
 
<dd>or&quot;,&quot;objectRestSpread&quot;,&quot;optionalCatchBinding&quot;,&quot;topLevelAwait&quot;]]</dd></dl>
<dl> 
<dt><b>--compact</b></dt> 
<dd>should the output be compacted? [boolean] [default: true]</dd> 
<dt><b>--preserve-comments</b></dt> 
<dd>should comments be preserved in the output? [boolean] [default: true]</dd> 
<dt><b>--produce-source-map</b></dt> 
<dd>should source maps be produced? [boolean] [default: true]</dd> 
<dt><b>--source-map</b></dt> 
<dd>should nyc detect and handle source maps? [boolean] [default: true]</dd> 
<dt><b>-i</b>, <b>--require</b></dt> 
<dd>a list of additional modules that nyc should attempt to require in its subprocess, e.g., @babel/register, @babel/polyfill</dd>
<dd>[string] [default: []]</dd></dl>
<dl> 
<dt><b>--instrument</b></dt> 
<dd>should nyc handle instrumentation? [boolean] [default: true]</dd> 
<dt><b>--exclude-after-remap</b></dt> 
<dd>should exclude logic be performed after the source-map remaps filenames?</dd>
<dd>[boolean] [default: true]</dd></dl>
<dl> 
<dt><b>--branches</b></dt> 
<dd>what % of branches must be covered? [number] [default: 0]</dd> 
<dt><b>--functions</b></dt> 
<dd>what % of functions must be covered? [number] [default: 0]</dd> 
<dt><b>--lines</b></dt> 
<dd>what % of lines must be covered? [number] [default: 90]</dd> 
<dt><b>--statements</b></dt> 
<dd>what % of statements must be covered? [number] [default: 0]</dd> 
<dt><b>--per-file</b></dt> 
<dd>check thresholds per file [boolean] [default: false]</dd> 
<dt><b>--check-coverage</b></dt> 
<dd>check whether coverage is within thresholds provided [boolean] [default: false]</dd> 
<dt><b>-r</b>, <b>--reporter</b></dt> 
<dd>coverage reporter(s) to use [string] [default: [&quot;text&quot;]]</dd> 
<dt><b>--report-dir</b></dt> 
<dd>directory to output coverage reports in [string] [default: &quot;coverage&quot;]</dd> 
<dt><b>--show-process-tree</b></dt> 
<dd>display the tree of spawned processes [boolean] [default: false]</dd> 
<dt><b>--skip-empty</b></dt> 
<dd>don't show empty files (no lines of code) in report [boolean] [default: false]</dd> 
<dt><b>--skip-full</b></dt> 
<dd>don't show files with 100% statement, branch, and function coverage</dd>
<dd>[boolean] [default: false]</dd></dl>
<dl> 
<dt><b>-s</b>, <b>--silent</b></dt> 
<dd>don't output a report after tests finish running [boolean] [default: false]</dd> 
<dt><b>-a</b>, <b>--all</b></dt> 
<dd>whether or not to instrument all files of the project (not just the ones touched by your test suite) [boolean] [default: false]</dd> 
<dt><b>--eager</b></dt> 
<dd>instantiate the instrumenter at startup (see https://git.io/vMKZ9)</dd>
<dd>[boolean] [default: false]</dd></dl>
<dl> 
<dt><b>-c</b>, <b>--cache</b></dt> 
<dd>cache instrumentation results for improved performance [boolean] [default: true]</dd> 
<dt><b>--cache-dir</b></dt> 
<dd>explicitly set location for instrumentation cache [string]</dd> 
<dt><b>--babel-cache</b></dt> 
<dd>cache babel transpilation results for improved performance [boolean] [default: false]</dd> 
<dt><b>--use-spawn-wrap</b></dt> 
<dd>use spawn-wrap instead of setting process.env.NODE_OPTIONS</dd>
<dd>[boolean] [default: false]</dd></dl>
<dl> 
<dt><b>--hook-require</b></dt> 
<dd>should nyc wrap require? [boolean] [default: true]</dd> 
<dt><b>--hook-run-in-context</b></dt> 
<dd>should nyc wrap vm.runInContext? [boolean] [default: false]</dd> 
<dt><b>--hook-run-in-this-context</b></dt> 
<dd>should nyc wrap vm.runInThisContext? [boolean] [default: false]</dd> 
<dt><b>--clean</b></dt> 
<dd>should the .nyc_output folder be cleaned before executing tests</dd>
<dd>[boolean] [default: true]</dd></dl>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help [boolean]</dd> 
<dt><b>--version</b></dt> 
<dd>Show version number [boolean]</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>nyc.js npm test</dt> 
<dd>instrument your tests with coverage</dd> 
<dt>nyc.js --require @babel/register npm</dt> 
<dd>instrument your tests with coverage</dd> 
<dt>test</dt> 
<dd>and transpile with Babel</dd> 
<dt>nyc.js report --reporter=text-lcov</dt> 
<dd>output lcov report after running your tests</dd>
</dl>
<p>visit https://git.io/vHysA for list of available reporters</p>
