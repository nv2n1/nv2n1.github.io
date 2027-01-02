---
title: "trbdf(1)"
name: "trbdf"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trbdf/"
description: "trbdf – convert BDF-font from one encoding to other"
---

<p>trbdf – convert BDF-font from one encoding to other</p> <h2>SYNOPSIS</h2>
<p>trbdf -C | -l | -h</p><p>trbdf [-s] [-f input-codeset ] [-t output-codeset ] [--foundry[=] new-foundry ] BDF-font</p><h2>DESCRIPTION</h2>
<p><b>trbdf</b> is a program for translation of BDF fonts from one encoding to other. One exciting feature of <b>trbdf</b> is that it tries to approximate the symbols that miss from the font or from the encoding of the font with existing symbols when possible.</p>
<p>If the option <b>-s</b> or <b>--gen-script</b> is given <b>trbdf</b> will generate an <b><a href="/docs/linux/man/1-awk/">awk</a></b>(1) script for translation of BDF-fonts for fixed combination of <i>input-codeset</i> and <i>output-codeset</i> This is useful for faster conversion of many files. This script is used as filter.</p>
<p>If none of <b>-C,</b> <b>-s,</b> <b>-l,</b> <b>-h</b> and their equivalents is given the <i>BDF-font</i> will be read assuming it is coded with codeset <i>input-codeset</i> On standard output it will be recoded so to use codeset <i>output-codeset</i> Both <i>input-codeset</i> and <i>output-codeset</i> are case insensitive and default to `cp1251'.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-C, --copyright</dt> 
<dd>Display copying conditions and warranty information.</dd> 
<dt>-s, --gen-script</dt> 
<dd>Generates conversion script for given input and output encodings instead to convert BDF-font. This option is useful if you have to convert many fonts. The generated script expects the input font from its standard input and outputs the converted font.</dd> 
<dt>-l, --list</dt> 
<dd>List all known codesets.</dd> 
<dt>-h, --help</dt> 
<dd>Display this help and exit.</dd> 
<dt>-f input-codeset, --from[=]input-codeset</dt> 
<dd>Codeset of the source font.</dd> 
<dt>-f output-codeset, --to[=]output-codeset</dt> 
<dd>Codeset of the generated font.</dd> 
<dt>--foundry[=]new-foundry</dt> 
<dd>Use this option if you want to change the foundry of the generated fonts.</dd>
</dl> <h2>AUTHOR</h2>
<p>Anton Zinoviev &lt;anton@lml.bas.bg&gt;, &lt;zinoviev@fmi.uni-sofia.bg&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bdftopcf/">bdftopcf</a></b>(1x)</p>
