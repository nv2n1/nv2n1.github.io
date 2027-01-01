---
title: "Locale::Codes::Language(3)"
name: "locale-codes-language"
section: "3"
letter: "l"
url: "/docs/linux/man/3-locale-codes-language/"
description: "Locale::Codes::Language – module for dealing with language code sets"
---

<p>Locale::Codes::Language – module for dealing with language code sets</p> <h2>SYNOPSIS</h2>
<pre><code>   use Locale::Codes::Language;
   $name = code2language(CODE);
   $code = language2code(NAME);
   @codes   = all_language_codes();
   @names   = all_language_names();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides access to language code sets.</p>
<p>Please refer to the Locale::Codes::Types document for a description of the code sets available.</p>
<p>Most of the routines take an optional additional argument which specifies the code set to use. The code set can be specified using the name of a code set, or the perl constant specified in the above document. If not specified, the default code set will be used.</p> <h2>ROUTINES</h2>
<p>All routines in this module call the appropriate method in the Locale::Codes module, using an object of type: language Please refer to the documentation of the Locale::Codes module for details about each function.</p>
<p>The following functions are exported automatically:</p>
<dl> 
<dt><b>code2language(CODE [,CODESET] [,'retired'])</b></dt> 
<dd>See <b>code2name</b> in Locale::Codes</dd> 
<dt><b>code2languages(CODE [,CODESET])</b></dt> 
<dd>See <b>code2names</b> in Locale::Codes</dd> 
<dt><b>language2code(NAME [,CODESET] [,'retired'])</b></dt> 
<dd>See <b>name2code</b> in Locale::Codes</dd> 
<dt><b>language_code2code(CODE ,CODESET ,CODESET2)</b></dt> 
<dd>See <b>code2code</b> in Locale::Codes</dd> 
<dt><b>all_language_codes([CODESET] [,'retired'])</b></dt> 
<dd>See <b>all_codes</b> in Locale::Codes</dd> 
<dt><b>all_language_names([CODESET] [,'retired'])</b></dt> 
<dd>See <b>all_names</b> in Locale::Codes</dd>
</dl>
<p>The following functions are not exported and must be called fully qualified with the package name:</p>
<dl> 
<dt><b>Locale::Codes::Language::show_errors(FLAG)</b></dt> 
<dd>By default, invalid input will produce empty results, but no errors. By passing in a non-zero value of FLAG, errors will be produced. <p>See <b>show_errors</b> in Locale::Codes but note that the default for the non-OO modules are to NOT produce errors.</p> </dd> 
<dt><b>Locale::Codes::Language::rename_language(CODE ,NEW_NAME [,CODESET])</b></dt> 
<dd>See <b>rename_code</b> in Locale::Codes</dd> 
<dt><b>Locale::Codes::Language::add_language(CODE ,NAME [,CODESET])</b></dt> 
<dd>See <b>add_code</b> in Locale::Codes</dd> 
<dt><b>Locale::Codes::Language::delete_language(CODE [,CODESET])</b></dt> 
<dd>See <b>delete_code</b> in Locale::Codes</dd> 
<dt><b>Locale::Codes::Language::add_language_alias(NAME ,NEW_NAME)</b></dt> 
<dd>See <b>add_alias</b> in Locale::Codes</dd> 
<dt><b>Locale::Codes::Language::delete_language_alias(NAME)</b></dt> 
<dd>See <b>delete_alias</b> in Locale::Codes</dd> 
<dt><b>Locale::Codes::Language::rename_language_code(CODE ,NEW_CODE [,CODESET])</b></dt> 
<dd>See <b>replace_code</b> in Locale::Codes</dd> 
<dt><b>Locale::Codes::Language::add_language_code_alias(CODE ,NEW_CODE [,CODESET])</b></dt> 
<dd>See <b>add_code_alias</b> in Locale::Codes</dd> 
<dt><b>Locale::Codes::Language::delete_language_code_alias(CODE [,CODESET])</b></dt> 
<dd>See <b>delete_code_alias</b> in Locale::Codes</dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt>Locale::Codes</dt> 
<dd>The Locale-Codes distribution.</dd>
</dl> <h2>AUTHOR</h2>
<p>See Locale::Codes for full author history.</p>
<p>Currently maintained by Sullivan Beck (sbeck@cpan.org).</p> <h2>COPYRIGHT</h2>
<pre>   Copyright (c) 2011-2026 Sullivan Beck
</pre>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
