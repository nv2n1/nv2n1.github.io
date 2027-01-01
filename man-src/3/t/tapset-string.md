---
title: "tapset::string(3)"
name: "tapset-string"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-string/"
description: "tapset::string – systemtap string tapset"
---

<p>tapset::string – systemtap string tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>strlen</b></dt> 
<dd>Returns the length of a string</dd>
<dd>See <i>function::strlen</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>substr</b></dt> 
<dd>Returns a substring</dd>
<dd>See <i>function::substr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>stringat</b></dt> 
<dd>Returns the char at a given position in the string</dd>
<dd>See <i>function::stringat</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>isinstr</b></dt> 
<dd>Returns whether a string is a substring of another string</dd>
<dd>See <i>function::isinstr</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>strpos</b></dt> 
<dd>Returns location of a substring within another string</dd>
<dd>See <i>function::strpos</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>text_str</b></dt> 
<dd>Escape any non-printable chars in a string</dd>
<dd>See <i>function::text_str</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>text_strn</b></dt> 
<dd>Escape any non-printable chars in a string</dd>
<dd>See <i>function::text_strn</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>- strtol</b></dt> 
<dd>Convert a string to a long</dd>
<dd>See <i>function::-</i>strtol<i>(3stap)</i> <br/> for details.</dd></dl>
<dl> 
<dt><b>isdigit</b></dt> 
<dd>Checks for a digit</dd>
<dd>See <i>function::isdigit</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>string_quoted</b></dt> 
<dd>Quotes a given string</dd>
<dd>See <i>function::string_quoted</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::strlen</i>(3stap), <i>function::substr</i>(3stap), <i>function::stringat</i>(3stap), <i>function::isinstr</i>(3stap), <i>function::strpos</i>(3stap), <i>function::text_str</i>(3stap), <i>function::text_strn</i>(3stap), <i>function::-</i>(3stap), <i>function::strtol</i>(3stap), <i>function::isdigit</i>(3stap), <i>function::string_quoted</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
