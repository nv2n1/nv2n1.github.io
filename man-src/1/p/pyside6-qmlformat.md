---
title: "pyside6-qmlformat(1)"
name: "pyside6-qmlformat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-qmlformat/"
description: "pyside6-qmlformat – qmlformat"
---

<p>pyside6-qmlformat – qmlformat</p> <h2>SYNOPSIS</h2>
<pre><code>qmlformat [options] filenames</code></pre><h2>DESCRIPTION</h2>
<p>Formats QML files according to the QML Coding Conventions. Options below the &quot;Formatting options&quot; section can also be set via .qmlformat.ini unless <b>--ignore-settings</b> is used</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Verbose mode. Outputs more detailed information.</dd> 
<dt><b>--write-defaults</b></dt> 
<dd>Writes defaults settings to .qmlformat.ini and exits (Warning: This will overwrite any existing settings and comments!)</dd> 
<dt><b>--output-options</b></dt> 
<dd>Output available options and their defaults values in JSON format.</dd> 
<dt><b>--ignore-settings</b></dt> 
<dd>Ignores all settings files and only takes command line options into consideration</dd> 
<dt><b>-F</b>, <b>--files</b> &lt;file&gt;</dt> 
<dd>Format all files listed in file, in-place</dd> 
<dt><b>--dry-run</b></dt> 
<dd>Prints the settings file that would be used for this instance.This is useful to see what settings would be used without actually performing anything.</dd> 
<dt><b>-s</b>, <b>--settings</b> &lt;file&gt;</dt> 
<dd>Use the specified .qmlformat.ini file as the only configuration source.Overrides any per-directory configuration lookup.</dd> 
<dt><b>-i</b>, <b>--inplace</b></dt> 
<dd>Edit file in-place instead of outputting to stdout. ?????????????????????????????????????????????????????? Formatting options ??????????????????????????????????????????????????????</dd> 
<dt><b>-t</b>, <b>--tabs</b></dt> 
<dd>Use tabs instead of spaces.</dd> 
<dt><b>-w</b>, <b>--indent-width</b> &lt;width&gt;</dt> 
<dd>How many spaces are used when indenting.</dd> 
<dt><b>-W</b>, <b>--column-width</b> &lt;width&gt;</dt> 
<dd>Breaks the line into multiple lines if exceedes the specified width. Use <b>-1</b> to disable line wrapping. (default)</dd> 
<dt><b>-n</b>, <b>--normalize</b></dt> 
<dd>Reorders and sorts the attributes of the objects according to the QML Coding Guidelines. Incompatible with <b>--group-attributes-together</b>.</dd> 
<dt><b>-l</b>, <b>--newline</b> &lt;newline&gt;</dt> 
<dd>Override the new line format to use (native macos unix windows).</dd> 
<dt><b>--objects-spacing</b></dt> 
<dd>Ensure spaces between objects (only works with normalize or group-attributes-together option).</dd> 
<dt><b>--functions-spacing</b></dt> 
<dd>Ensure spaces between functions (only works with normalize or group-attributes-together option).</dd> 
<dt><b>--group-attributes-together</b></dt> 
<dd>Reorders but does not sort the attributes of the objects according to the QML Coding Guidelines. Incompatible with <b>--normalize</b>.</dd> 
<dt><b>-S</b>, <b>--sort-imports</b></dt> 
<dd>Sort imports alphabetically (Warning: this might change semantics if a given name identifies types in multiple modules!).</dd> 
<dt><b>--single-line-empty-objects</b></dt> 
<dd>Write empty objects on a single line (only works with normalize or group-attributes-together option).</dd> 
<dt><b>--semicolon-rule</b> &lt;rule&gt;</dt> 
<dd>Specify the semicolon rule to use (always, essential). always: always adds semicolon [default]. essential: adds only when ASI wouldn't be relied on.</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt>filenames</dt> 
<dd>files to be processed by qmlformat</dd>
</dl>
