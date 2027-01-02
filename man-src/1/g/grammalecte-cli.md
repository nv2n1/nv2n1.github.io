---
title: "grammalecte-cli(1)"
name: "grammalecte-cli"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grammalecte-cli/"
description: "grammalecte-cli – command-line interface for grammalecte"
---

<p>grammalecte-cli – command-line interface for grammalecte</p> <h2>SYNOPSIS</h2>
<pre><code>grammalecte-cli [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Grammalecte is a French language spellchecker, grammar checker and hyphenator.</p>
<dl> 
<dt><b>-h, -?, --help</b></dt> 
<dd>show a help message and exit</dd> 
<dt><b>-f, --file</b><i> FILE</i><b></b></dt> 
<dd>parse file (UTF-8 required!) [on Windows, -f is similar to -ff]</dd> 
<dt><b>-ff, --file_to_file</b><i> FILE</i><b></b></dt> 
<dd>parse file (UTF-8 required!) and create a result file (*.res.txt)</dd> 
<dt><b>-fff, --interactive_file_to_file</b><i> FILE</i><b></b></dt> 
<dd>parse file (UTF-8 required!) and create a result file (*.res.txt)</dd> 
<dt><b>-owe, --only_when_errors</b></dt> 
<dd>display results only when there are errors</dd> 
<dt><b>-j, --json</b></dt> 
<dd>generate list of errors in JSON (only with option --file or --file_to_file)</dd> 
<dt><b>-cl, --concat_lines</b></dt> 
<dd>concatenate lines not separated by an empty paragraph (only with option --file or --file_to_file)</dd> 
<dt><b>-tf, --textformatter</b></dt> 
<dd>auto-format text according to typographical rules (not with option --concat_lines)</dd> 
<dt><b>-tfo, --textformatteronly</b></dt> 
<dd>auto-format text and disable grammar checking (only with option --file or --file_to_file)</dd> 
<dt><b>-ctx, --context</b></dt> 
<dd>return errors with context (only with option --json)</dd> 
<dt><b>-wss, --with_spell_sugg</b></dt> 
<dd>add suggestions for spelling errors (only with option --file or --file_to_file)</dd> 
<dt><b>-pdi, --personal_dict</b><i> FILE</i><b></b></dt> 
<dd>load personal dictionary (JSON file)</dd> 
<dt><b>-w, --width</b><i> WIDTH</i><b></b></dt> 
<dd>width in characters (40 &lt; <i>WIDTH</i> &lt; 200; default: 100) <p>supported values for <i>WIDTH</i>: 40, 50, 60, 70, 80, 90, 100, 110, 120, 130, 140, 150, 160, 170, 180, 190, 200</p>  </dd> 
<dt><b>-lo, --list_options</b></dt> 
<dd>list options</dd> 
<dt><b>-lr, --list_rules</b> [<i>RULE</i>]...<i></i></dt> 
<dd>list rules [regex pattern as filter]</dd> 
<dt><b>-sug, --suggest</b><i> WORD</i><b></b></dt> 
<dd>get suggestions list for given <i>WORD</i></dd> 
<dt><b>-on, --opt-on</b> [<i>OPT</i>]...<i></i></dt> 
<dd>activate options</dd> 
<dt><b>-off, --opt-off</b> [<i>OPT</i>]...<i></i></dt> 
<dd>deactivate options</dd> 
<dt><b>-roff, --rule_off</b> [<i>RULE</i>]...<i></i></dt> 
<dd>deactivate rules</dd> 
<dt><b>-d, --debug</b></dt> 
<dd>debugging mode (only in interactive mode)  </dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://code.grammalecte.net:8080/rptview?rn=1&gt;</p>
