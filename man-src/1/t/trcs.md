---
title: "trcs(1)"
name: "trcs"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trcs/"
description: "trcs – convert text files from one codeset to other"
---

<p>trcs – convert text files from one codeset to other</p> <h2>SYNOPSIS</h2>
<p>trcs -C | -l | -h</p><p>trcs [-s] [-f input-codeset ] [-t output-codeset ] [ file ]...</p><h2>DESCRIPTION</h2>
<p><b>trcs</b> is a program for translation of text files from one codeset to other. When exact translation is impossible it tries to make approximations. For example pseudographic characters are approximated by ASCII characters in codesets that have no pseudographic characters and characters with diacritical marks are approximated by existing characters.</p>
<p>If the option <b>-s</b> or <b>--gen-script</b> is given <b>trcs</b> will generate simple script that invokes <b><a href="/docs/linux/man/1-tr/">tr</a></b>(1) This is useful if you want to include this in your script or for faster conversion of many files.</p>
<p>If none of <b>-C,</b> <b>-s,</b> <b>-l,</b> <b>-h</b> and their equivalents is given each <i>file</i> will be read assuming it is coded with codeset <i>input-codeset</i> On standard output it will be recoded so to use codeset <i>output-codeset</i> If there is no <i>file</i> given <b>trcs</b> will act as filter. Both <i>input-codeset</i> and <i>output-codeset</i> are case insensitive and default to `cp1251'.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-C, --copyright</dt> 
<dd>Display copying conditions and warranty information.</dd> 
<dt>-s, --gen-script</dt> 
<dd>Generates conversion script for given input and output encodings instead to convert text files.</dd> 
<dt>-l, --list</dt> 
<dd>List all known codesets with their aliases.</dd> 
<dt>-h, --help</dt> 
<dd>Display this help and exit.</dd> 
<dt>-f input-codeset, --from[=]input-codeset</dt> 
<dd>Codeset of the source.</dd> 
<dt>-f output-codeset, --to[=]output-codeset</dt> 
<dd>Codeset of the output.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>trcs -fcyrillic -t koi8-r letter.txt</dt> 
<dd>Convert <i>letter.txt</i> from ISO-8859-5 (cyrillic) to KOI8-R and output the result on standard output.</dd> 
<dt>trcs --from cp437 --to=mik --gen-script &gt;ibm2mik</dt> 
<dd>Generates script <i>ibm2mik</i> for converting from CP437 to MIK.</dd> 
<dt>sh ibm2mik screen.txt</dt> 
<dd>Convert <i>screen.txt</i> from CP437 to MIK. Output the result on standard output. Without parameters <i>ibm2mik</i> acts as filter.</dd>
</dl> <h2>AUTHOR</h2>
<p>Anton Zinoviev &lt;anton@lml.bas.bg&gt;, &lt;zinoviev@fmi.uni-sofia.bg&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tr/">tr</a></b>(1)</p>
