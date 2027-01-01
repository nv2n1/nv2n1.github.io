---
title: "Misc.Utf8_lexeme(3)"
name: "misc-utf8_lexeme"
section: "3"
letter: "m"
url: "/docs/linux/man/3-misc-utf8_lexeme/"
description: "Misc.Utf8_lexeme – no description"
---

<p>Misc.Utf8_lexeme – no description</p> <h2>Module</h2>
<p>Module Misc.Utf8_lexeme</p> <h2>Documentation</h2>
<p>Module <b>Utf8_lexeme</b> <br/> : <b>sig end</b></p>

<p><i>type t</i> = <b>string</b></p>

<p><i>val normalize</i> : <b>string -&gt; (t, t) Result.t</b></p>
<p>Normalize the given UTF-8 encoded string. Invalid UTF-8 sequences results in a error and are replaced by U+FFFD. Identifier characters are put in NFC normalized form. Other Unicode characters are left unchanged.</p>

<p><i>val capitalize</i> : <b>string -&gt; (t, t) Result.t</b></p>
<p>Like <b>normalize</b> , but if the string starts with a lowercase identifier character, it is replaced by the corresponding uppercase character. Subsequent characters are not changed.</p>

<p><i>val uncapitalize</i> : <b>string -&gt; (t, t) Result.t</b></p>
<p>Like <b>normalize</b> , but if the string starts with an uppercase identifier character, it is replaced by the corresponding lowercase character. Subsequent characters are not changed.</p>

<p><i>val is_capitalized</i> : <b>t -&gt; bool</b></p>
<p>Returns <b>true</b> if the given normalized string starts with an uppercase identifier character, <b>false</b> otherwise. May return wrong results if the string is not normalized.</p>

<p><i>val is_valid_identifier</i> : <b>t -&gt; bool</b></p>
<p>Check whether the given normalized string is a valid OCaml identifier:</p>
<p>-all characters are identifier characters</p>
<p>-it does not start with a digit or a single quote</p>

<p><i>val is_lowercase</i> : <b>t -&gt; bool</b></p>
<p>Returns <b>true</b> if the given normalized string only contains lowercase identifier character, <b>false</b> otherwise. May return wrong results if the string is not normalized.</p>

<p><i>type validation_result</i> = <br/> | Valid <br/> | Invalid_character <b>of</b> <b>Uchar.t</b> <i> </i> <br/> (* Character not allowed <br/> *) <br/> | Invalid_beginning <b>of</b> <b>Uchar.t</b> <i> </i> <br/> (* Character not allowed as first char <br/> *)</p>

<p><i>val validate_identifier</i> : <b>?with_dot:bool -&gt; t -&gt; validation_result</b></p>
<p>Like <b>is_valid_identifier</b> , but returns a more detailed error code. Dots can be allowed to extend support to path-like identifiers.</p>

<p><i>val starts_like_a_valid_identifier</i> : <b>t -&gt; bool</b></p>
<p>Checks whether the given normalized string starts with an identifier character other than a digit or a single quote. Subsequent characters are not checked.</p>
