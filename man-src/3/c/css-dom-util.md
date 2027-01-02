---
title: "CSS::DOM::Util(3)"
name: "css-dom-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-css-dom-util/"
description: "CSS::DOM::Util – Utility functions for dealing with CSS tokens"
---

<p>CSS::DOM::Util – Utility functions for dealing with CSS tokens</p> <h2>VERSION</h2>
<p>Version 0.17</p> <h2>SYNOPSIS</h2>
<pre><code>  use CSS::DOM::Util ':all';
  # or:
  use CSS::DOM::Util qw[
    escape unescape
    escape_ident unescape_url
    escape_str unescape_str
  ];</code></pre><h2>DESCRIPTION</h2>
<p>This module provides utility functions for dealing with CSS tokens.</p> <h2>FUNCTIONS</h2>
<p>All functions below that take one argument have a &quot;($)&quot; prototype, so they have the same precedence as &quot;closedir&quot; and &quot;delete&quot;.</p>
<dl> 
<dt>escape $string, $chars_to_escape</dt> 
<dd>This escapes any characters in $string that occur in $chars_to_escape, which is interpreted as a regular expression. The regexp must consume just one character; otherwise you'll find chars missing from the output. ASCII vertical whitespace (except the vertical tab) is always escaped. <p>Printable non-alphanumeric ASCII characters and the space character are escaped with a single backslash. Other characters are encoded in hexadecimal.</p> <p>&quot;escape&quot; also considers that you might want to include the escaped string in a larger string, so it appends a space if the escaped string ends with a hexadecimal escape with fewer than six digits.</p> </dd> 
<dt>unescape $string</dt> 
<dd>This turns something like \&quot;H\65llo\&quot; into &quot;Hello&quot; (including quotes).</dd> 
<dt>escape_ident $string</dt> 
 
<dt>escape_ident $string, $more_chars_to_escape</dt> 
<dd>This escapes $string as a CSS identifier, escaping also any characters matched by $more_chars_to_escape.</dd> 
<dt>unescape_url $url_token</dt> 
<dd>Returns the URL that the token represents.</dd> 
<dt>escape_str $string</dt> 
<dd>Returns a CSS string token containing $string (within quotes; characters possibly escaped).</dd> 
<dt>unescape_str $string_token</dt> 
<dd>Returns the value that a CSS string token represents.</dd>
</dl> <h2>SEE ALSO</h2>
<p>CSS::DOM</p>
