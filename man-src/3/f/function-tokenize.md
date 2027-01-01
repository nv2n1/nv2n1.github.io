---
title: "function::tokenize(3)"
name: "function-tokenize"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-tokenize/"
description: "function::tokenize – Return the next non-empty token in a string"
---

<p>function::tokenize – Return the next non-empty token in a string</p> <h2>SYNOPSIS</h2>
<pre><code>1) tokenize:string(delim:string)
2) tokenize:string(input:string,delim:string)</code></pre><h2>ARGUMENTS</h2>
<p><i>delim</i></p>
<p>set of characters that delimit the tokens</p>
<p><i>input</i></p>
<p>string to tokenize. If empty, returns the next non-empty token in the string passed in the previous call to <b>tokenize</b>.</p> <h2>DESCRIPTION</h2>
<p>1) This function returns the next token in the string passed in the previous call to tokenize. If no delimiter is found, the entire remaining input string is * returned. It returns empty when no more tokens are available.</p>
<p>2) This function returns the next non-empty token in the given input string, where the tokens are delimited by characters in the delim string. If the input string is non-empty, it returns the first token. If the input string is empty, it returns the next token in the string passed in the previous call to tokenize. If no delimiter is found, the entire remaining input string is returned. It returns empty when no more tokens are available.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tokenize</i>(3stap)</p>
