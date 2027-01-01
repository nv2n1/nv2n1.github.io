---
title: "tsc(1)"
name: "tsc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tsc/"
description: "tsc – The TypeScript Compiler"
---

<p>tsc – The TypeScript Compiler</p> <h2>COMMON COMMANDS</h2>
<p>tsc Compiles the current project (tsconfig.json in the working directory.)</p>
<p>tsc app.ts util.ts Ignoring tsconfig.json, compiles the specified files with default compiler options.</p>
<p>tsc <b>-b</b> Build a composite project in the working directory.</p>
<p>tsc <b>--init</b> Creates a tsconfig.json with the recommended settings in the working directory.</p>
<p>tsc <b>-p</b> ./path/to/tsconfig.json Compiles the TypeScript project located at the specified path.</p>
<p>tsc <b>--help</b> <b>--all</b> An expanded version of this information, showing all possible compiler options</p>
<p>tsc <b>--noEmit</b> tsc <b>--target</b> esnext Compiles the current project, with additional settings.</p> <h2>COMMAND LINE FLAGS</h2>
<p><b>--help</b>, <b>-h</b> Print this message.</p>
<p><b>--watch</b>, <b>-w</b> Watch input files.</p>
<p><b>--all</b> Show all compiler options.</p>
<p><b>--version</b>, <b>-v</b> Print the compiler's version.</p>
<p><b>--init</b> Initializes a TypeScript project and creates a tsconfig.json file.</p>
<p><b>--project</b>, <b>-p</b> Compile the project given the path to its configuration file, or to a folder with a 'tsconfig.json'.</p>
<p><b>--build</b>, <b>-b</b> Build one or more projects and their dependencies, if out of date</p>
<p><b>--showConfig</b> Print the final configuration instead of building.</p>
<p>COMMON COMPILER OPTIONS</p>
<p><b>--pretty</b> Enable color and formatting in TypeScript's output to make compiler errors easier to read. type: boolean default: true</p>
<p><b>--declaration</b>, <b>-d</b> Generate .d.ts files from TypeScript and JavaScript files in your project. type: boolean default: `false`, unless `composite` is set</p>
<p><b>--declarationMap</b> Create sourcemaps for d.ts files. type: boolean default: false</p>
<p><b>--emitDeclarationOnly</b> Only output d.ts files and not JavaScript files. type: boolean default: false</p>
<p><b>--sourceMap</b> Create source map files for emitted JavaScript files. type: boolean default: false</p>
<p><b>--target</b>, <b>-t</b> Set the JavaScript language version for emitted JavaScript and include compatible library declarations. one of: es3, es5, es6/es2015, es2016, es2017, es2018, es2019, es2020, es2021, es2022, esnext default: es5</p>
<p><b>--module</b>, <b>-m</b> Specify what module code is generated. one of: none, commonjs, amd, umd, system, es6/es2015, es2020, es2022, esnext, node16, nodenext default: undefined</p>
<p><b>--lib</b> Specify a set of bundled library declaration files that describe the target runtime environment. one or more: es5, es6/es2015, es7/es2016, es2017, es2018, es2019, es2020, es2021, es2022, es2023, esnext, dom, dom.iterable, webworker, webworker.importscripts, webworker.iterable, scripthost, es2015.core, es2015.collection, es2015.generator, es2015.iterable, es2015.promise, es2015.proxy, es2015.reflect, es2015.symbol, es2015.symbol.wellknown, es2016.array.include, es2017.object, es2017.sharedmemory, es2017.string, es2017.intl, es2017.typedarrays, es2018.asyncgenerator, es2018.asynciterable/esnext.asynciterable, es2018.intl, es2018.promise, es2018.regexp, es2019.array, es2019.object, es2019.string, es2019.symbol/esnext.symbol, es2019.intl, es2020.bigint/esnext.bigint, es2020.date, es2020.promise, es2020.sharedmemory, es2020.string, es2020.symbol.wellknown, es2020.intl, es2020.number, es2021.promise/esnext.promise, es2021.string, es2021.weakref/esnext.weakref, es2021.intl, es2022.array, es2022.error, es2022.intl, es2022.object, es2022.sharedmemory, es2022.string/esnext.string, es2022.regexp, es2023.array/esnext.array, esnext.intl, decorators, decorators.legacy default: undefined</p>
<p><b>--allowJs</b> Allow JavaScript files to be a part of your program. Use the 'checkJS' option to get errors from these files. type: boolean default: false</p>
<p><b>--checkJs</b> Enable error reporting in type-checked JavaScript files. type: boolean default: false</p>
<p><b>--jsx</b> Specify what JSX code is generated. one of: preserve, react, react-native, react-jsx, react-jsxdev default: undefined</p>
<p><b>--outFile</b> Specify a file that bundles all outputs into one JavaScript file. If 'declaration' is true, also designates a file that bundles all .d.ts output.</p>
<p><b>--outDir</b> Specify an output folder for all emitted files.</p>
<p><b>--removeComments</b> Disable emitting comments. type: boolean default: false</p>
<p><b>--noEmit</b> Disable emitting files from a compilation. type: boolean default: false</p>
<p><b>--strict</b> Enable all strict type-checking options. type: boolean default: false</p>
<p><b>--types</b> Specify type package names to be included without being referenced in a source file.</p>
<p><b>--esModuleInterop</b> Emit additional JavaScript to ease support for importing CommonJS modules. This enables 'allowSyntheticDefaultImports' for type compatibility. type: boolean default: false</p>
<p>You can learn about all of the compiler options at https://aka.ms/tsc</p>
